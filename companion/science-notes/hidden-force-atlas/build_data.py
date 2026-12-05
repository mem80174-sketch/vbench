#!/usr/bin/env python3
"""HIDDEN-FORCE ATLAS (DRAFT, not posted): build the CSV tables.
QUOTED rows hold numbers copied from a source we opened (verification column: V = checked against the abstract/paper text this run; S = secondary summary, verify against the paper; FM = from memory, UNVERIFIED and drawn hollow/grey).
DERIVED rows are our own calculations/forecasts, produced from the module JSONs in ../digital-twins/twin-results and tagged derived_by_us = yes. Curves digitised from published figures are read from sources/*.csv (produced by the sources/digitize_*.py scripts) and tagged with the digitisation METHOD and a calibration check against numbers quoted in each paper's text.
Usage: python build_data.py   (needs numpy; reads ../digital-twins/twin-results/*.json)"""
import csv, json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data"); TR = os.path.abspath(os.path.join(HERE, "../digital-twins/twin-results"))
J = lambda f: json.load(open(os.path.join(TR, f)))
def w(name, header, rows):
    with open(os.path.join(D, name), "w", newline="") as f: c = csv.writer(f); c.writerow(header); c.writerows(rows)
H = ["id", "panel", "kind", "x", "y", "x_unit", "y_unit", "CL", "label", "source", "identifier", "verification", "derived_by_us", "note"]
q = lambda *a: list(a)
# ---- panel A: Yukawa alpha-lambda (QUOTED)
yq = [
 q("EW2020-alpha1", "A", "point", 38.6e-6, 1.0, "m", "|alpha|", "95%", "Eot-Wash 2020: gravitational-strength Yukawa excluded for lambda > 38.6 um (paper abstract/text)", "Lee, Adelberger, Cook, Fleischer & Heckel, PRL 124, 101101 (2020), doi:10.1103/PhysRevLett.124.101101", "arXiv:2002.11761 (verified, arXiv API + Crossref)", "V", "no", "text value; the full curve is digitised in digitised_curves.csv (VECTOR-EXTRACTION) and reproduces this value"),
 q("EW2007-alpha1", "A", "point", 56e-6, 1.0, "m", "|alpha|", "95%", "Eot-Wash 2007: |alpha| <= 1 down to lambda = 56 um (paper abstract)", "Kapner, Cook, Adelberger, Gundlach, Heckel, Hoyle & Swanson, PRL 98, 021101 (2007), doi:10.1103/PhysRevLett.98.021101", "arXiv:hep-ph/0611184 (text read from the arXiv PDF)", "V", "no", "text value; digitised curve reproduces it (55.6 um)")]
# ---- panel A: derived (Cassini conversion, LIMB-LOCK forecast)
g1, s1 = 2.1e-5, 2.3e-5           # Cassini gamma-1 central and sigma (V: Bertotti, Iess & Tortora 2003)
a_c = -(g1) / 2; a_s = s1 / 2; a95 = a_c + 1.645 * a_s    # gamma-1 = -2 alpha/(1+alpha) ~ -2 alpha ; one-sided 95% upper on alpha >= 0
ll = J("limb_lock.json"); m5 = ll["twin"]["MDC5_fraction"]; rorb = 6.9e6
g = lambda lam: np.exp(-rorb / lam) * (1 + rorb / lam)
yd = [q("CASSINI-alpha", "A", "line", 1.5e12, max(a95, 0.0), "m (lambda >> 1 AU)", "|alpha|", "95% one-sided", "Cassini gamma-1 = (2.1 +- 2.3)e-5 converted with gamma-1 = -2 alpha/(1+alpha) (universal scalar, long range)", "Bertotti, Iess & Tortora, Nature 425, 374 (2003); conversion by us", "none (conversion)", "V (input) / our conversion", "yes", "alpha_95 = %.2e; the conversion is a scalar-tensor convention (Damour & Esposito-Farese; FM), applies only for lambda >> solar-system scale" % a95)]
for lam in np.logspace(6, 10, 9):
    yd.append(q("LIMBLOCK-PAPER", "A", "forecast", lam, m5["PAPER"] / g(lam), "m", "|alpha|", "5 sigma (idealised)", "LIMB-LOCK twin, GRACE-FO LRI PAPER noise (1 nm/rtHz)", "this repo: limb_lock.py", "Abich et al. 2019 PRL 123 031101 (noise)", "V (noise) / our forecast", "yes", "idealised: no orbit-determination error, no atmosphere; convention alpha = fractional change of deflection per exp(-r/lambda)(1+r/lambda)"))
    yd.append(q("LIMBLOCK-WORST", "A", "forecast", lam, m5["WORST"] / g(lam), "m", "|alpha|", "5 sigma (idealised)", "LIMB-LOCK twin, LRI requirement noise (80 nm/rtHz)", "this repo: limb_lock.py", "Abich et al. 2019 PRL 123 031101 (requirement)", "V (noise) / our forecast", "yes", "as above"))
