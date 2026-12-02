from __future__ import annotations

import hashlib
import json
from pathlib import Path

from tbm_process.final_reporting.common import read_json, write_json
from tbm_process.final_reporting.integrated_facts import build_integrated_facts, build_llm_input
from tbm_process.final_reporting.integrated_llm import build_plan_request
from tbm_process.final_reporting.plc import build_front_facts, enrich_plc_facts


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets/portable_30"


def test_portable_dataset_manifest_and_inputs() -> None:
    manifest = json.loads((DATASET / "MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["day_count"] == 30
    assert len(manifest["days"]) == 30
    assert manifest["raw_plc_or_pdf_included"] is False
    for day in manifest["days"]:
        assert (DATASET / "analysis/processed_samples" / f"{day}.csv").is_file()
        assert (DATASET / "analysis/structured_full_days" / f"{day}.json").is_file()
        assert (DATASET / "geology/evidence/prepared_days" / day / "03_v2_content_units.json").is_file()
    for row in manifest["files"]:
        path = DATASET / row["path"]
        assert path.stat().st_size == row["size_bytes"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row["sha256"]


def test_cached_fact_fixture_remains_readable_without_report_cli(tmp_path: Path) -> None:
    day = "2024-01-06"
    analysis = DATASET / "analysis"
    plc, samples, meta = build_front_facts(day, plc_project=ROOT, analysis_dir=analysis)
    plc = enrich_plc_facts(
        plc, samples, structured_day_path=analysis / "structured_full_days" / f"{day}.json"
    )
    assert meta["validation"]["passed"]
    geology = read_json(DATASET / "geology/evidence/prepared_days" / day / "03_v2_content_units.json")
    package = build_integrated_facts(plc, geology)
    request = build_plan_request(build_llm_input(package), model="test-only-unsent-request")
    write_json(tmp_path / "unsent_fixture_request.json", request)
    assert package["plc_platform_count"] > 0
    assert sum(row["source"]["domain"] == "geology" for row in package["facts"]) > 0
    assert request["messages"]
