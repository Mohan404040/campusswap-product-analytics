import math
from campusswap import abtest


def test_ztest_matches_report():
    z = abtest.two_prop_ztest(12, 42, 7, 12)
    assert round(z["z"], 3) == 1.904
    assert round(z["p_two_sided"], 4) == 0.0569
    assert round(z["p_one_sided"], 4) == 0.0285


def test_fisher_and_odds_ratio():
    f = abtest.fisher_test(12, 42, 7, 12)
    assert round(f["p_two_sided"], 4) == 0.0867
    assert math.isclose(f["odds_ratio"], 3.5)


def test_newcombe_interval_crosses_zero_narrowly():
    lo, hi = abtest.newcombe_diff_ci(12, 42, 7, 12)
    assert round(lo * 100, 2) == -0.58 and round(hi * 100, 2) == 54.85


def test_sample_size_and_power():
    assert round(abtest.required_sample_size(12 / 42, 7 / 12)) == 40
    assert round(abtest.required_sample_size(12 / 42, 0.45)) == 131
    assert 0.45 < abtest.power_two_prop(12 / 42, 7 / 12, 42, 12) < 0.50


def test_srm_flags_uneven_split():
    assert abtest.srm_check(42, 12) < 0.001
    assert abtest.srm_check(27, 27) > 0.9


def test_decision_rule():
    assert abtest.decision(0.057) == "MODIFY / EXTEND TEST"
    assert abtest.decision(0.30) == "KILL"
    assert abtest.decision(0.01, power_ok=True) == "SCALE"


def test_wilson_interval_bounds():
    lo, hi = abtest.wilson_ci(12, 42)
    assert 0.17 < lo < 0.18 and 0.43 < hi < 0.44