w("yukawa_quoted.csv", H, yq); w("yukawa_derived.csv", H, yd)
# ---- panel B: dark photon eps-m
ml = J("mirror_light.json"); cv = ml["lsw_twin"]["curve"]
bq = [q("ALPS1-eps", "B", "line", 1e-3, 2.911e-7, "eV (meV masses; mass range not recorded)", "epsilon", "95%", "ALPS I hidden-photon kinetic-mixing floor 2.91e-7 (vector-digitised from Fig. 5; NOT quoted in text; earlier ~2e-7 withdrawn), pocket at 0.18 meV chi~1.4e-6 (text)", "Ehret et al., Phys. Lett. B 689, 149 (2010)", "arXiv:1004.1313 (verified via arXiv API; doi:10.1016/j.physletb.2010.04.066 verified via Crossref)", "V (floor: vector-digitised Fig. 5, tick-fit residual 0.005 pt; pocket: paper text)", "yes (floor read from the figure; the paper text gives only P limits 1.14-10.8e-25)", "floor and boundary derived by us from the published figure"),
      q("ALPS2-eps", "B", "line", 1e-3, 2.0e-7, "eV (mass range not recorded)", "epsilon", "95%", "ALPS II first science run: |eps| < 2.0e-7 (also g < 1.5e-9 /GeV)", "ALPS Collaboration (Brotherton et al.), first science campaign (Feb-May 2024), arXiv:2512.14110 Table IV", "arXiv:2512.14110 (verified, arXiv API; journal reference not yet in the API response)", "V (Table IV read from the PDF; the curve is digitised)", "no", "peak (best-mass) limit; see digitised_curves.csv for the mass dependence")]
w("darkphoton_quoted.csv", H, bq)
w("darkphoton_twin_curve.csv", ["m_eV", "eps_95_twin_PAPER", "note"], [[m, c, "OUR TWIN of ALPS I (P < 1.14e-25 Table-1 best row, vacuum, P = 16 chi^4 sin^2(q L1/2) sin^2(q L2/2), L1=8.4 m, L2=7.6 m); calibration: twin floor %.3e vs digitised Fig. 5 floor 2.911e-7 (ratio %.3f); shape within 0.975-1.046 of digitised curve for 0.105-0.66 meV" % (ml["lsw_twin"]["calibration"]["twin_chi_at_optimal_mass"], ml["lsw_twin"]["calibration"]["ratio_twin_over_published"])] for m, c in zip(cv["m_eV"], cv["chi95_paper"])])
# ---- panel C: Neff
hs = J("hidden_suite.json")
rows = []
xs = np.logspace(-1.5, 0, 40)
for lab, gp in (("N=8 massless (g'=16)", 16), ("N=12 massless (g'=24)", 24), ("N=12 light-massive (g'=36)", 36), ("SM-like mirror (g'=10.75)", 10.75)):
    for x in xs: rows.append([lab, x, gp / 1.75 * x**4, "OUR CALCULATION: Delta Neff = g' x^4 / 1.75 (Berezhiani, Comelli & Villante 2001 PLB 503, 362: 6.14 x^4 for the full mirror; reproduced)"])
