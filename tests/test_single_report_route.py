from __future__ import annotations

import ast
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
ROUTE = json.loads((ROOT / 'CURRENT_ROUTE.json').read_text())


def test_official_entry_delegates_only_to_engineering_cli(monkeypatch):
    from tbm_process.engineering_reporting import cli
    calls = []
    monkeypatch.setattr(cli, 'main', lambda: calls.append('engineering'))
    spec = importlib.util.spec_from_file_location('single_report_entry', ROOT / ROUTE['entrypoint'])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert calls == []
    module.main()
    assert calls == ['engineering']
    assert not hasattr(module, 'portable_main')


def test_portable_profile_cannot_start_or_write_output(tmp_path):
    output = tmp_path / 'must_not_exist'
    result = subprocess.run(
        [sys.executable, '-B', str(ROOT / ROUTE['entrypoint']), '--date', '2024-01-06',
         '--profile', 'portable', '--dry-run', '--output-dir', str(output)],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert 'unrecognized arguments' in result.stderr
    assert not output.exists()


@pytest.mark.parametrize('relative_path', ROUTE['retired_report_entries'])
def test_old_report_entry_is_no_longer_in_formal_project(relative_path):
    assert not (ROOT / relative_path).exists()


def test_official_cli_preparation_forwards_same_arguments(monkeypatch, tmp_path):
    from tbm_process.engineering_reporting import cli, pipeline
    seen = {}

    def fake_run(day, folder, paths, **kwargs):
        seen.update(day=day, paths=paths, options=kwargs)
        folder.mkdir(parents=True)
        return {'status': 'test_only_not_a_generated_report'}

    monkeypatch.setattr(pipeline, 'run', fake_run)
    monkeypatch.setattr(sys, 'argv', ['run_integrated_report.py', '--date', '2024-08-17',
                                     '--dry-run', '--output-dir', str(tmp_path)])
    cli.main()
    assert seen['day'] == '2024-08-17'
    assert seen['options']['dry_run'] is True
    assert seen['options']['model'] == 'deepseek-v4-flash'
    assert seen['paths']['analysis'] == ROOT / ROUTE['analysis_cache']


def test_test_only_compatibility_helpers_have_no_cli():
    tree = ast.parse((ROOT / 'tests/report_regression_support.py').read_text())
    assert not any(isinstance(node, ast.If) for node in tree.body)
    assert not any(getattr(node, 'name', '') in {'main', 'portable_main'} for node in tree.body)


def test_sole_route_archive_is_outside_project():
    archive = Path(ROUTE['external_archive'])
    assert ROOT not in archive.parents
    assert ROUTE['dispatch'] == 'tbm_process.engineering_reporting.cli.main'
    assert ROUTE['orchestrator'] == 'tbm_process.engineering_reporting.pipeline.run'
    assert ROUTE['candidate_merges'] == []
