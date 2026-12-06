#!/usr/bin/env python3
"""FEEDING test twin: calibrate-first sensitivity twin for a per-split energy shortfall epsilon.

Built to the criteria in companion/science-notes/FEEDING-TEST-PREREG.md (committed before this file).
The twin shows what a laboratory could detect. It does not show whether nature does it.
Instrument numbers: ONLY the three published calorimeter figures in section 5 of the pre-registration.
Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).
Run:  PYTHONPATH=src python3 companion/figures/feeding_twin.py
"""
import json, os, sys, math
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from vbench import analysis as A  # noqa: E402

H = 6.62607015e-34                     # J s, exact
E_6GHZ = H * 6.0e9                     # one 6 GHz microwave photon [computed]
E_GOVENIUS = 1.1e-21                   # J, Govenius 2016 threshold pulse (reference line only)
Z_POWER = float(stats.norm.isf(0.10))  # 90% power -> 1.2816
CREDIT = "Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)"

# (name, label, delta_E [J], tau [s], source). Only sourced figures; see the pre-registration section 5.
PLATFORMS = [
    ("A", "A: NIS thermometer (Gasparinetti 2015)", 2.3e-20, 100e-6),
    ("B", "B: SNS nanobolometer (Kokkoniemi 2019)", 0.3e-21, 30e-6),
    ("C", "C: graphene bolometer (Kokkoniemi 2020)", 20e-24, 500e-9),
]
M_MAX = 12
N_LIST = [1e4, 1e6, 1e8, 1e10]
rng = np.random.default_rng(20261205)


def z_loc(M):
    return A.z_local_for_global5(M)[0]


def eps_min(dE, N, M, f_sys=0.0):
    """epsilon giving 90% power at the global 5-sigma threshold. f_sys: ASSUMED systematic ON-OFF offset as a fraction of dE."""
    return (z_loc(M) + Z_POWER) * dE * math.sqrt(2.0 / N + f_sys ** 2)


def n_needed(dE, eps, M):
    return 2.0 * ((z_loc(M) + Z_POWER) * dE / eps) ** 2


def suff_stats(N, T, sigma, shift, rng):
    """Exact sufficient statistics of T independent trials: (OFF mean, ON mean, var OFF, var ON). shift = injected shortfall."""
    mo = rng.normal(0.0, sigma / math.sqrt(N), T)
    mn = rng.normal(-shift, sigma / math.sqrt(N), T)
    vo = sigma ** 2 * rng.chisquare(N - 1, T) / (N - 1)
    vn = sigma ** 2 * rng.chisquare(N - 1, T) / (N - 1)
    return mo, mn, vo, vn


def zstat(mo, mn, vo, vn, N):
    return (mo - mn) / np.sqrt(vo / N + vn / N)