w("neff_curves.csv", ["content", "T_prime_over_T", "delta_Neff", "note"], rows)
lim = [[d["name"], d["mean"], d["sd"], hs["dN95_untruncated"][d["name"]], d["dN95"], "V", "Planck 2018 A&A 641 A6; ACT DR6 (Calabrese et al. 2025 JCAP); PDG 2025 BBN review; values as listed in the PDG tables/papers; SM Neff = 3.044"] for d in hs["neff_data"] if "mean" in d]
w("neff_limits.csv", ["dataset", "Neff_mean", "Neff_sd", "dN95_untruncated_one_sided_(ours)", "dN95_truncated_dN>=0_(ours)", "verification", "source"], lim)
xr = [[c, v] for c, v in hs["x_max"].items()]
w("neff_xmax.csv", ["content", "x_max_by_dataset_dict (truncated, 95%) [OUR DERIVATION]"], [[c, json.dumps({k: round(x, 4) for k, x in v.items()})] for c, v in xr])
# ---- panel D/E: SIDM, LZ
gp = hs["ghost_pass"]
w("cluster_derived.csv", ["v_km_s", "sigmaT_over_m_cm2_g", "note"], [[v, s, "OUR ESTIMATE: Rutherford, identical singly-charged ions (H' plasma), lnLambda = 20 CHOSEN; unscreened free plasma"] for v, s in gp["rutherford_sigmaT_over_m_cm2_per_g"].items()])
w("cluster_lz_quoted.csv", H, [
 q("RANDALL2008-drag", "D", "line", 3000, 1.25, "km/s (typical merger velocity, FM)", "sigma/m cm^2/g", "68%", "Bullet Cluster momentum-transfer bound", "Randall, Markevitch, Clowe, Gonzalez & Bradac, ApJ 679, 1173 (2008)", "arXiv:0704.0261; doi:10.1086/587859 (both verified)", "V (value read from the arXiv abstract this run)", "no", "mass-loss bound 0.7"),
 q("HARVEY2015", "D", "line", 3000, 0.47, "km/s (typical)", "sigma/m cm^2/g", "95%", "72 cluster mergers", "Harvey, Massey, Kitching, Taylor & Tittley, Science 347, 1462 (2015)", "arXiv:1503.07675; doi:10.1126/science.1261381 (both verified)", "V (value read from the arXiv abstract this run)", "no", ""),
 q("LZ2025", "E", "point", 40.0, 2.2e-48, "GeV", "cm^2 (SI)", "90%", "LZ spin-independent limit; masses >= 9 GeV only", "LZ Collaboration, PRL 135, 011802 (2025) (journal-ref from the arXiv API; no Crossref DOI found)", "arXiv:2410.17036 (verified)", "V (abstract + text: 2.2e-48 cm^2 at 40 GeV; curve digitised and reproduces it)", "no", "full curve in digitised_curves.csv (VECTOR-EXTRACTION)")])
