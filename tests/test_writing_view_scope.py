"""Presentation must preserve already-scoped evidence; fixtures are unit-test inputs."""
from copy import deepcopy

import pytest

from tbm_process.engineering_reporting.organization import writing_view
from tbm_process.engineering_reporting.writer import model_facts,numeric_tokens


def fixture(scope='day'):
    hit=[1017235.,1017237.] if scope=='day' else [1017237.,1017245.]
    local='DyK1017+239位置附近存在掉块风险。'
    quote='岩体破碎，建议Ⅴ级围岩施工。'
    canonical=('TSP资料可用日期2024-08-08，原预报范围DyK1017+228.00至DyK1017+245.00，'
               f'本范围交集DyK1017+{hit[0]-1017000:.2f}至DyK1017+{hit[1]-1017000:.2f}。适用原文：'+quote)
    if scope=='ahead':canonical+=local
    f=dict(fact_id='GF:test:'+scope,section='3.1' if scope=='day' else '3.3',role='prior_forecast',
           required=True,canonical_text=canonical,data=dict(document_type='TSP',original_quote=quote+local,
           original_range_m=[1017228.,1017245.],day_intersection_m=[1017235.,1017237.],
           ahead_intersection_m=[1017237.,1017245.]))
    return f,dict(facts=[f],report_organization={'enabled':True})


def test_outside_point_not_reintroduced():
    f,p=fixture();text=writing_view(f,p)
    assert '239' not in text
    assert not numeric_tokens(text)-numeric_tokens(f['canonical_text'])
    assert model_facts(p)[0]['canonical_text']==text


def test_ahead_point_is_not_deleted():
    f,p=fixture('ahead')
    assert '+239位置附近存在掉块风险' in writing_view(f,p)


def test_explicit_grade_from_canonical_is_preserved():
    f,p=fixture();f['data']['original_quote']='岩体破碎。'
    f['canonical_text']=f['canonical_text'].replace('建议Ⅴ级围岩施工','建议围岩等级Ⅳ')
    assert '建议围岩等级Ⅳ' in writing_view(f,p)


def test_legacy_format_retains_canonical_not_full_data():
    f,p=fixture();f['canonical_text']='TSP预测岩体破碎；资料范围以事实记录为准。'
    assert writing_view(f,p)==f['canonical_text']


def test_fact_bundle_not_mutated():
    f,p=fixture();before=deepcopy(p);model_facts(p)
    assert p==before


def test_numeric_guard_still_rejects_injected_number(monkeypatch):
    f,p=fixture()
    monkeypatch.setattr('tbm_process.engineering_reporting.organization.writing_view',lambda fact,pack:fact['canonical_text']+'新增777.7。')
    with pytest.raises(ValueError,match='writing_view_added_unsupported_number'):model_facts(p)


def test_relative_clause_removal_does_not_restore_parent_quote():
    f,p=fixture();f['canonical_text']=f['canonical_text'].replace('适用原文：','适用原文：该段围岩较前段变差。')
    text=writing_view(f,p)
    assert '较前段' not in text and '239' not in text and '岩体破碎' in text


def overview_case():
    f, pack = fixture()
    f['canonical_text'] += 'DyK1017+236位置附近存在出水风险。'
    overview = dict(fact_id='OVERVIEW_GEOLOGY', section='1', required=True,
                    role='geological_background_not_today_observation',
                    canonical_text='当日地质背景：'+f['canonical_text'],
                    data={'original_fact_ids': [f['fact_id']]})
    pack['facts'].append(overview)
    return f, overview, pack


def test_overview_keeps_inside_point_and_does_not_reopen_parent_quote():
    f, overview, pack = overview_case()
    text = writing_view(overview, pack)
    assert '+236位置附近存在出水风险' in text
    assert '+239' not in text
    assert not numeric_tokens(text)-numeric_tokens(overview['canonical_text'])
    assert model_facts(pack)[-1]['canonical_text'] == text


def test_overview_grade_clause_does_not_delete_rock_and_joint_description():
    f, overview, pack = overview_case()
    f['canonical_text'] = f['canonical_text'].replace('适用原文：', '适用原文：岩体破碎，节理裂隙发育，')
    text = writing_view(overview, pack)
    assert '岩体破碎' in text and '节理裂隙发育' in text
    assert '按Ⅴ级围岩' not in text
    assert '建议围岩等级' not in text


def test_overview_projection_does_not_mutate_structured_evidence():
    _, _, pack = overview_case()
    before = deepcopy(pack)
    model_facts(pack)
    assert pack == before
