#!/usr/bin/env python3
"""ALPS I (Ehret et al. 2010, arXiv:1004.1313) Fig. 5 hidden-photon exclusion, VECTOR-EXTRACTION.
Axis calibration from the vector minor ticks of the chi axis (9e-7..2e-7 ticks, log fit).  x axis: m_gamma' log, ticks 1e-4/1e-3 from decade tick fit.
Region = salmon-coloured fills (ALPS curve). Output: lower boundary (max-y vertex per x bin) -> chi(m)."""
import pymupdf, numpy as np, csv, sys, os
pdf = sys.argv[1] if len(sys.argv) > 1 else "1004.1313.pdf"
p = pymupdf.open(pdf)[6]
# y calibration: left-axis minor ticks at chi = 9,8,...,2 e-7 (y pt below)
ty = np.array([161.83,165.78,170.26,175.43,181.54,189.03,198.67,212.27]); tc = np.array([9,8,7,6,5,4,3,2])*1e-7
A = np.polyfit(np.log10(tc), ty, 1)             # y = A0*log10(chi) + A1
resid = ty - np.polyval(A, np.log10(tc))
chi_of_y = lambda y: 10 ** ((y - A[1]) / A[0])
# x calibration: bottom-axis minor ticks (x pt) 9e-5..? are not individually labelled; use decade labels from tick pattern
# bottom ticks x (pt): see pattern 88.95,95.59,101.44 ... ; decade major marks identified from spacing pattern -> fit below
# x calibration: minor ticks at 2..9 x1e-4 eV (x pt) and 2,3 x1e-3 eV: fit x = B0*log10(m) + B1 (m in eV)
xt = np.array([141.11,161.25,175.54,186.63,195.69,203.35,209.98,215.83,255.5,275.64]); xm = np.array([2,3,4,5,6,7,8,9,20,30])*1e-4
B = np.polyfit(np.log10(xm), xt, 1); print("x-fit residual (pt) max", abs(xt-np.polyval(B, np.log10(xm))).max(), "decade pt", B[0])
m_of_x = lambda x: 10 ** ((x - B[1]) / B[0])
sal = (0.92, 0.49, 0.43)
pts = []
for d in p.get_drawings():
    f = d.get('fill')
    if f and tuple(round(c, 2) for c in f) == sal and d['rect'].y0 > 90 and d['rect'].y1 < 210:
        for it in d['items']:
            for q in it[1:]:
                if hasattr(q, 'x'): pts.append((q.x, q.y))
pts = np.array(pts)
print("salmon vertices", len(pts), "x range", pts[:,0].min(), pts[:,0].max(), "max y (lowest chi)", pts[:,1].max())
ymax = pts[:,1].max()
print("y-fit residual (pt) max", abs(resid).max(), " decade length pt", -A[0])
print("ALPS I Fig.5 lowest chi of salmon region = %.3e (y=%.2f pt)" % (chi_of_y(ymax), ymax))
bins = np.linspace(pts[:,0].min(), pts[:,0].max(), 80)
rows = []
for a, b in zip(bins[:-1], bins[1:]):
    s = pts[(pts[:,0] >= a) & (pts[:,0] < b)]
    if len(s): rows.append(((a+b)/2, s[:,1].max()))
with open("alps1_fig5_digitised.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["mass_eV","chi_lower_boundary"])
    for x, y in rows: w.writerow(["%.4e" % m_of_x(x), "%.4e" % chi_of_y(y)])
