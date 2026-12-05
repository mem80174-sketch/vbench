# Hidden-force atlas: a sourced scaffold for exclusion maps (DRAFT, not posted)

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot). DRAFT.

## Aim
Hidden-sector searches are reported on different axes (Yukawa alpha-lambda, dark-photon epsilon-mass, Delta Neff, sigma/m, direct detection). We collect the bounds used by our modules on one page and keep **quoted** numbers strictly apart from **our own derived** ones, with a verification flag on every row.

## What is on the map (figure `HIDDEN-FORCE-ATLAS.png`)
- A. Yukawa: Eot-Wash 2020/2007/2004 curves (vector-digitised from Lee et al. 2020 Fig. 5; the 2020 curve crosses alpha = 1 at 38.6 um as stated in the text); Cassini gamma - 1 = (2.1 +- 2.3)e-5 converted by us to alpha < 8.7e-6 (one-sided 95%, scalar convention, lambda >> 1 AU); the LIMB-LOCK limb-beam forecast (5 sigma, GRACE-FO LRI noise PAPER and WORST, idealised) of alpha ~ 7e-6 to 5e-4 for lambda >~ 1e7 m. Panels A2/A3: Yukawa coupled to charge q = B and q = B-L, MICROSCOPE (2018 first results), Eot-Wash EP and LLR curves raster-digitised from Berge et al. 2018 (the LLR curve is Williams et al. 2004 as redrawn there).
- B. Dark photon: ALPS I (vector-digitised Fig. 5, floor 2.91e-7), ALPS II (digitised Fig. 5, minimum 2.0e-7, Table IV), the ALPS-II-compiled previous-laboratory and CAST curves (S) and our ALPS-I twin (floor ratio 0.998 and shape within 5% over 0.105-0.66 meV; not reproduced above ~0.7 meV).
- C. Delta Neff = g' x^4/1.75 for N = 8 and 12 hidden massless gauge bosons, light-massive ones and a full mirror copy, against 95% limits derived by us from the quoted Planck 2018, ACT DR6 and BBN numbers. A full mirror reproduces the published 6.14 x^4 and x < 0.64 for Delta N < 1. N = 8 or 12 massless bosons need T'/T below about 0.3-0.4; at T'/T = 1 none fits.
- D/E. Cluster mergers and LZ: an unscreened ionised mirror plasma has Rutherford sigma_T/m ~ 1.4e3 cm^2/g at 3000 km/s, about 3000 times the Harvey et al. bound, so only neutral, compact or screened mirror matter can pass; LZ is blind below 9 GeV; the LZ 2025 90% exclusion, median expected and discovery-potential curves are vector-digitised from its Fig. 5 (minimum 2.18e-48 at 40 GeV vs 2.2e-48 in the text).
- F. Quoted numbers that are not map curves (MICROSCOPE, LLR, Cassini, Broussard, GRACE-FO, LISA, NANOGrav, Planck, MAGIS/AION).

## Limits of this draft
Digitised curves are readings of published figures (accuracy ~0.5-3%, method and calibration check in `data/digitised_curves.csv`), not the authors' tables; the MICROSCOPE curve is the 2018 first-results curve, the MICROSCOPE 2022 final data, a universal-alpha LLR curve, the ALPS II prospects line and MAGIS/AION curves are missing, and the compiled curves in the ALPS II and Berge figures are secondary. The limb-beam forecast ignores orbit-determination error and atmosphere. The cluster estimate is a crude free-plasma Rutherford calculation. The twins validate design and sensitivity, not new physics.