# ---- other quoted numbers (not drawn as map curves)
oq = [
 ["MICROSCOPE eta(Ti,Pt) final", "-1.5 +- 2.3 (stat) +- 1.5 (syst) e-15", "Touboul et al., PRL 129, 121102 (2022), doi:10.1103/PhysRevLett.129.121102", "arXiv:2209.15487 (verified)", "V (abstract)", "composition-dependent: not a universal-Yukawa curve; mapping to alpha(lambda) needs material charge differences (PENDING)"],
 ["LLR Delta(mg/mi)_EM", "(-3 +- 5)e-14 [2018]; (-2.1 +- 2.4)e-14 [2021]", "Hofmann & Muller, CQG 35, 035015 (2018), doi:10.1088/1361-6382/aa8f7a; Biskupek, Muller & Hofmann, Universe 7, 34 (2021), doi:10.3390/universe7020034 (CORRECTED attribution: arXiv:2012.12032 is the Biskupek et al. paper, not a Hofmann & Muller update)", "arXiv:2012.12032 (verified)", "V (both abstracts read)", "EP, composition-weighted; context for BOUNCE-BACK-GRAVITY"],
 ["LLR Gdot/G", "(7.1 +- 7.6)e-14 /yr [2018]; (-5.0 +- 9.6)e-15 /yr [2021]", "same two papers", "same", "V", ""],
 ["LLR gamma-1", "(-1.2 +- 1.2)e-4 [2018]; (1.7 +- 1.6)e-4 [2021]", "Hofmann & Muller (2018); Biskupek, Muller & Hofmann (2021)", "-", "V", ""],
 ["Cassini gamma-1", "(2.1 +- 2.3)e-5", "Bertotti, Iess & Tortora, Nature 425, 374 (2003), doi:10.1038/nature01997", "doi verified (Crossref)", "V", ""],
 ["LLR galactic-DM acceleration", "delta a = (2.3 +- 4.1)e-17 m/s^2", "Zhang, Muller, Biskupek & Singh, A&A 659, A148 (2022), doi:10.1051/0004-6361/202142841 (paper verified to exist; the number is read from an EGU22 slide table, NOT from the paper; earlier attribution to a 2020 paper dropped)", "-", "S (conference slide; check the paper before use)", "real-LLR column of the slide"],
 ["n -> n' (mirror neutron)", "apparent transmission (0.4 +- 1.2)e-8; Feldman-Cousins 95%: p < 2.5e-8", "Broussard et al., PRL 128, 212503 (2022), doi:10.1103/PhysRevLett.128.212503 (verified)", "arXiv:2111.05543 (verified; numbers read from the paper text)", "V", ""],
 ["GRACE-FO LRI noise", "1 nm/rtHz above 100 mHz; 80 nm/rtHz requirement (2-100 mHz); 10 nm/rtHz at 40 mHz; 0.3 nm/rtHz at 1 Hz", "Abich et al., PRL 123, 031101 (2019), doi:10.1103/PhysRevLett.123.031101", "arXiv:1907.00104 (verified)", "V", "instrument noise, not a coupling bound"],
 ["LISA displacement requirement", "15 pm/rtHz", "LISA Definition Study Report (Colpi et al. 2024)", "arXiv:2402.07571 (verified to exist)", "V (15 pm/rtHz read in the report text, arXiv:2402.07571; it is a precision/requirement figure)", "forecast only"],
 ["NANOGrav 15-yr GWB (PTA)", "A = 6.4 +4.2/-2.7 e-15 at gamma = 3.2 +- 0.6 (90%)", "Agazie et al., ApJL 951, L8 (2023), doi:10.3847/2041-8213/acdac6 (verified)", "arXiv:2306.16213 (verified)", "V (numbers: see check below)", "background amplitude, not a hidden-force coupling; relevant only via spectral-shape models (PUMP-ECHO)"],
 ["Planck 2018 Neff", "2.92 +- 0.18 (TT,TE,EE+lowE)", "Planck 2018 results VI, A&A 641, A6 (2020), doi:10.1051/0004-6361/201833910; PDG 2025", "arXiv:1807.06209 (verified)", "V", "see neff_limits.csv"],
 ["MAGIS-100 / AION", "projections for linear d_e coupling to ~1e-15 eV masses", "Abe et al., Quantum Sci. Technol. 6, 044003 (2021), doi:10.1088/2058-9565/abf719 (verified); the projection number is S", "arXiv:2104.02835 (verified)", "S", "numeric curve NOT reproduced (PENDING)"]]
w("other_quoted.csv", ["item", "value", "source", "identifier", "verification", "note"], oq)

# ---- digitised curves from published figures (see sources/digitize_*.py; method and calibration check recorded per curve)
import json as _json
SRC = os.path.join(HERE, "sources")
HD = ["id", "panel", "x", "y", "x_unit", "y_unit", "CL", "label", "source", "identifier", "method", "calibration_check", "verification", "derived_by_us"]
dig = []
lee = _json.load(open(os.path.join(SRC, "lee2020_fig5_blue_chains.json")))
for ch, nm, lab, chk in ((2, "EotWash2020", "Eot-Wash 2020 (this paper's curve)", "alpha=1 crossing at 38.6 um = value in the paper text (digitised: see check)"), (1, "EotWash2007", "Eot-Wash 2007", "alpha=1 crossing at 56 um = Kapner 2007 text (digitised 55.6 um)"), (0, "EotWash2004", "Eot-Wash 2004 (Hoyle et al.)", "none (crossing 196 um not checked against the text)")):
    for (lam, a) in lee[ch][::2]: dig.append([nm, "A", lam, a, "m", "|alpha| (universal Yukawa)", "95%", lab + ", as plotted in Lee 2020 Fig. 5 (bottom)", "Lee et al., PRL 124, 101101 (2020)", "arXiv:2002.11761; doi:10.1103/PhysRevLett.124.101101", "VECTOR-EXTRACTION from the PDF drawing paths; axis calibration from vector tick marks", chk, "V (curve identity by crossing check)", "no"])
