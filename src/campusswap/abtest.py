"""A/B test statistics for two proportions (conversion rates).

All functions take successes x and trials n for control (1) and treatment (2).
"""
import math
import numpy as np
from scipy import stats


def wilson_ci(x: int, n: int, alpha: float = 0.05):
    """Wilson score interval for a single proportion."""
    z = stats.norm.ppf(1 - alpha / 2)
    p = x / n
    centre = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    half = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n * n)) / (1 + z**2 / n)
    return centre - half, centre + half


def newcombe_diff_ci(x1, n1, x2, n2, alpha: float = 0.05):
    """Newcombe hybrid-score interval for p2 - p1."""
    p1, p2 = x1 / n1, x2 / n2
    l1, u1 = wilson_ci(x1, n1, alpha)
    l2, u2 = wilson_ci(x2, n2, alpha)
    d = p2 - p1
    return d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2), d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)


def two_prop_ztest(x1, n1, x2, n2) -> dict:
    """Pooled two-proportion z-test. Returns z and two-sided / one-sided (treatment > control) p-values."""
    p1, p2 = x1 / n1, x2 / n2
    pooled = (x1 + x2) / (n1 + n2)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / se
    return {"pooled": pooled, "se": se, "z": z,
            "p_two_sided": 2 * (1 - stats.norm.cdf(abs(z))), "p_one_sided": 1 - stats.norm.cdf(z)}


def fisher_test(x1, n1, x2, n2) -> dict:
    """Fisher exact test on the 2x2 table [[x2, n2-x2], [x1, n1-x1]]."""
    table = [[x2, n2 - x2], [x1, n1 - x1]]
    odds, p = stats.fisher_exact(table)
    return {"odds_ratio": odds, "p_two_sided": p}


def required_sample_size(p1: float, p2: float, alpha: float = 0.05, power: float = 0.8) -> float:
    """Inquiries needed per variation to detect p1 -> p2 (two-sided)."""
    za, zb = stats.norm.ppf(1 - alpha / 2), stats.norm.ppf(power)
    return (za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2


def power_two_prop(p1, p2, n1, n2, alpha: float = 0.05) -> float:
    """Power of the two-sided pooled z-test for unequal group sizes."""
    pooled = (n1 * p1 + n2 * p2) / (n1 + n2)
    se0 = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    se1 = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    zc, d = stats.norm.ppf(1 - alpha / 2), abs(p2 - p1)
    return float(1 - stats.norm.cdf((zc * se0 - d) / se1) + stats.norm.cdf((-zc * se0 - d) / se1))


def srm_check(n1: int, n2: int, expected_share: float = 0.5) -> float:
    """Sample-ratio-mismatch p-value (binomial test of the control share)."""
    return float(stats.binomtest(n1, n1 + n2, expected_share).pvalue)


def summarize(x1, n1, x2, n2) -> dict:
    """One call that returns every number used in the report."""
    p1, p2 = x1 / n1, x2 / n2
    z = two_prop_ztest(x1, n1, x2, n2)
    f = fisher_test(x1, n1, x2, n2)
    lo, hi = newcombe_diff_ci(x1, n1, x2, n2)
    return {
        "control": {"x": x1, "n": n1, "rate": p1, "wilson_ci": wilson_ci(x1, n1)},
        "treatment": {"x": x2, "n": n2, "rate": p2, "wilson_ci": wilson_ci(x2, n2)},
        "abs_lift_pts": (p2 - p1) * 100, "rel_lift_pct": (p2 - p1) / p1 * 100,
        "z": z["z"], "p_two_sided": z["p_two_sided"], "p_one_sided": z["p_one_sided"],
        "fisher_p": f["p_two_sided"], "odds_ratio": f["odds_ratio"],
        "newcombe_ci_pts": (lo * 100, hi * 100),
        "n_required_per_group": required_sample_size(p1, p2),
        "n_required_conservative": required_sample_size(p1, 0.45),
        "power_current": power_two_prop(p1, p2, n1, n2),
        "srm_p_value": srm_check(n1, n2),
    }


def decision(p_value: float, alpha: float = 0.05, power_ok: bool = False) -> str:
    """Simple decision rule used in the project (Kill / Modify-Extend / Scale)."""
    if p_value < alpha and power_ok:
        return "SCALE"
    if p_value <= 0.10:
        return "MODIFY / EXTEND TEST"
    return "KILL" if p_value > 0.20 else "MODIFY / EXTEND TEST"
