# vbench — calibrate-first digital twins with four-number scoring

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24885597.svg)](https://doi.org/10.5281/zenodo.24885597)

**Status: Released 2026-12-05, version 0.1.0.**

**Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).** Joseph A. Guidetti is the sole author; the AI assistant is credited (README, `CITATION.cff`, paper acknowledgements) but not listed as an author, following journal/COPE policy.

`vbench` is a small, dependency-light (NumPy, SciPy) Python package for digital twins of instruments and data pipelines. It enforces three habits:

1. **Calibrate first.** A twin may produce forecasts only after it reproduces a published real result in its class. Otherwise its output is tagged `UNCALIBRATED`.
2. **Four-number scoring.** Sensitivity is reported as `PAPER / WORST / NORMAL / BEST`. Only instrument and engineering parameters (noise, sensor spec, isolation, temperature, duty cycle) may differ between cases — never physical constants or hypothesis couplings. A case with no sourced specification is reported as `None` (NOT SCORED).
3. **Global significance.** `vbench.analysis` converts a trial count (look-elsewhere) into the local threshold for a 5σ *global* detection and the minimum detectable coupling (MDC).

**The twins validate design and sensitivity. They do not test or support new physics.**

## Calibrated twins included (and what "calibrated" means here)

| Twin | Module | Published target | Status |
|---|---|---|---|
| Light-shining-through-wall, hidden photon | `vbench.lsw` | ALPS I, Ehret et al. 2010: P < 1.14–10.8e-25 (Table 1, six rows); χ floor 2.91e-7 vector-digitised from the paper's Fig. 5 | CALIBRATED (floor + smooth-region shape): twin floor 2.905e-7, ratio 0.998; over 0.105–0.66 meV the unfitted twin curve is within [0.975, 1.046] of the digitised Fig. 5 curve; above ~0.7 meV the published limit combines several data sets and the twin lies above it; wavelength and tube lengths (8.4/7.6 m) are from the paper |
| NANOGrav 15-yr spectral pipeline | `vbench.ng15` | Agazie et al. 2023: A = 6.4 (+4.2/−2.7)e-15, γ = 3.2 ± 0.6; A(γ=13/3) = 2.4 (+0.7/−0.6)e-15 | CALIBRATED: max-likelihood fit A = 7.1e-15, γ = 3.12, A(13/3) = 2.7e-15, all inside the published 90% intervals (agreement test, not an independent re-derivation) |
| Expanding ring BEC (analog) | `vbench.ringbec` | Eckel et al. 2018: R 11.3→46.4 µm in 23.1 ms, rim speed ≈ 1.3 c, ω_i/ω_f ∝ a^(9/7) | CALIBRATED-SCALING: the exponent is *set* from the published expectation and c0 is derived from the 1.3 c figure, so the tests are consistency checks, not independent validation. Amplitude and Hubble friction are not calibrated |

Companion material (music and hypothesis notes) is in companion/; it is not part of the package.

## Install and test

From the repository root:

```bash
pip install ".[test]"
pytest
```

Expected: 13 tests pass (checked from a clean virtual environment).

## Quick use

```python
from vbench import lsw, ng15, ringbec, analysis
lsw.calibration()                 # twin chi floor vs ALPS I, four-number dict (BEST = None)
ng15.calibration()                # fitted amplitude/slope and whether they lie in the published 90% intervals
analysis.z_local_for_global5(15000)   # local z needed for a 5-sigma global detection at 15,000 trials
```

## Data and licence notes

* Code: MIT (see `LICENSE`).
* Companion audio, figures and notes (`companion/`): CC BY 4.0 (see `LICENSE-MEDIA.md`).
* `src/vbench/data/ng15_hd_ceffyl/` holds four `.npy` arrays (HD free-spectrum KDE of the NANOGrav 15-yr data set; the density array is about 2.3 MiB), copied unchanged from Zenodo record 10.5281/zenodo.8060824 v1.0.0 (file checksum matched the record). **That record is licensed CC-BY 4.0** (checked on the Zenodo API, 2026-12-05), which allows redistribution with attribution: see `src/vbench/data/NOTICE.md`. The MIT licence covers the code only.
* No private data, keys or credentials are in this package.

## Known limitations

* Only three calibrated twins; any new twin must add its own calibration test.
* The LSW twin is single-pass and vacuum-only; above ~0.7 meV it does not reproduce the published combined limit; ALPS II and cavity-enhanced designs are not modelled.
* `ringbec` is a linear-phonon Gaussian-state model; it is an analog for expanding-universe phonon physics, not cosmology.
* All DOIs in `paper.bib` were re-checked on 2026-12-05 against Crossref and doi.org (the Zenodo dataset DOI is a DataCite record and is not in Crossref; it resolves at doi.org and the Zenodo API). The ALPS I arXiv id 1004.1313, cited in `NOTICE.md`, matches the Ehret et al. 2010 DOI.
* Author affiliation and ORCID are in `CITATION.cff` and `paper.md`. Public repository: https://github.com/mem80174-sketch/vbench. Archived on Zenodo: [10.5281/zenodo.24885597](https://doi.org/10.5281/zenodo.24885597) (v1.0.0; concept DOI for all versions [10.5281/zenodo.24885596](https://doi.org/10.5281/zenodo.24885596)).
