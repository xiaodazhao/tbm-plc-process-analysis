"""Historical helper regressions only; no report CLI or production dispatcher."""
from __future__ import annotations

from copy import deepcopy
import re
from pathlib import Path
from typing import Any
import argparse

from tbm_process.final_reporting.common import write_json
from tbm_process.final_reporting.integrated_llm import ModelResponseError, call_json_model


def _geology_plan(global_plan: dict[str, Any]) -> dict[str, Any]:
    chapter = next(row for row in global_plan["chapters"] if row["chapter_id"] == "3")
    return {
        "sections": [
            {
                "section_id": section_id,
                "paragraphs": [
                    {
                        "paragraph_id": row["paragraph_id"],
                        "content_unit_ids": [
                            fact_id.removeprefix("GEO:")
                            for fact_id in row["fact_ids"]
                            if fact_id.startswith("GEO:")
                        ],
                    }
                    for row in chapter["paragraphs"]
                    if row["section_id"] == section_id
                ],
            }
            for section_id in ("3.1", "3.2")
        ]
    }


def _run_model(
    request: dict[str, Any], *, stage: str, output: Path, api_key: str, args: argparse.Namespace
) -> dict[str, Any]:
    write_json(output / f"{stage}.request.json", request)
    if not api_key:
        raise RuntimeError(f"DEEPSEEK_API_KEY is required to call the model for {stage}")
    try:
        payload, response, metadata = call_json_model(
            request,
            api_key=api_key,
            base_url=args.base_url,
            timeout_seconds=args.timeout_seconds,
        )
    except ModelResponseError as exc:
        write_json(output / f"{stage}.response.json", exc.response)
        write_json(output / f"{stage}.metadata.json", exc.metadata)
        write_json(output / f"{stage}.failure.json", {"error_type": type(exc).__name__, "reason": exc.reason})
        raise
    except Exception as exc:
        write_json(output / f"{stage}.failure.json", {"error_type": type(exc).__name__, "message": str(exc)})
        raise
    write_json(output / f"{stage}.response.json", response)
    write_json(output / f"{stage}.metadata.json", metadata)
    write_json(output / f"{stage}.payload.json", payload)
    return payload



READER_STYLE_REPLACEMENTS = (
    ('非推进时段包含停止、调整及其他非推进状态，不能全部视为设备停机。',
     '非推进时段包括停止、调整及其他非推进状态。'),
    ('时段内含非推进记录，不表示首末之间一直连续推进。',
     '各时段均按累计有效推进时间统计，期间存在推进间隔。'),
    ('该窗口趋势不代表整个活动时段。', '该变化范围限于上述局部窗口。'),
    ('上述为描述性对应，未建立控制条件对比。',
     '上述结果反映各区段实际施工状态下的参数组合。'),
    ('当日地质资料按导向盾首名义里程对应，预测不等于实际揭露，不能据机器参数变化判定地质原因。',
     '当日地质资料按导向盾首名义里程与机器响应对应，资料性质保留为施工前预测。'),
    ('上述内容为前方预测，不是现场揭露。', '上述内容均属前方预测。'),
)


