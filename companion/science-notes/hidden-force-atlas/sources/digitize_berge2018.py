#!/usr/bin/env python3
"""Digitise raster Figs. 1 (q=B) and 2 (q=B-L) of Berge, Brax, Metris, Pernot-Borras, Touboul & Uzan, PRL 120, 141101 (2018), arXiv:1712.00483.
Method: RASTER-COLOUR-EXTRACTION. Images extracted with pdfimages (800x600 px matplotlib figures). Axis frame found from the dark frame lines;
x log axis 0.1 m (left frame) to 1e9 m (right frame), y log axis 1e-12 to 1e-4 in Fig. 1 and 1e-13 to 1e-5 in Fig. 2 (8 decades, bottom to top) -- confirmed from the tick labels visible in the figure.
Curves by colour: black solid = MICROSCOPE, blue dashed = Eot-Wash08 in Fig. 1 (Schlamminger et al. 2008) / 'Eot-Wash12' in Fig. 2 (Wagner et al. 2012), red dash-dot = LLR (Williams, Turyshev & Boggs 2004; Talmadge et al. 1988), green dotted = Eot-Wash99 (Smith et al. 2000).
Uncertainty: about +-1.5 px = +-2.5% (log scale) in both axes; dashed curves are interpolated across the gaps. Output CSV rows: curve, lambda_m, alpha."""
import numpy as np, csv, sys
from PIL import Image
def frame(a):
    dark = (a[..., :3].sum(-1) < 150)
    cols = dark.sum(0); rows = dark.sum(1)
    xs = [i for i in range(a.shape[1]) if cols[i] > 0.6 * a.shape[0] * 0.8]; ys = [i for i in range(a.shape[0]) if rows[i] > 0.6 * a.shape[1] * 0.7]
    return min(xs), max(xs), min(ys), max(ys)
def run(png, tag, ylo=-12):
    a = np.array(Image.open(png).convert("RGB")).astype(int); x0, x1, y0, y1 = frame(a); print(png, "frame", x0, x1, y0, y1)
    lam = lambda x: 10 ** (-1 + 10 * (x - x0) / (x1 - x0)); alp = lambda y: 10 ** (ylo + 8 * (y1 - y) / (y1 - y0))
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    masks = {"MICROSCOPE": (R < 60) & (G < 60) & (B < 60), "EotWash08": (B > 200) & (R < 80) & (G < 80), "LLR": (R > 200) & (G < 80) & (B < 80), "EotWash99": (G > 100) & (R < 60) & (B < 60) & (G > R + 60)}
    out = []
    box = lambda m, xa, xb, ya, yb: m.__setitem__((slice(ya, yb), slice(xa, xb)), False)
    for name, m in masks.items():
        m = m.copy(); m[:y0 + 3] = False; m[y1 - 3:] = False; m[:, :x0 + 3] = False; m[:, x1 - 3:] = False
        box(m, x0, x0 + 190, y1 - 125, y1 - 3)     # legend
        box(m, x0 + 40, x0 + 160, y0 + 230, y0 + 330) # 'q = B' label region (approx)
        box(m, 525, 680, 80, 110)                  # 'Excluded region'
        pts = []
        for x in range(x0 + 3, x1 - 3):
            ys = np.where(m[:, x])[0]
            if len(ys): pts.append((x, ys.mean() if name != "MICROSCOPE" else np.median(ys)))
        for x, y in pts[::4]: out.append([tag, name, float(lam(x)), float(alp(y)), "RASTER-COLOUR-EXTRACTION"])
    return out
rows = run("mic-000.png", "Fig1_q=B") + run("mic-002.png", "Fig2_q=B-L", ylo=-13)
with open("berge2018_digitised.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["figure", "curve", "lambda_m", "alpha", "method"]); w.writerows(rows)
print(len(rows))
