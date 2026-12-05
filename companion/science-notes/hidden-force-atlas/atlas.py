#!/usr/bin/env python3
"""HIDDEN-FORCE ATLAS figure (DRAFT, not posted). Reads data/*.csv (run build_data.py first) and draws six panels:
A universal Yukawa, A2/A3 q=B and q=B-L Yukawa, B dark-photon, C Delta Neff, D cluster sigma/m, E LZ, F quoted numbers that are NOT map curves.
Quoted (verified, or digitised from the cited figure with a calibration check) = black/blue/green; our own derivations/forecasts = red/orange dashed. Writes HIDDEN-FORCE-ATLAS.png and .pdf."""
import csv, os, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
R = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
fig, ax = plt.subplots(2, 4, figsize=(24, 11))
DG = R("digitised_curves.csv")
def dc(i): return [r for r in DG if r["id"] == i]
def pl(a, rows, **k):
    rows = sorted(rows, key=lambda r: float(r["x"])); return a.plot([float(r["x"]) for r in rows], [float(r["y"]) for r in rows], **k)
# A  universal Yukawa
a = ax[0, 0]
for i, c, lab in (("EotWash2020", "k", "QUOTED (digitised, vector): Eot-Wash 2020"), ("EotWash2007", "tab:blue", "QUOTED (digitised, vector): Eot-Wash 2007"), ("EotWash2004", "tab:cyan", "QUOTED (digitised, vector): Eot-Wash 2004")):
    pl(a, dc(i), color=c, lw=1.6, label=lab)
for r in R("yukawa_quoted.csv"): a.plot([float(r["x"])], [float(r["y"])], "s", color="k", ms=5)
dd = R("yukawa_derived.csv")
for r in dd:
    if r["kind"] == "line": a.hlines(float(r["y"]), float(r["x"]), 1e13, color="tab:red", lw=2, label="OURS (derived): Cassini -> alpha (lambda >> 1 AU)")
for nm, c in (("LIMBLOCK-PAPER", "tab:orange"), ("LIMBLOCK-WORST", "tab:brown")):
    s_ = [r for r in dd if r["id"] == nm]; a.plot([float(r["x"]) for r in s_], [float(r["y"]) for r in s_], "--", color=c, label="OURS (forecast, 5 sigma): LIMB-LOCK " + nm.split("-")[1])
a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(2e-6, 1e13); a.set_ylim(1e-12, 1e6); a.set_xlabel("range lambda (m)"); a.set_ylabel("|alpha|"); a.set_title("A. Universal Yukawa V = V_N[1 + alpha e^{-r/lambda}]"); a.legend(fontsize=6, loc="lower left")
# A2, A3  composition-dependent (charge q) Yukawa
for a, pid, q_ in ((ax[0, 1], "A2", "B"), (ax[0, 2], "A3", "B-L")):
    for i, c, ls, lab in (("MICROSCOPE-first-results-q=" + q_, "k", "-", "MICROSCOPE 2018 (first results)"), ("EotWash-2008/2012-EP-q=" + q_, "tab:blue", "--", "Eot-Wash EP (2008/2012)"), ("LLR-Yukawa-q=" + q_, "tab:red", "-.", "LLR"), ("EotWash-1999-q=" + q_, "tab:green", ":", "Eot-Wash 1999")):
        pl(a, dc(i), color=c, ls=ls, lw=1.6, label="QUOTED (raster-digitised): " + lab)
    a.set_xscale("log"); a.set_yscale("log"); a.set_xlabel("range lambda (m)"); a.set_ylabel("|alpha| (Yukawa on charge q = %s)" % q_); a.set_title("%s. Yukawa coupled to q = %s (Berge+ 2018 Fig. %s)" % (pid, q_, "1" if q_ == "B" else "2")); a.legend(fontsize=6, loc="upper right")
# B dark photon
a = ax[0, 3]
for i, c, lab in (("ALPS1fig5-lower_boundary", "tab:olive", "QUOTED (vector-digitised): ALPS I 2010"), ("ALPS2fig5-previous_laboratory", "gray", "QUOTED (compiled by ALPS II): previous laboratory"), ("ALPS2fig5-CAST", "tab:cyan", "QUOTED (compiled by ALPS II): CAST"), ("ALPS2fig5-ALPS_II_this_work", "tab:green", "QUOTED (digitised): ALPS II first science")):
    s_ = sorted(dc(i), key=lambda r: float(r["x"])); a.plot([float(r["x"]) for r in s_], [float(r["y"]) for r in s_], color=c, lw=1.4, label=lab)