def calibrate(plat):
    name, label, dE, tau = plat
    out = {"platform": name}
    # C1: raw cycle data, null, T=20,000 trials, N=1,000 per arm
    T1, N1, chunk = 20000, 1000, 2000
    zs = []
    for _ in range(T1 // chunk):
        off = rng.normal(0.0, dE, (chunk, N1)); on = rng.normal(0.0, dE, (chunk, N1))
        zs.append((off.mean(1) - on.mean(1)) / np.sqrt(off.var(1, ddof=1) / N1 + on.var(1, ddof=1) / N1))
    z = np.concatenate(zs)
    df1 = 2 * N1 - 2
    exp_sd = math.sqrt(df1 / (df1 - 2))
    out["C1"] = {"T": T1, "N": N1, "mean_z": float(z.mean()), "sd_z": float(z.std(ddof=1)), "expected_sd_t": exp_sd,
                 "mean_pass": bool(abs(z.mean()) <= 4 / math.sqrt(T1)),
                 "sd_pass": bool(abs(z.std(ddof=1) - 1.0) <= 4 / math.sqrt(2 * T1))}
    # C2: false-positive rate at one-sided p = 0.00135 (Student t, df 1998), sufficient statistics, 2,000,000 trials
    T2, p2 = 2_000_000, 0.00135
    thr = float(stats.t.isf(p2, df1))
    mo, mn, vo, vn = suff_stats(N1, T2, dE, 0.0, rng)
    fr = float((zstat(mo, mn, vo, vn, N1) > thr).mean()); se = math.sqrt(p2 * (1 - p2) / T2)
    out["C2"] = {"T": T2, "threshold_t": thr, "expected": p2, "observed": fr, "se": se, "pass": bool(abs(fr - p2) <= 4 * se)}
    # C3: look-elsewhere, M=12 independent statistics per trial, Sidak threshold for global p=0.01, 200,000 trials
    T3 = 200_000
    p_loc = 1 - (1 - 0.01) ** (1.0 / M_MAX)
    thr3 = float(stats.t.isf(p_loc, df1))
    zmax = np.full(T3, -np.inf)
    for _ in range(M_MAX):
        mo, mn, vo, vn = suff_stats(N1, T3, dE, 0.0, rng)
        zmax = np.maximum(zmax, zstat(mo, mn, vo, vn, N1))
    fr3 = float((zmax > thr3).mean()); se3 = math.sqrt(0.01 * 0.99 / T3)
    out["C3"] = {"T": T3, "M": M_MAX, "threshold_t": thr3, "expected": 0.01, "observed": fr3, "se": se3, "pass": bool(abs(fr3 - 0.01) <= 4 * se3)}
    # C4: injection recovery at eps_min (M=12, N=1e6), plus 0.5x and 2x
    T4, N4 = 200_000, 10 ** 6
    e0 = eps_min(dE, N4, M_MAX)
    thr4 = float(stats.t.isf(A.z_local_for_global5(M_MAX)[1], 2 * N4 - 2))
    c4 = {"N": N4, "eps_min_J": e0, "threshold_t": thr4, "T": T4}
    for tag, mult in (("0.5x", 0.5), ("1x", 1.0), ("2x", 2.0)):
        mo, mn, vo, vn = suff_stats(N4, T4, dE, mult * e0, rng)
        c4["frac_" + tag] = float((zstat(mo, mn, vo, vn, N4) > thr4).mean())
    se4 = math.sqrt(0.9 * 0.1 / T4)
    c4["se_1x"] = se4; c4["pass"] = bool(abs(c4["frac_1x"] - 0.90) <= 4 * se4)
    out["C4"] = c4
    out["calibrated"] = bool(out["C1"]["mean_pass"] and out["C1"]["sd_pass"] and out["C2"]["pass"] and out["C3"]["pass"] and out["C4"]["pass"])
    return out


def sensitivity(plat):
    name, label, dE, tau = plat
    r = {"platform": name, "label": label, "delta_E_J": dE, "tau_s": tau, "eps_min_J": {}, "eps_min_over_dE": {}}
    for M in (1, M_MAX):
        r["eps_min_J"][str(M)] = {f"{N:.0e}": eps_min(dE, N, M) for N in N_LIST}
        r["eps_min_over_dE"][str(M)] = {f"{N:.0e}": eps_min(dE, N, M) / dE for N in N_LIST}
    r["N_to_reach_6GHz_photon"] = {}
    for M in (1, M_MAX):
        n = n_needed(dE, E_6GHZ, M)
        r["N_to_reach_6GHz_photon"][str(M)] = {"N_per_arm": n, "total_cycles": 2 * n, "run_time_s": 10 * tau * n}
    return r


def figure(results, path):
    BG, FG, GRID = "#0e1117", "#e6e6e6", "#2a2f3a"
    plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG,
                         "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#555b66", "font.size": 9, "font.family": "DejaVu Sans"})
    cols = {"A": "#f2a65a", "B": "#6fc3df", "C": "#9be564"}
    N = np.logspace(2, 12, 400)
    fig, ax = plt.subplots(1, 2, figsize=(13.5, 5.6))
    a = ax[0]
    for nm, lab, dE, tau in PLATFORMS:
        a.loglog(N, [eps_min(dE, n, M_MAX) for n in N], color=cols[nm], lw=2, label=lab + ", M=12")
        a.loglog(N, [eps_min(dE, n, 1) for n in N], color=cols[nm], lw=1, ls="--")
    a.axhline(E_6GHZ, color="#ff6b8b", lw=1, ls=":"); a.text(1.3e2, E_6GHZ * 1.25, "one 6 GHz photon, h x 6 GHz = 3.98e-24 J [computed]", color="#ff6b8b", fontsize=8)
    a.axhline(E_GOVENIUS, color="#bbbbbb", lw=1, ls=":"); a.text(1.3e2, E_GOVENIUS * 1.25, "Govenius 2016 threshold pulse, 1.1e-21 J (reference only)", color="#bbbbbb", fontsize=8)
    a.set_xlabel("cycles per arm, N (ON and N OFF)"); a.set_ylabel("smallest detectable shortfall per split, epsilon_min (J)")
    a.set_title("Statistics-only sensitivity: 90% power at global 5 sigma\nsolid: 12 models scanned (z_local 5.459); dashed: 1 model (z 5.000)", fontsize=9.5)
    a.set_ylim(1e-28, 1e-17); a.grid(color=GRID, lw=0.5); a.legend(loc="lower left", fontsize=8, facecolor=BG, edgecolor="#555b66")
    b = ax[1]
    nm, lab, dE, tau = PLATFORMS[2]
    for f, st, nm2 in ((0.0, "-", "no systematic floor (as in the left panel)"), (0.01, "--", "ASSUMED floor 1% of delta_E"), (0.10, "-.", "ASSUMED floor 10% of delta_E")):
        b.loglog(N, [eps_min(dE, n, M_MAX, f) for n in N], color=cols["C"], ls=st, lw=2 if f == 0 else 1.4, label=nm2)
    b.axhline(E_6GHZ, color="#ff6b8b", lw=1, ls=":")
    b.set_xlabel("cycles per arm, N"); b.set_ylabel("epsilon_min (J), platform C, 12 models")
    b.set_title("Illustration only: a systematic ON-versus-OFF offset sets a floor\nthe floors are ASSUMED, not sourced; no headline number uses them", fontsize=9.5)
    b.set_ylim(1e-26, 1e-21); b.grid(color=GRID, lw=0.5); b.legend(loc="upper right", fontsize=8, facecolor=BG, edgecolor="#555b66")
    fig.text(0.5, 0.012, "TWIN, not data. Shows what a lab could detect, not whether nature does it. Gaussian single-shot noise = published energy resolution (assumption A1). " + CREDIT,
             ha="center", fontsize=8, color="#aaaaaa")
    fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(path, dpi=140); plt.close(fig)


def main():
    cal = [calibrate(p) for p in PLATFORMS]
    sens = [sensitivity(p) for p in PLATFORMS]
    out = {"credit": CREDIT, "z_power": Z_POWER, "z_local_M1": z_loc(1), "z_local_M12": z_loc(M_MAX), "E_6GHz_J": E_6GHZ,
           "assumption_A1": "published energy resolution used as 1-sigma single-shot Gaussian noise, independent between cycles",
           "calibration": cal, "sensitivity": sens, "all_calibrated": all(c["calibrated"] for c in cal)}
    with open(os.path.join(HERE, "feeding_twin.json"), "w") as f:
        json.dump(out, f, indent=1)
    figure(out, os.path.join(HERE, "feeding-test-sensitivity.png"))
    print(json.dumps({"all_calibrated": out["all_calibrated"], "z_local_M12": out["z_local_M12"]}))
    for c in cal:
        print(c["platform"], "C1", c["C1"], "\n  C2", c["C2"], "\n  C3", c["C3"], "\n  C4", c["C4"], "\n  calibrated", c["calibrated"])
    for s in sens:
        print(s["platform"], s["eps_min_J"], s["N_to_reach_6GHz_photon"])


if __name__ == "__main__":
    main()