for r in csv.DictReader(open(os.path.join(SRC, "berge2018_digitised.csv"))):
    fig = r["figure"]; panel = "A2" if fig.startswith("Fig1") else "A3"; ch = "B" if fig.startswith("Fig1") else "B-L"
    nm = {"MICROSCOPE": "MICROSCOPE-first-results", "EotWash08": "EotWash-2008/2012-EP", "EotWash99": "EotWash-1999", "LLR": "LLR-Yukawa"}[r["curve"]]
    src = {"MICROSCOPE": "Berge et al., PRL 120, 141101 (2018): MICROSCOPE first-results Yukawa constraint (NOT the 2022 final data)", "EotWash08": "Schlamminger et al. 2008 (Fig.1) / Wagner et al. 2012 (Fig.2), as plotted by Berge et al. 2018", "EotWash99": "Smith et al. 2000, as plotted by Berge et al. 2018", "LLR": "Williams, Turyshev & Boggs 2004 (and Talmadge et al. 1988), as plotted by Berge et al. 2018"}[r["curve"]]
    chk = "plateau 1.06e-11 digitised vs abstract |alpha|<1e-11 (q=B)" if (r["curve"] == "MICROSCOPE" and ch == "B") else ("plateau 5.1e-13 digitised vs abstract |alpha|<1e-12 (q=B-L)" if r["curve"] == "MICROSCOPE" else "none")
    dig.append([nm + "-q=" + ch, panel, float(r["lambda_m"]), float(r["alpha"]), "m", "|alpha| (Yukawa coupled to q=%s)" % ch, "see source", "q=%s Yukawa, %s" % (ch, src), src, "arXiv:1712.00483; doi:10.1103/PhysRevLett.120.141101 (verified)", "RASTER-COLOUR-EXTRACTION (~2.5%% accuracy)", chk, "V (curve) / S (identity of non-MICROSCOPE curves from the figure legend)", "no"])
for r in csv.DictReader(open(os.path.join(SRC, "alps2_fig5_digitised.csv"))):
    dig.append(["ALPS2fig5-" + r["curve"], "B", float(r["mass_eV"]), float(r["epsilon_95"]), "eV", "kinetic mixing epsilon", "95%", {"ALPS_II_this_work": "ALPS II first science run (hidden photon)", "previous_laboratory": "previous laboratory limits (compiled by ALPS II: CROWS, ALPS I)", "CAST": "CAST (as compiled by ALPS II)"}[r["curve"]], "ALPS Collaboration, arXiv:2512.14110 Fig. 5", "arXiv:2512.14110 (verified)", "RASTER-COLOUR-EXTRACTION (~0.6%)", "ALPS II minimum 2.01e-7 vs Table IV |eps|<2.0e-7" if r["curve"] == "ALPS_II_this_work" else "none (compilation by the ALPS II authors; underlying papers not re-checked)", "V (ALPS II curve) / S (compiled curves)", "no"])
for r in csv.DictReader(open(os.path.join(SRC, "lz2025_fig5_digitised.csv"))):
    dig.append([r["curve"], "E", float(r["mass_GeV"]), float(r["sigma_SI_cm2"]), "GeV", "sigma_SI cm^2", "90%", r["curve"].replace("_", " "), "LZ Collaboration, PRL 135, 011802 (2025), Fig. 5", "arXiv:2410.17036 (verified)", "VECTOR-EXTRACTION (exact polyline vertices)", "minimum 2.18e-48 at 40 GeV vs 2.2e-48 (text); median expected 5.06e-48 vs 5.1e-48 (text)", "V", "no"])
for r in csv.DictReader(open(os.path.join(SRC, "alps1_fig5_digitised.csv"))):
    dig.append(["ALPS1fig5-lower_boundary", "B", float(r["mass_eV"]), float(r["chi_lower_boundary"]), "eV", "kinetic mixing chi", "95%", "ALPS I hidden-photon exclusion (lower boundary of the ALPS region)", "Ehret et al., PLB 689, 149 (2010), Fig. 5", "arXiv:1004.1313 (verified)", "VECTOR-EXTRACTION (max-y polygon vertex per x bin; axis fits from vector minor ticks, residual 0.005 pt)", "minimum 2.911e-7 vs twin floor from Table 1 best row 2.905e-7", "V (curve read from the published figure)", "yes (digitised)"])
w("digitised_curves.csv", HD, dig)
print("data written:", sorted(os.listdir(D)))
