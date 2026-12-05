"""Shared analysis: global 5-sigma threshold from the look-elsewhere count, minimum detectable coupling (MDC), false-alarm rates,
and Joseph's four-number scoring (PAPER / WORST / NORMAL / BEST) applied ONLY to instrument/engineering parameters."""
import math
from scipy.stats import norm
P5 = norm.sf(5.0)                      # one-sided 5 sigma
def z_local_for_global5(n_trials):
    p_loc = 1 - (1 - P5) ** (1.0 / n_trials); return float(norm.isf(p_loc)), float(p_loc)
def mdc_from_local5(mde5_local, z_global):
    """Linear estimator: an amplitude detected at local 5 sigma scales to z_global/5 of that for a global 5-sigma detection."""
    return mde5_local * z_global / 5.0
def mdc_from_sigma(sigma, z_global): return sigma * z_global
def four_number(mdc_paper, noise_factors):
    """noise_factors: dict case -> multiplicative factor on the estimator noise from SOURCED instrument specs only.
    Returns MDC per case (MDC scales linearly with estimator noise). Missing case -> None (NOT SCORED)."""
    return {k: (mdc_paper * v if v is not None else None) for k, v in noise_factors.items()}
def counter_integration(mdc, t_factor):
    """Counter (standard): integrating t_factor times longer scales white-noise MDC by 1/sqrt(t_factor)."""
    return mdc / math.sqrt(t_factor)
