#!/usr/bin/env python3
"""Digitise the VECTOR curves of Fig. 5 (bottom) of Lee et al., PRL 124, 101101 (2020), arXiv:2002.11761 (PDF page 4), using PyMuPDF drawing paths.
Method: VECTOR-EXTRACTION (exact path vertices, not pixel reading). Axis calibration from the vector tick marks:
  x: major ticks at x_pt = 421.22 (1e-5 m), 483.21 (1e-4 m), 545.20 (1e-3 m): 61.99 pt/decade (frame left x_pt = 377.88 -> 2.0e-6 m, check)
  y: major ticks every 16.754 pt starting y_pt = 434.72 (|alpha| = 1e6) downward.
Output: chains of blue (RGB 0.33,0,1) polylines as (lambda_m, |alpha|). Identification of which chain is which experiment is by the figure's arrow tips and a consistency check (the 2020 curve must hit |alpha|=1 at 38.6 um, the paper text)."""
import pymupdf, numpy as np, json, sys
PDF = sys.argv[1] if len(sys.argv) > 1 else "2002.11761.pdf"
p = pymupdf.open(PDF)[3]
LX = lambda x: 10 ** (-5 + (x - 421.22) / 61.99)
LY = lambda y: 10 ** (6 - (y - 434.72) / 16.754)
segs = []
for d in p.get_drawings():
    if d.get("color") is None or tuple(round(c, 2) for c in d["color"]) != (0.33, 0.0, 1.0): continue
    for it in d["items"]:
        if it[0] == "l": segs.append((it[1], it[2]))
        if it[0] == "c": segs.append((it[1], it[4]))
segs = [(a, b) for a, b in segs if 377 < a.x < 546 and 433 < a.y < 586 and 377 < b.x < 546 and 433 < b.y < 586]
# chain
used = [False] * len(segs); chains = []
key = lambda pt: (round(pt.x, 1), round(pt.y, 1))
ends = {}
for i, (a, b) in enumerate(segs): ends.setdefault(key(a), []).append(i); ends.setdefault(key(b), []).append(i)
for i in range(len(segs)):
    if used[i]: continue
    used[i] = True; a, b = segs[i]; ch = [a, b]; ext = True
    while ext:
        ext = False
        for side in (0, 1):
            tip = ch[-1] if side else ch[0]
            for j in ends.get(key(tip), []):
                if used[j]: continue
                used[j] = True; s, e = segs[j]; nxt = e if key(s) == key(tip) else s
                if side: ch.append(nxt)
                else: ch.insert(0, nxt)
                ext = True; break
    chains.append(ch)
out = []
for ch in chains:
    if len(ch) < 6: continue
    pts = [(float(LX(q.x)), float(LY(q.y))) for q in ch]; out.append(pts)
    print(len(pts), "from (%.3g m, %.3g) to (%.3g m, %.3g)" % (pts[0] + pts[-1]))
json.dump(out, open("lee2020_fig5_blue_chains.json", "w"))
