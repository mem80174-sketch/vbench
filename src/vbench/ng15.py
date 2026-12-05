"""NANOGrav 15-yr gravitational-wave background spectral pipeline (power-law fit to the public HD free-spectrum KDE).
DATA: NANOGrav 15-yr data set, HD free spectrum (ceffyl KDE: freqs, log10rhogrid, density), Zenodo record 8060824 (first 14 frequency bins used; CC-BY 4.0, verified on the Zenodo API; arrays copied unchanged, see data/NOTICE.md).
CALIBRATION TARGET (Agazie et al. 2023, ApJL 951, L8): free-gamma amplitude A = 6.4 +4.2/-2.7 e-15 (90%), gamma = 3.2 +- 0.6 (as quoted in the same paper); gamma fixed 13/3: A = 2.4 +0.7/-0.6 e-15 (90%).
Test: the maximum-likelihood fit lies inside the published 90% intervals (max-likelihood vs published posterior median: agreement test only)."""
import os, numpy as np
from scipy.optimize import minimize
NB = 14; H100 = 3.2408e-18; FYR = 1 / (365.25 * 86400)
_D = os.path.join(os.path.dirname(__file__), "data", "ng15_hd_ceffyl")
F = np.load(os.path.join(_D, "freqs.npy"))[:NB]; G = np.load(os.path.join(_D, "log10rhogrid.npy")); DEN = np.load(os.path.join(_D, "density.npy"))[0, :NB]; T = 1 / F[0]
def rho_from_omh2(f, om):
    hc2 = 3 * H100 ** 2 * om / (2 * np.pi ** 2 * f ** 2)
    return 0.5 * np.log10(np.maximum(hc2 / (12 * np.pi ** 2 * f ** 3 * T), 1e-300))
def om_pl(f, la, gam):
    hc2 = (10 ** la * (f / FYR) ** ((3 - gam) / 2)) ** 2; return 2 * np.pi ** 2 * f ** 2 * hc2 / (3 * H100 ** 2)
def loglike(rho): return float(sum(np.interp(np.clip(rho[i], G[0], G[-1]), G, DEN[i]) for i in range(NB)))
def chi2(p, fixed_gamma=None):
    la, gam = (p[0], fixed_gamma) if fixed_gamma is not None else p
    if not (-16 <= la <= -13.5) or not (2 <= gam <= 6.5): return 1e9
    return -2 * loglike(rho_from_omh2(F, om_pl(F, la, gam)))
def fit_power_law(fixed_gamma=None, starts=8, seed=1):
    rng = np.random.default_rng(seed); best = None
    for k in range(starts):
        s = np.array([-14.6, 13 / 3]) if k == 0 else np.array([rng.uniform(-16, -13.5), rng.uniform(2, 6.5)])
        if fixed_gamma is not None: s = s[:1]
        r = minimize(lambda p: chi2(p, fixed_gamma), s, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=4000))
        if best is None or r.fun < best.fun: best = r
    return float(best.fun), [float(v) for v in best.x]
def calibration():
    _, (la, g) = fit_power_law(); _, (la13,) = fit_power_law(fixed_gamma=13 / 3); A, A13 = 10 ** la, 10 ** la13
    ok = (6.4e-15 - 2.7e-15 <= A <= 6.4e-15 + 4.2e-15) and (3.2 - 0.6 <= g <= 3.2 + 0.6) and (2.4e-15 - 0.6e-15 <= A13 <= 2.4e-15 + 0.7e-15)
    return dict(A_free=A, gamma=g, A_fixed_13_3=A13, inside_published_intervals=bool(ok))
