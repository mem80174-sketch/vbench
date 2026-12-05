"""Light-shining-through-wall (LSW) twin of ALPS I for hidden photons (kinetic mixing chi).
Conversion probability through production x regeneration in vacuum: P = 16 chi^4 sin^2(q L_prod/2) sin^2(q L_reg/2), q = m^2/(2 omega).
INPUTS (from the paper, arXiv:1004.1313): the six Table-1 95% probability limits (1.14e-25 ... 10.8e-25 by configuration), photon wavelength 532 nm (2.33 eV),
production / regeneration vacuum-tube lengths 8.4 m / 7.6 m (Fig. 1 labels).
CALIBRATION TARGET: the hidden-photon chi floor of the ALPS region in the paper's Fig. 5, vector-digitised: 2.911e-7 (the paper text does not quote it; an earlier '~2e-7'
was unsourced and is withdrawn). The twin floor is (P_best/16)^(1/4) = 2.905e-7, ratio 0.998. Because the floor is just the P->chi conversion, this validates the
conversion and the data-set choice. SHAPE: against the digitised Fig. 5 curve (data/alps1_fig5_digitised.csv, a digitisation of a published figure, see data/NOTICE.md)
the unfitted twin curve is within [0.975, 1.046] (median 1.014) over 0.105-0.66 meV; above ~0.7 meV the published limit combines several data sets/pressures and the twin lies above it.
Twins validate design/sensitivity, not new physics."""
import numpy as np
ALPS1_P = {"on_par_vac": 2.25e-25, "on_par_Ar": 10.8e-25, "on_perp_vac": 2.08e-25, "on_perp_Ar": 5.22e-25, "off_vac": 1.14e-25, "off_Ar": 3.11e-25}
OMEGA_EV = 2.33; L_PROD = 8.4; L_REG = 7.6; HBARC_EV_M = 1.97327e-7; PUBLISHED_CHI = 2.911e-7   # PUBLISHED_CHI: digitised Fig. 5 floor
def chi_limit(P, m_ev):
    q = np.asarray(m_ev) ** 2 / (2 * OMEGA_EV) / HBARC_EV_M
    s = np.abs(np.sin(q * L_PROD / 2) * np.sin(q * L_REG / 2))
    return (P / 16.0) ** 0.25 / np.sqrt(np.maximum(s, 1e-30))
def chi_floor(P): return (P / 16.0) ** 0.25
def shape_ratio(lo=1.05e-4, hi=6.6e-4):
    """twin / digitised-Fig.5 chi limit over [lo, hi] eV (P = best Table-1 row)."""
    import csv, os
    f = os.path.join(os.path.dirname(__file__), "data", "alps1_fig5_digitised.csv")
    r = [(float(a["mass_eV"]), float(a["chi_lower_boundary"])) for a in csv.DictReader(open(f))]
    m = np.array([x for x, _ in r]); c = np.array([y for _, y in r]); s = (m >= lo) & (m <= hi)
    return chi_limit(min(ALPS1_P.values()), m[s]) / c[s]
def calibration():
    best = min(ALPS1_P.values()); worst = max(ALPS1_P.values()); mid = float(np.median(list(ALPS1_P.values())))
    return dict(twin_chi_floor=chi_floor(best), published_chi=PUBLISHED_CHI, ratio=chi_floor(best) / PUBLISHED_CHI,
                four_number=dict(PAPER=chi_floor(best), WORST=chi_floor(worst), NORMAL=chi_floor(mid), BEST=None))
