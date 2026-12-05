#!/usr/bin/env python3
"""Extract the LZ 2025 limit curves from Fig. 5 of LZ Collaboration, 'Dark Matter Search Results from 4.2 Tonne-Years of Exposure of the LZ Experiment', PRL 135, 011802 (2025), arXiv:2410.17036 (PDF page 8).
Method: VECTOR-EXTRACTION (exact polyline vertices of the plotted curves; no pixel reading). Calibration from the vector tick marks:
  x: 1e1 GeV at x_pt = 355.34, 1e2 at 421.40, 1e3 at 487.47, 1e4 at 553.53 (66.065 pt/decade);  y: 1e-44 cm^2 at y_pt = 58.94, 1e-45 at 89.67, ... 1e-48 at 181.88 (30.735 pt/decade).
Checks: the minimum of the power-constrained curve must be 2.2e-48 cm^2 at 40 GeV and the median expected 5.1e-48 at 40 GeV (both stated in the paper)."""
import pymupdf, csv, numpy as np
p = pymupdf.open("2410.17036.pdf")[7]
X = lambda x: 10 ** (1 + (x - 355.34) / 66.065); Y = lambda y: 10 ** (-44 - (y - 58.94) / 30.735)
want = {"LZ_2025_power_constrained_90CL": (0.0, 0.92, ()), "LZ_2025_unconstrained_90CL": (0.50, 0.92, "dashdot"), "LZ_2025_median_expected": (0.0, 0.46, "dash"), "LZ_2025_median_3sigma_discovery": (0.0, 0.92, "dot")}
rows = []
for d in p.get_drawings():
    if d["type"] != "s" or len(d["items"]) < 20 or not (352 < d["rect"].x0 < 353): continue
    col = d["color"][0]; w = d["width"]; dash = d.get("dashes", "")
    if abs(col) < 0.01 and abs(w - 0.92) < 0.02 and dash.strip() in ("[] 0", "[ ] 0"): name = "LZ_2025_power_constrained_90CL"
    elif abs(col - 0.5) < 0.02: name = "LZ_2025_unconstrained_90CL"
    elif abs(col) < 0.01 and abs(w - 0.46) < 0.02: name = "LZ_2025_median_expected"
    elif abs(col) < 0.01 and abs(w - 0.92) < 0.02: name = "LZ_2025_median_3sigma_discovery"
    else: continue
    pts = []
    for it in d["items"]:
        if it[0] == "l": pts += [it[1], it[2]]
        elif it[0] == "c": pts += [it[1], it[4]]
    seen = []
    for q in pts:
        t = (round(q.x, 2), round(q.y, 2))
        if t not in seen: seen.append(t)
    for x, y in seen: rows.append([name, float(X(x)), float(Y(y)), "VECTOR-EXTRACTION"])
with open("lz2025_fig5_digitised.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["curve", "mass_GeV", "sigma_SI_cm2", "method"]); w.writerows(rows)
for n in sorted(set(r[0] for r in rows)):
    v = [r for r in rows if r[0] == n]; s, m = min((r[2], r[1]) for r in v); print(n, len(v), "min sigma %.3g cm2 at %.3g GeV; first mass %.3g" % (s, m, v[0][1]))
