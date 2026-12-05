#!/usr/bin/env python3
"""Digitise Fig. 5 (hidden photons) of ALPS Collaboration, 'Any Light Particle Searches with ALPS II: first science results', arXiv:2512.14110 (the embedded 3600x2700 raster, page 7).
Method: RASTER-COLOUR-EXTRACTION. Frame: x 450..3240 px = 1e-5..1e-2 eV (log), y 324..2403 px = 1e-6 (top)..1e-9 (bottom) (log); tick labels read from the figure.
For each excluded-region colour (green = ALPS II this work, grey = previous laboratory, light blue = CAST) the LOWER EDGE of the region in each pixel column is the limit curve (excluded above).
Region must touch the top frame; contiguous run with 160 px gap tolerance. Check: the minimum of the green edge must equal the paper's Table IV |eps| < 2.0e-7 (95% CL). Uncertainty ~ +-4 px of 2079 px for 3 decades = +-0.6% in eps, +-0.4% in mass.
The purple 'ALPS II prospects' line is the authors' forecast and is not digitised."""
import numpy as np, csv
from PIL import Image
a = np.array(Image.open("alps2-004.png").convert("RGB")).astype(int)
x0, x1, y0, y1 = 450, 3240, 324, 2403
mass = lambda x: 10 ** (-5 + 3 * (x - x0) / (x1 - x0)); eps = lambda y: 10 ** (-6 - 3 * (y - y0) / (y1 - y0))
cols = {"ALPS_II_this_work": (34, 136, 51), "previous_laboratory": (187, 187, 187), "CAST": (102, 204, 238)}
rows = []
for name, c in cols.items():
    m = (np.abs(a - np.array(c)).sum(-1) < 25); m[:, :x0 + 4] = False; m[:, x1 - 4:] = False; m[:y0 + 4] = False; m[y1 - 4:] = False
    m[1850:2300, 450:1520] = False   # legend box
    for x in range(x0 + 4, x1 - 4, 6):
        ys = np.where(m[:, x])[0]
        if not len(ys) or ys.min() > y0 + 30: continue          # region must touch the top of the plot (excluded above the curve)
        edge = ys[0]
        for yy in ys[1:]:
            if yy - edge > 160: break                              # contiguous run (gap tolerance 160 px bridges the 'ALPS II preliminary' text only)
            edge = yy
        rows.append([name, float(mass(x)), float(eps(edge + 1)), "RASTER-COLOUR-EXTRACTION (lower edge of the run touching the top of the plot)"])
with open("alps2_fig5_digitised.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["curve", "mass_eV", "epsilon_95", "method"]); w.writerows(rows)
for n in cols:
    v = [r for r in rows if r[0] == n]; e, mm = min((r[2], r[1]) for r in v); print(n, len(v), "min eps %.3g at m=%.3g eV" % (e, mm))
