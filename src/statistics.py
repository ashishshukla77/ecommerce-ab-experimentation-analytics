from math import ceil
import numpy as np
from scipy.stats import norm
from statsmodels.stats.proportion import proportions_ztest
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

def conversion_rate(converted, total) -> float:
    if total <= 0:
        raise ValueError("Total must be positive.")
    return float(converted / total)

def two_proportion_test(control_converted, control_total, treatment_converted, treatment_total, alpha=0.05):
    counts = np.array([treatment_converted, control_converted])
    nobs = np.array([treatment_total, control_total])
    z_stat, p_value = proportions_ztest(counts, nobs, alternative="two-sided")

    p_t = treatment_converted / treatment_total
    p_c = control_converted / control_total
    diff = p_t - p_c

    se = np.sqrt(
        p_t * (1 - p_t) / treatment_total
        + p_c * (1 - p_c) / control_total
    )
    critical = norm.ppf(1 - alpha / 2)
    ci_low = diff - critical * se
    ci_high = diff + critical * se

    relative_lift = diff / p_c if p_c > 0 else np.nan

    return {
        "control_rate": float(p_c),
        "treatment_rate": float(p_t),
        "absolute_lift": float(diff),
        "relative_lift": float(relative_lift),
        "z_stat": float(z_stat),
        "p_value": float(p_value),
        "ci_low": float(ci_low),
        "ci_high": float(ci_high),
        "significant": bool(p_value < alpha),
    }

def sample_size_per_arm(baseline_rate, absolute_lift, alpha=0.05, power=0.80):
    if not (0 < baseline_rate < 1):
        raise ValueError("baseline_rate must be between 0 and 1.")
    if absolute_lift <= 0 or baseline_rate + absolute_lift >= 1:
        raise ValueError("absolute_lift must produce a valid treatment rate.")

    effect = proportion_effectsize(baseline_rate, baseline_rate + absolute_lift)
    analysis = NormalIndPower()
    n = analysis.solve_power(effect_size=effect, alpha=alpha, power=power, ratio=1.0, alternative="two-sided")
    return int(ceil(n))

def decision(result, min_practical_lift=0.005, alpha=0.05):
    if result["p_value"] < alpha:
        if result["absolute_lift"] >= min_practical_lift:
            return "LAUNCH"
        return "DO_NOT_LAUNCH"
    return "INCONCLUSIVE"