tw = R("darkphoton_twin_curve.csv"); a.plot([float(r["m_eV"]) for r in tw], [float(r["eps_95_twin_PAPER"]) for r in tw], "--", color="tab:red", label="OURS: ALPS-I LSW twin (matches digitised ALPS I within 5% for 0.1-0.66 meV)")
a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(1e-5, 1e-2); a.set_ylim(1e-9, 1e-5); a.set_xlabel("hidden-photon mass (eV)"); a.set_ylabel("kinetic mixing epsilon"); a.set_title("B. Dark photon (LSW)"); a.legend(fontsize=6)
# C
a = ax[1, 0]; rows = R("neff_curves.csv")
for lab in dict.fromkeys(r["content"] for r in rows):
    s = [r for r in rows if r["content"] == lab]; a.loglog([float(r["T_prime_over_T"]) for r in s], [float(r["delta_Neff"]) for r in s], label="OURS: " + lab)
for r in R("neff_limits.csv"):
    if "Planck 2018 TT" in r["dataset"] or "ACT DR6" in r["dataset"] or "BBN only" in r["dataset"]: a.axhline(float(r["dN95_truncated_dN>=0_(ours)"]), ls=":", lw=1, label="95%% %s: %.2f (ours from QUOTED Neff)" % (r["dataset"][:22], float(r["dN95_truncated_dN>=0_(ours)"])))
a.set_xlabel("T'/T"); a.set_ylabel("Delta Neff"); a.set_ylim(1e-4, 1e2); a.set_title("C. Neff (decoupled hidden sector)"); a.legend(fontsize=5.5)
# D
a = ax[1, 1]; cd = R("cluster_derived.csv"); a.semilogy([float(r["v_km_s"]) for r in cd], [float(r["sigmaT_over_m_cm2_g"]) for r in cd], "o--", color="tab:red", label="OURS: unscreened mirror plasma (Rutherford)")
for r in R("cluster_lz_quoted.csv"):
    if r["panel"] == "D": a.axhline(float(r["y"]), color="k", ls=":", label="QUOTED: %s %s cm^2/g" % (r["id"], r["y"]))
a.set_xlabel("collision velocity (km/s)"); a.set_ylabel("sigma/m (cm^2/g)"); a.set_title("D. Cluster-merger self-interaction"); a.legend(fontsize=6)
# E
a = ax[1, 2]
for i, c, ls, lab in (("LZ_2025_power_constrained_90CL", "k", "-", "LZ 2025 power-constrained"), ("LZ_2025_unconstrained_90CL", "gray", "-.", "LZ 2025 unconstrained"), ("LZ_2025_median_expected", "k", "--", "LZ 2025 median expected")):
    pl(a, dc(i), color=c, ls=ls, lw=1.5, label="QUOTED (digitised, vector): " + lab)
a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(8, 1e4); a.set_ylim(5e-49, 1e-44); a.set_xlabel("WIMP mass (GeV)"); a.set_ylabel("sigma_SI (cm^2)"); a.set_title("E. Direct detection (LZ 2025)"); a.legend(fontsize=6)
# F
a = ax[1, 3]; a.axis("off"); o = R("other_quoted.csv"); a.text(0, 1, "F. Quoted numbers that are NOT map curves\n(verification: V checked, S secondary, FM memory)\n\n" + "\n".join("%s: %s [%s]" % (r["item"], r["value"][:58], r["verification"][:2]) for r in o), fontsize=6.3, va="top", family="monospace")
fig.suptitle("HIDDEN-FORCE ATLAS - DRAFT, not posted. Black/blue/green = quoted (verified or digitised from the cited figure, method tagged in the CSV); red/orange = our derivations or forecasts. Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)", fontsize=9)
fig.tight_layout(rect=(0, 0, 1, 0.97)); fig.savefig(os.path.join(HERE, "HIDDEN-FORCE-ATLAS.png"), dpi=120); fig.savefig(os.path.join(HERE, "HIDDEN-FORCE-ATLAS.pdf")); print("figure written")
