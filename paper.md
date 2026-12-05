---
title: 'vbench: calibrate-first digital twins with four-number scoring'
tags:
  - Python
  - digital twins
  - instrument design
  - gravitational waves
  - axion-like particles
  - analog gravity
authors:
  - name: Joseph A. Guidetti
    orcid: 0009-0001-3669-0723
    affiliation: 1
affiliations:
  - name: Independent researcher, California, USA
    index: 1
date: 5 December 2026
bibliography: paper.bib
---

# Summary

`vbench` is a small Python package for digital twins of instruments and data-analysis pipelines. Its design rule is that a twin may forecast only after it reproduces a published real result in its class; otherwise its output is labelled `UNCALIBRATED`. Sensitivity is reported as four numbers, PAPER, WORST, NORMAL and BEST, which differ only in instrument and engineering parameters (noise, sensor specification, isolation, temperature, duty cycle) and never in physical constants or hypothesis couplings. The package also converts a count of analysis trials into the local threshold needed for a five-sigma global detection, using the look-elsewhere correction [@GrossVitells2010], and reports a minimum detectable coupling. Twins validate design and sensitivity; they do not test or support new physics.

# Statement of need

Proposals for tabletop and space experiments often quote a single sensitivity that mixes an optimistic instrument with an uncertain physical coupling, and a forecast code is rarely checked against any published result. `vbench` gives researchers a minimal scaffold that (i) forces a calibration test against a published number before a forecast is trusted, (ii) separates engineering uncertainty from physics assumptions through four-number scoring, and (iii) makes the number of analysis trials explicit in the claimed significance. It is aimed at instrument scientists and students who need a transparent, testable starting point rather than a full instrument simulator.

# State of the field

General simulation frameworks exist for individual domains (pulsar-timing likelihood codes, optical-cavity simulators, cold-atom solvers), but we are not aware of a lightweight package whose organising principle is calibrate-first plus four-number scoring across domains. `vbench` does not replace domain codes; it is a thin layer in which each twin carries its own calibration test. This statement is based on the author's own literature check and should be extended with a systematic search before submission.

# Software design

The package has no dependency beyond NumPy [@Harris2020] and SciPy [@Virtanen2020]. `vbench.analysis` implements the global-significance and minimum-detectable-coupling helpers, `vbench.scoring` the four-number scoring with `None` meaning NOT SCORED when no sourced specification exists, and `vbench.noise` standard noise forms. Three calibrated twins ship with tests:

* **Light shining through a wall** (`vbench.lsw`): a hidden-photon twin using $P = 16\chi^4\sin^2(qL_1/2)\sin^2(qL_2/2)$ with the production/regeneration tube lengths and wavelength of the ALPS I paper [@Ehret2010]. Its kinetic-mixing floor, $2.905\times10^{-7}$ from the best Table-1 probability limit, agrees (ratio 0.998) with the floor $2.911\times10^{-7}$ that we vector-digitised from the paper's Fig. 5. The unfitted twin curve is also within $[0.975,1.046]$ of the digitised curve over 0.105--0.66 meV; above about 0.7 meV the published limit combines several data sets and gas pressures, which the twin does not model. The status is *calibrated (floor and smooth-region shape)*. (An earlier draft compared a subset of the rows with an unsourced $\sim2\times10^{-7}$; that comparison was withdrawn.)
* **Pulsar-timing spectral pipeline** (`vbench.ng15`): a power-law fit to the public NANOGrav 15-yr Hellings–Downs free-spectrum density [@Agazie2023; @NG15KDE2023]. The maximum-likelihood amplitude $7.1\times10^{-15}$ and slope $3.12$ lie inside the published 90% intervals ($6.4^{+4.2}_{-2.7}\times10^{-15}$ and $3.2\pm0.6$), and the fixed-slope amplitude $2.7\times10^{-15}$ lies inside $2.4^{+0.7}_{-0.6}\times10^{-15}$. This is an agreement test with a published analysis, not an independent re-derivation.
* **Expanding ring condensate** (`vbench.ringbec`): a linear-phonon Gaussian-state twin of the ring Bose–Einstein condensate experiment [@Eckel2018]. The speed of sound is scaled as $R^{-2/7}$ so that $\omega_i/\omega_f = a^{9/7}$, and $c_0$ is derived from the quoted peak rim speed of $1.3c$; the tests are therefore consistency checks (*calibrated-scaling*), and amplitude and Hubble friction are not calibrated.

Running `pytest` executes thirteen tests covering the three twins and the analysis helpers.

# Research impact statement

`vbench` is at an early stage (version 0.1.0). It has been used by the author to organise design forecasts for several proposed tests of gravity and hidden-sector physics in an exploratory research workflow; none of those results is claimed here, and no independent users or citations exist yet. We state this plainly rather than claim impact the software has not yet had.

# Limitations

Only three twins are calibrated. The light-shining-through-wall twin is single-pass and does not model cavity-enhanced designs. The ring-condensate twin is an analog model, not cosmology. The NANOGrav data arrays are redistributed under CC-BY 4.0 (Zenodo 10.5281/zenodo.8060824; see `NOTICE.md`). The bibliography DOIs in `paper.bib` were checked against Crossref or doi.org on 5 December 2026.

# AI usage disclosure

Generative AI was used in this work. The software, tests and this paper were drafted by an AI assistant (Aaron, Grok Bot) working at the direction of the author, who proposed the calibrate-first and four-number scoring rules and the scope of the package. AI systems cannot be authors under journal and COPE policy, so the assistant is credited here and in `CITATION.cff` and the README but is not listed as an author. The human author is solely responsible for reviewing, validating and submitting the work, for its accuracy, and for the licence and conflict-of-interest declarations; each numerical claim above can be reproduced with `pytest` or the cited public data.

# Acknowledgements

Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot), who wrote the code, tests and first draft of this paper under his direction. We thank the NANOGrav collaboration for making the 15-yr data products public under a CC-BY 4.0 licence.

# References
