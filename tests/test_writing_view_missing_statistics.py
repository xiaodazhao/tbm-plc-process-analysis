"""No stable data is reportable as a limitation, not an invented median."""
from copy import deepcopy

import pytest

from tbm_process.engineering_reporting.organization import writing_view
from tbm_process.engineering_reporting.writer import model_facts


def case(statistics=None):
    fact = {'fact_id': 'PARAMETER_ANALYSIS_SUMMARY', 'section': '2.1', 'required': True,
            'role': 'computed', 'canonical_text': '合格稳定推进样本不足。',
            'data': {'statistics': {} if statistics is None else statistics, 'qualified_sample_count': 0}}
    return fact, {'facts': [fact], 'report_organization': {'enabled': True}}


def test_no_stable_statistics_keeps_original_limitation_and_five_fields():
    fact, pack = case()
    original = deepcopy(pack)
    assert writing_view(fact, pack) == fact['canonical_text']
    assert model_facts(pack)[0]['canonical_text'] == fact['canonical_text']
    assert set(model_facts(pack)[0]) == {'fact_id', 'section', 'canonical_text', 'required', 'role'}
    assert pack == original


@pytest.mark.parametrize('median', [None, float('nan'), float('inf'), 'unavailable', True])
def test_missing_or_nonfinite_median_does_not_become_a_number(median):
    stats = {field: {'median': 1., 'unit': unit} for field, unit in
             [('advance_speed', 'mm/min'), ('thrust', 'kN'), ('torque', 'kN·m')]}
    stats['thrust']['median'] = median
    fact, pack = case(stats)
    assert writing_view(fact, pack) == fact['canonical_text']


def test_partial_statistics_retains_supported_canonical_text():
    fact, pack = case({'advance_speed': {'median': 12.3, 'unit': 'mm/min'}})
    fact['canonical_text'] = '推进速度中位数12.30mm/min，总推力和刀盘扭矩统计不足。'
    assert writing_view(fact, pack) == fact['canonical_text']
    assert model_facts(pack)[0]['canonical_text'] == fact['canonical_text']


def test_complete_statistics_preserve_existing_format():
    fact, pack = case({field: {'median': value, 'unit': unit} for field, value, unit in
                      [('advance_speed', 0., 'mm/min'), ('thrust', 1000., 'kN'), ('torque', 50., 'kN·m')]})
    assert writing_view(fact, pack) == '稳定推进典型水平：推进速度中位数0.00mm/min、总推力中位数1000.00kN、刀盘扭矩中位数50.00kN·m。'


@pytest.mark.parametrize('statistics', [{}, {'advance_speed': {'median': 12.3}}])
def test_assembly_accepts_empty_or_partial_stable_statistics(tmp_path, statistics):
    from tbm_process.engineering_reporting.assembly import assemble
    fact, _ = case(statistics)
    old_pack = {'facts': [fact], 'response_analysis': {'selected_time_windows': [], 'segment_analyses': []}}
    overview = {'daily_advance': {'start_chainage': 'DyK1+100', 'end_chainage': 'DyK1+101', 'net_change_m': 1},
                'record_count': 10, 'coverage_start': '2024-01-01T00:00:00', 'coverage_end': '2024-01-01T01:00:00',
                'advancing_seconds': 10, 'nonadvancing_observed_seconds': 20}
    package = {'daily_overview': overview, 'source': {'samples': 'not_opened.csv', 'samples_sha256': 'fixture'}}
    activities = {'daily': {'rate_m_per_advancing_hour': None, 'advancing_share_percent': 1,
                            'stable_statistics': statistics}, 'selected_activities': []}
    evidence = {'date': '2024-01-01', 'day_range_m': [1100, 1101], 'ahead_range_m': [1101, 1121],
                'prior_geology': [], 'historical_sketch_context': []}
    result = assemble('2024-01-01', tmp_path, package, old_pack, activities, evidence,
                      {'design_rows': [], 'design_risk_rows': []}, [], {'attention_events': []}, [])
    facts = {f['fact_id']: f for f in result['facts']}
    assert facts['PARAMETER_ANALYSIS_SUMMARY']['canonical_text'] == '合格稳定推进样本不足。'
    if not statistics:
        assert 'PLC_RESPONSE_CONTEXT' not in facts
    else:
        assert '12.30mm/min' in facts['PLC_RESPONSE_CONTEXT']['canonical_text']
        assert '总推力中位数' not in facts['PLC_RESPONSE_CONTEXT']['canonical_text']