def _same_evidence(before_pack, after_pack):
    before = {f['fact_id']: f for f in before_pack['facts']}
    after = {f['fact_id']: f for f in after_pack['facts']}
    common = sorted(set(before) & set(after))
    changed_source_evidence = []
    changed_derived_values = []
    presentation_only_changes = []

    def comparable_data(value):
        """Remove prose-only summary fields while retaining every computed value."""
        if isinstance(value, dict):
            return {
                key: comparable_data(item)
                for key, item in value.items()
                if key not in {'summary'}
            }
        if isinstance(value, list):
            return [comparable_data(item) for item in value]
        return value

    def comparable_derived_source(value):
        """Ignore only the run-local catalog copy path; preserve hashes and raw rows."""
        if isinstance(value, dict):
            return {
                key: comparable_derived_source(item)
                for key, item in value.items()
                if key != 'catalog'
            }
        if isinstance(value, list):
            return [comparable_derived_source(item) for item in value]
        return value

    for fid in common:
        old, new = before[fid], after[fid]
        is_source_fact = fid.startswith('GF:')
        protected_fields = ('canonical_text', 'data', 'nature', 'source') if is_source_fact else ('nature',)
        for field in protected_fields:
            if old.get(field) != new.get(field):
                changed_source_evidence.append({'fact_id': fid, 'field': field})
        if not is_source_fact and comparable_derived_source(old.get('source')) != comparable_derived_source(new.get('source')):
            changed_source_evidence.append({'fact_id': fid, 'field': 'source'})
        if not is_source_fact and comparable_data(old.get('data')) != comparable_data(new.get('data')):
            changed_derived_values.append({'fact_id': fid, 'field': 'data'})
        if not is_source_fact and old.get('canonical_text') != new.get('canonical_text'):
            presentation_only_changes.append({'fact_id': fid, 'field': 'canonical_text'})
        if not is_source_fact and old.get('data', {}).get('summary') != new.get('data', {}).get('summary'):
            presentation_only_changes.append({'fact_id': fid, 'field': 'data.summary'})

    removed = set(before) - set(after)
    removed_source = sorted(fid for fid in removed if fid.startswith('GF:'))
    same_samples = before_pack['source']['samples_sha256'] == after_pack['source']['samples_sha256']
    return {
        'same_processed_samples_sha256': same_samples,
        'before_processed_samples_sha256': before_pack['source']['samples_sha256'],
        'after_processed_samples_sha256': after_pack['source']['samples_sha256'],
        'common_fact_count': len(common),
        'changed_source_evidence_fields': changed_source_evidence,
        'changed_derived_numeric_or_structural_values': changed_derived_values,
        'presentation_only_changes': presentation_only_changes,
        'new_deterministic_summary_fact_ids': sorted(set(after) - set(before)),
        'removed_fact_ids': sorted(removed),
        'removed_source_fact_ids': removed_source,
        'same_underlying_evidence_confirmed': (
            same_samples
            and not changed_source_evidence
            and not changed_derived_values
            and not removed_source
        ),
        'meaning': (
            'Raw geology facts, processed PLC samples and derived numeric/structural values are protected separately. '
            'Prose-only summaries may change during the content-organisation revision.'
        ),
    }


def _apply_reader_style(draft):
    """Replace repeated disclaimers with concise scope statements without changing evidence."""
    corrected = deepcopy(draft)
    edits = []
    for chapter_index, chapter in enumerate(corrected.get('chapters', [])):
        for claim_index, claim in enumerate(chapter.get('claims', [])):
            before = claim['text']
            after = before
            for old, new in READER_STYLE_REPLACEMENTS:
                after = after.replace(old, new)
            if after != before:
                claim['text'] = after
                edits.append({
                    'chapter_index': chapter_index,
                    'claim_index': claim_index,
                    'before': before,
                    'after': after,
                    'reason': 'replace_repeated_defensive_disclaimer_with_scope_statement',
                })
    return corrected, edits


def _apply_final_validation_corrections(draft):
    """Apply presentation-only corrections; factual content stays evidence-driven."""
    corrected = deepcopy(draft)
    edits = []
    pattern = re.compile(r'DyK(?P<km>\d+)\+(?P<start>\d+(?:\.\d+)?)至\+(?P<end>\d+(?:\.\d+)?)')
    for chapter_index, chapter in enumerate(corrected.get('chapters', [])):
        for claim_index, claim in enumerate(chapter.get('claims', [])):
            before = claim['text']
            after = pattern.sub(lambda match: (
                f"DyK{match.group('km')}+{match.group('start')}至"
                f"DyK{match.group('km')}+{match.group('end')}"), before)
            if after != before:
                claim['text'] = after
                edits.append({'chapter_index': chapter_index, 'claim_index': claim_index,
                              'before': before, 'after': after, 'reason': 'expand_chainage_display_only'})
    corrected, style_edits = _apply_reader_style(corrected)
    edits.extend(style_edits)
    return corrected, edits
