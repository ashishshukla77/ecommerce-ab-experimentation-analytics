from src.statistics import two_proportion_test, sample_size_per_arm, decision

def test_two_proportion_result_keys():
    r = two_proportion_test(40, 500, 60, 500)
    assert 0 <= r["p_value"] <= 1
    assert r["treatment_rate"] > r["control_rate"]
    assert r["ci_low"] < r["ci_high"]

def test_sample_size_is_positive():
    n = sample_size_per_arm(0.10, 0.01)
    assert n > 0

def test_decision_logic():
    r = {
        "p_value": 0.01,
        "absolute_lift": 0.01,
    }
    assert decision(r, 0.005, 0.05) == "LAUNCH"
