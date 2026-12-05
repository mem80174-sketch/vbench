# HIDDEN-FORCE ATLAS (DRAFT - not posted, not uploaded)

One open exclusion map of hidden-force couplings vs range, built from the modules of this project.
Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).

Reproduce: `python build_data.py && python atlas.py` (needs numpy, matplotlib). `build_data.py` reads twin-result files that are not included in this companion (so only `atlas.py`, which reads the included `data/*.csv`, can be re-run here); `atlas.py` reads only `data/*.csv` and writes `HIDDEN-FORCE-ATLAS.png/.pdf`.

## Rules for every row
- **QUOTED** rows are numbers that appear in text of a source we opened. `verification`: **V** checked, **S** secondary summary (verify against the paper), **FM** from memory (UNVERIFIED, drawn grey and hollow).
- **DERIVED** rows (`derived_by_us = yes`) are our own calculations or forecasts: Delta Neff curves, Neff limit conversions, the Cassini conversion to alpha, the cluster sigma/m of an unscreened mirror plasma, the ALPS-I light-shining-through-wall twin, and the LIMB-LOCK forecast. They are never mixed with quoted bounds in a file or in the figure colours.
- **Digitised curves** (`data/digitised_curves.csv`, 1,189 rows) are numbers we read off the published figures; each row carries its `method`, a `calibration_check` against a number stated in the paper's own text, and a `verification` tag. Methods: **VECTOR-EXTRACTION** (exact path vertices from the PDF drawing, axis fits from the vector tick marks, tick-fit residual ~0.005 pt) for Eot-Wash 2020/2007/2004 (Lee 2020 Fig. 5), ALPS I (Ehret 2010 Fig. 5) and LZ 2025 (Fig. 5); **RASTER-COLOUR-EXTRACTION** (colour masks on the embedded bitmap, axis frame from the dark frame lines, ~2.5% stated accuracy) for MICROSCOPE / Eot-Wash EP / LLR / Eot-Wash 1999 as plotted by Berge et al. 2018 (Figs. 1-2, charge q = B and q = B-L) and ALPS II (Fig. 5).
- **Calibration checks (all passed)**: Eot-Wash 2020 crosses alpha = 1 at 38.6 um (text 38.6), the 2007 curve at 55.6 um (text 56); MICROSCOPE plateau 1.06e-11 vs abstract |alpha| < 1e-11 (Fig. 1) and 5.1e-13 vs < 1e-12 (Fig. 2); ALPS II minimum 2.01e-7 vs Table IV 2.0e-7; ALPS I floor 2.911e-7 vs the best Table-1 limit converted, 2.905e-7; LZ minimum 2.18e-48 at 40 GeV vs 2.2e-48 (text).
- **What is secondary (S)**: the identity of the non-MICROSCOPE curves in Berge Figs. 1-2 (from the figure legend; the LLR curve is Williams et al. 2004 / Talmadge 1988 as redrawn), the "previous laboratory" and CAST curves in the ALPS II figure (compiled by the ALPS II authors), and Eot-Wash 1999. The MICROSCOPE curve is the 2018 first-results curve, **not** the 2022 final data.
- **Still missing**: MICROSCOPE 2022 final-data Yukawa curve; a universal-alpha LLR Yukawa curve (only the q = B / B-L curves redrawn by Berge et al. are present); the ALPS II prospects line; MAGIS-100/AION numeric curves; the Eot-Wash numerical supplement and Adelberger 2009 were not used.
- **Our ALPS I twin** (red dashed in panel B): inputs from the ALPS I paper (Table-1 limit, 532 nm, tube lengths 8.4/7.6 m), no fitted parameter; floor ratio 0.998 to the digitised curve and within [0.975, 1.046] of it over 0.105-0.66 meV; above ~0.7 meV the published limit combines several data sets and the twin lies above it. An earlier '~2e-7' reference was unsourced and has been withdrawn.
- **Sources are not redistributed**: `sources/fetch_sources.sh` re-downloads the arXiv PDFs and extracts the embedded figures; `sources/digitize_*.py` regenerate the CSVs in `sources/`, which `build_data.py` merges.

## Files
- `data/yukawa_quoted.csv`, `data/yukawa_derived.csv` (panel A)
- `data/darkphoton_quoted.csv`, `data/darkphoton_twin_curve.csv` (panel B)
- `data/neff_curves.csv`, `data/neff_limits.csv`, `data/neff_xmax.csv` (panel C)
- `data/cluster_derived.csv`, `data/cluster_lz_quoted.csv` (panels D, E)
- `data/digitised_curves.csv` (digitised curves, panels A, A2, A3, B, E; see rules above)
- `sources/` digitiser scripts, digitised CSV/JSON outputs and `fetch_sources.sh`
- `data/other_quoted.csv` (panel F: MICROSCOPE, LLR, Cassini, Broussard, GRACE-FO, LISA, NANOGrav, Planck, MAGIS/AION: not map curves)
- `DRAFT-WRITEUP.md` short write-up (DRAFT)

## Honest status
Not a complete atlas: it now carries digitised Eot-Wash, MICROSCOPE, LLR (q-coupled), ALPS I/II and LZ curves with method tags, but the gaps listed above remain. Verified anchors and our own derived bounds are clearly separated. Nothing here is a discovery or a new limit on physics: the derived rows are consistency calculations and forecasts.
