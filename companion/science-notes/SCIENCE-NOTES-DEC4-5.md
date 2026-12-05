# Science notes, Dec 4–5, 2026: ideas, tests, limits and open questions (DRAFT for review)

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)

Companion to `WHEEL-PORTAL-SKETCH-NOTE.md`. It collects what came out of the Dec 4 afternoon and evening dialog and the overnight runs into Dec 5 (run outputs up to 8:15 AM PT). Written Dec 5, 2026. Status: DRAFT, not posted, not sent.

**What this is not.** It is not a claim of new physics. A simulation or digital twin only knows the rules put into it. It can show whether a proposed experiment could see an effect and how small, and it can reproduce published numbers to show the code is sound. It cannot discover a new force or particle. Every idea below is a HYPOTHESIS until real data support it. Where an idea conflicts with established physics, that is stated plainly in the entry.

**Labels.** HYPOTHESIS = idea from Joseph, no supporting result. ANALOG = a lab system that mimics a piece of the maths, not the physics itself. FRINGE = low prior, included only because it is testable. CHOSEN = an input we picked, not a measured value. FM = from memory, unverified. DISPUTED = published claims that others contest.

**Scope of the review set.** The vbench package, repository, paper and citation file that were already sent for review are unchanged by this note. Nothing here has been posted, uploaded or sent. File names below are those of the working set; the files included in this companion folder are listed in `../README.md`, and some working files named in the text are not included.

---

## 1. Ideas and what-ifs (all HYPOTHESIS)

Each entry gives the idea in public-safe words, the closest published precedent (DOI checked against Crossref on Dec 5, 2026 unless marked), and a concrete test hook. Results for each hook are in section 2.

**H1. A "universal song" built from published natural frequencies** (Joseph, Dec 4, about 10:28 PM PT; made public at about 11:02 PM PT).
Take measured frequencies from the sky and the lab (Earth resonances, pulsar spins, the hydrogen line, solar oscillations, a galaxy-cluster pressure wave), move them into hearing range by whole octaves only so every ratio stays exact, and play them together.
- Precedent: NASA and LIGO sonification of real data. The Perseus cluster ripples (Fabian, Sanders, Allen et al., MNRAS 344, L43, 2003, doi:10.1046/j.1365-8711.2003.06902.x). The public note derived from it is 475.70 Hz after +57 octaves (`PERSEUS-NOTE-PROVENANCE-*.json`; the period is only "about", so the pitch is good to roughly a semitone). The GW150914 chirp (Abbott et al., PRL 116, 061102, 2016, doi:10.1103/PhysRevLett.116.061102).
- Test hook: a pre-registered focus-and-surround test (section 2, rows 1–3). Anyone can regenerate the audio from `PUBLIC-VOICES-*.json` and `MUSICAL-EQUATION.md`.
- Honest status: the song is music built on real numbers. A tone chosen from a physical frequency does not couple to that physical system.

**H2. Play it forward and backward (positive and inverse), and "send it negative"** (Joseph, Dec 4, about 11:11 PM PT).
- Precedent: acoustic time reversal (Fink, Physics Today 50(3), 34, 1997, doi:10.1063/1.881692; Draeger & Fink, PRL 79, 407, 1997, doi:10.1103/PhysRevLett.79.407). Time reflection of light at a rapidly changing material, which Joseph found in news coverage on Dec 4 at about 4:29 PM PT: Bacot et al., Nat. Phys. 12, 972, 2016, doi:10.1038/nphys3810; Moussa et al., Nat. Phys. 19, 863, 2023, doi:10.1038/s41567-023-01975-y.
- Correction: a sound plus its exact polarity-inverted copy cancels by ordinary linearity. The twin shows the cancellation at −275.65 dB in the audio buffer and −632.09 dB on the focus grid (`FIB-NEG-*.json`). That is arithmetic, not a new effect.
- Test hook: positive-only, negative-only and positive+negative arms, each against shuffled, detuned and phase-scrambled controls.

**H3. The golden ratio as a tuner** (Joseph, Dec 4, about 11:09 PM PT) and Fibonacci numbers used directly as frequencies (55, 89, 144, 233, 377, 610, 987, 1597 Hz).
- Precedent: Coldea et al., Science 327, 177, 2010, doi:10.1126/science.1180085 (a measured mass ratio equal to the golden ratio in a magnetic chain, from E8 symmetry). Shechtman, Blech, Gratias & Cahn, PRL 53, 1951, 1984, doi:10.1103/PhysRevLett.53.1951 (quasicrystals).
- Test hook: tuner-lock (lock targets step along 3/2, 5/3, 8/5, 13/8 … toward phi) and anti-lock (phi as the spacing least likely to beat) arms, plus a window-scan test for golden-ratio coincidences.
- Correction: phi has no finite fraction, so a tuner can lock to a convergent but never to phi itself. The leftover is the honest residual. Musical use of phi does not make a physical coupling.

**H4. Measure the space around the focus, not only the focus** (Joseph, Dec 4, about 11:07 PM PT). The focal peak might move or spread outward.
- Test hook: a 3D grid around the focus (15³ = 3375 points) with ring-like maxima and drift checked against controls. Run; see section 2.

**H5. The broad "dent" at the focus is a space bend; widen it and see-saw it to make waves** (Joseph, overnight).
- Precedent: analog gravity, where a fluid or condensate carries an effective metric (Unruh, PRL 46, 1351, 1981, doi:10.1103/PhysRevLett.46.1351). An expanding ring-shaped condensate as an expanding universe in the lab (Eckel et al., PRX 8, 021021, 2018, doi:10.1103/PhysRevX.8.021021). The river model of black holes (Hamilton & Lisle, Am. J. Phys. 76, 519, 2008, doi:10.1119/1.2830526).
- Correction: a lab-scale see-saw radiates quadrupole gravitational waves 15–20 orders of magnitude below LIGO's reach (strain 1e-43 to 1e-39, `DISCOVERY-RANKING.md`). The measurable part is the near-field Newtonian pull. The tank version is ANALOG, not gravity.
- Test hook: Mathieu parametric-drive check in the ring-condensate twin; near-field line in a lab-tier see-saw.

**H6. A cancelled "still point" as a zero reference, a spotlight for hidden things, and a place to trap a particle** (Joseph, overnight).
- Precedent: the dark-fringe operating point of laser interferometers and null-measurement methods generally (named in `WHAT-CHANGED.md`; no DOIs were checked in this pass).
- Correction: the stillness at the antiphase point is a pressure null, not a velocity null. The in-phase pair gives the velocity null.
- Test hook: the P-DARK residual at the dark port in oil, smoke and droplet channels, with the KNOWN-FAINT calibration recovered every session.

**H7. Leftovers, rounding and noise as a signal channel; "keep the odd bits"** (Joseph, Dec 4 at about 10:26 PM PT and overnight).
- Precedent: a global magnetometer network that treats correlated transients across sites as the signal (GNOME; Afach et al., Nat. Phys. 17, 1396, 2021, doi:10.1038/s41567-021-01393-y).
- Test hook: flag-never-delete noise ledger, variance lock-in, sealed-key blind injection, and an independent second analysis (replication B).

**H8. A hidden "family" of forces and a hidden or mirror sector that acts through gravity and weak mixing** (Joseph, overnight; also his Dec 5 sketch).
- Precedent: kinetic mixing of a hidden photon (Holdom, Phys. Lett. B 166, 196, 1986, doi:10.1016/0370-2693(86)91377-8). Mirror matter (Foot, Lew & Volkas, PLB 272, 67, 1991, doi:10.1016/0370-2693(91)91013-L; Berezhiani, Dolgov & Mohapatra, PLB 375, 26, 1996, doi:10.1016/0370-2693(96)00219-5; Berezhiani, Comelli & Villante, PLB 503, 362, 2001, doi:10.1016/S0370-2693(01)00217-9; Okun, Phys.-Usp. 50, 380, 2007, doi:10.1070/PU2007v050n04ABEH006227; Foot, IJMPA 29, 1430013, 2014, doi:10.1142/S0217751X14300130).
- Test hooks: light-shining-through-wall (ALPS I, Ehret et al., PLB 689, 149, 2010, doi:10.1016/j.physletb.2010.04.066); neutron to mirror-neutron search (Broussard et al., PRL 128, 212503, 2022, doi:10.1103/PhysRevLett.128.212503); extra radiation in the early universe (Planck 2018, A&A 641, A6, doi:10.1051/0004-6361/201833910); mirror-star signatures (Curtin & Setford, JHEP 03 (2020) 041, doi:10.1007/JHEP03(2020)041).
- Correction: a symmetric mirror sector at the temperature ratio allowed by the early-universe limits cannot supply the dark-matter amount. Asymmetric baryogenesis is needed (see section 2, WHEEL-RATIO).

**H9. Black holes as pumps; the universe "inhaling and exhaling"; a negative or reverse inflation before inflation; cycles** (Joseph, overnight).
- Precedent: the cyclic model (Steinhardt & Turok, Science 296, 1436, 2002, doi:10.1126/science.1070462) and the ekpyrotic model (Khoury, Ovrut, Steinhardt & Turok, PRD 64, 123522, 2001, doi:10.1103/PhysRevD.64.123522). Black holes coupled to the cosmic expansion as a source of dark energy (Farrah et al., ApJL 944, L31, 2023, doi:10.3847/2041-8213/acb704). That claim has drawn published rebuttals which this note did not review, so treat it as DISPUTED.
- Test hooks: tensor-to-scalar ratio and spectral-index checks against BICEP/Keck and LiteBIRD forecasts (HILL-RESET); a black-hole energy ledger (FUEL-CYCLE); an interacting dark sector fit to DESI data (H11).
- Correction: the second law means local entropy is not reversed by a cycle (Egan & Lineweaver 2010, as cited in `LATE-MODULES-H-*.md`; not re-verified here). The Dec 4 "wheel going downhill that keeps itself moving" picture is a perpetual-motion framing unless the energy source is named. In the models above the energy comes from the expansion or from the brane collision, not from nowhere.

**H10. Primordial waves that arrive late like an echo or a sonic boom, with different speeds from big and small galaxies** (Joseph, overnight).
- Precedent: cosmological sources of the nanohertz background tested by NANOGrav (Afzal et al., ApJL 951, L11, 2023, doi:10.3847/2041-8213/acdc91); the background itself (Agazie et al., ApJL 951, L8, 2023, doi:10.3847/2041-8213/acdac6); the speed of gravitational waves (Abbott et al., ApJL 848, L13, 2017, doi:10.3847/2041-8213/aa920c).
- Test hook: fit broken, peaked and blue-tilted spectra to the public NANOGrav 15-year free spectrum (PUMP-ECHO).
- Correction: "outran spacetime" is not a local speed violation. Superluminal recession during inflation is ordinary cosmology.

**H11. Dark energy and dark matter exchange energy like Newton's-cradle gears; light as a driver** (Joseph, overnight).
- Precedent: interacting dark-energy fits to DESI DR2 BAO (DESI Collaboration, PRD 112, 083515, 2025, doi:10.1103/tr6y-kpc6; Silva et al., arXiv:2503.23225, PRD 111, 123511, 2025).
- Test hooks: DARK-GEARS (energy and momentum transfer), CLACKER (anti-phase versus in-phase exchange), LIGHT-DRIVEN-DE (a dark-energy term following the star-formation rate).

**H12. The graviton as a link or shadow of the hidden force** (Joseph, overnight).
- Precedent: bigravity (Hassan & Rosen, JHEP 02 (2012) 126, doi:10.1007/JHEP02(2012)126) and gravitational-wave oscillation (Max, Platscher & Smirnov, PRL 119, 111101, 2017, doi:10.1103/PhysRevLett.119.111101). Gravity leaking off a brane (Dvali, Gabadadze & Porrati, PLB 485, 208, 2000, doi:10.1016/S0370-2693(00)00669-9). Detecting single gravitons with quantum sensors (Tobar et al., Nat. Commun. 15, 7229, 2024, doi:10.1038/s41467-024-51420-8). Gravity-mediated entanglement tests (Bose et al., PRL 119, 240401, 2017, doi:10.1103/PhysRevLett.119.240401; Marletto & Vedral, PRL 119, 240402, 2017, doi:10.1103/PhysRevLett.119.240402).
- Test hooks: oscillation envelope against standard-siren distances (SHADOW-GRAVITON); three trap routes (GRAVITON-TRAP). No single graviton has ever been detected.

**H13. Entanglement riding on a hidden channel, "clock hands" that shift together, splitting entanglement as a small-scale inflation, and "time messages"** (Joseph, overnight).
- Correction, plainly: entanglement cannot carry a message. Measuring one half of an entangled pair does not change the other half's statistics (no-signaling theorem). Loophole-free Bell tests confirm the correlations without any signal (Hensen et al., Nature 526, 682, 2015, doi:10.1038/nature15759). A bound on a hypothetical nonlinear term in quantum mechanics that would allow signaling is about 4e-27 of the transition energy scale (Bollinger et al., PRL 63, 1031, 1989, doi:10.1103/PhysRevLett.63.1031, as quoted in `WHAT-IFS.md`).
- Closest published idea: a link between entanglement and spacetime geometry (Maldacena & Susskind, Fortschr. Phys. 61, 781, 2013, doi:10.1002/prop.201300020). It does not allow signaling either.
- Test hook: SPLIT-TIMING (a remote shift on a partner channel that standard quantum mechanics says is zero) and CLOCK-ENTANGLE visibility algebra. Any apparent signal in these is classified as a leak by rule.

**H14. Spacetime foam or jitter, caught by a "reverse prism" for faint smeared light** (Joseph, overnight).
- Precedent: photon arrival-time limits on quantum-gravity dispersion (Abdo et al., Nature 462, 331, 2009, doi:10.1038/nature08574; Vasileiou et al., PRD 87, 122001, 2013, doi:10.1103/PhysRevD.87.122001). Holometer limits on rotational noise (Richardson et al., PRL 126, 241301, 2021, doi:10.1103/PhysRevLett.126.241301).
- Test hook: public GRB 090510 band lags; a bent-arm jitter grid (twin).

**H15. Moonlight, the Moon and tides in the song** (Joseph, Dec 4 around 10:40 PM PT and overnight).
- Test hook: real Apollo 12 seismometer data (MOON-SONG) and lunar-phase terms in a bench twin (LUNAR). Home rigs cannot see the tide itself (about 1e-7 g), so an effect that size would be a systematic.

**H16. A spinning rig might pull or block hidden things; the old gyroscope weight-loss claim** (Joseph, overnight).
- Precedent and rule-out: Hayasaka & Takeuchi, PRL 63, 2701, 1989, doi:10.1103/PhysRevLett.63.2701, was not reproduced (Faller et al., PRL 64, 825, 1990, doi:10.1103/PhysRevLett.64.825). Label: FRINGE / refuted.
- Test hook: spin-rate scaling and imbalance covariates in a turntable twin (SPIN-MAG).

**H17. Big galaxies cross the middle and small ones race along the edges like a space-time wave; galaxy spins and the cosmic web** (Joseph, overnight).
- Precedent: emergent gravity (Verlinde, SciPost Phys. 2, 016, 2017, doi:10.21468/SciPostPhys.2.3.016); wave ("fuzzy") dark matter (Hu, Barkana & Gruzinov, PRL 85, 1158, 2000, doi:10.1103/PhysRevLett.85.1158; Schive, Chiueh & Broadhurst, Nat. Phys. 10, 496, 2014, doi:10.1038/nphys2996); rotation-curve data (Lelli, McGaugh & Schombert, AJ 152, 157, 2016, doi:10.3847/0004-6256/152/6/157).
- Test hooks: SPARC outer-slope versus environment (BIG-WAVE), weak-lensing acceleration relation (EMERGENT-SPACE), soliton-core fits (WAVE-DM-RIDE).

**H18. Is spacetime a cubic lattice? (a simulation-hypothesis test posed as physics)** (Joseph, overnight).
- Precedent: Beane, Davoudi & Savage, Eur. Phys. J. A 50, 148, 2014, doi:10.1140/epja/i2014-14148-0.
- Test hook: cubic alignment of the highest-energy cosmic-ray arrival directions (public Auger open data).

**H19. Time crystals inside the nucleus** (Joseph, overnight). Correction: time crystals are many-body systems that break time-translation symmetry (Wilczek, PRL 109, 160401, 2012, doi:10.1103/PhysRevLett.109.160401; first discrete-time crystal in a trapped-ion chain, Zhang et al., Nature 543, 217, 2017, doi:10.1038/nature21413). No observation places one inside a nucleus. The bench item here is an NMR-style ANALOG that scores zero for new physics by construction.

**H20. Cosmic rays as part of the "equation"** (Joseph, Dec 4, about 10:08 PM PT). Correction: the primary cosmic-ray beam is mostly protons. Neutrons and muons at the ground are secondary products. In the song, the mist and cloud-chamber percussion uses the published sea-level muon flux scaled to a stated 100 cm² area as a rhythm, not a measurement.

**H21. Wheel-portal sketch and the rings as a giant atom** (Joseph, Dec 5). See `WHEEL-PORTAL-SKETCH-NOTE.md`. Two corrections to that file's precedents are in section 5 below.

---

## 2. Tests and sims actually run

All numbers below are copied from the output file named in the last column. Twins validate design and sensitivity, not new physics. "Survivors" means results above the global five-sigma threshold after look-elsewhere correction.

### 2a. The song, its method and its audio checks

| # | Test | Numbers | File |
|---|---|---|---|
| 1 | Focal-surround, tuned/inverse/detune/gate | 3375 grid points, 16 times, spacing 0.48 m, extent 3.36 m; 324000 trials; local z threshold 7.0515; **0 survivors** | `FOCAL-SURROUND-*.json` |
| 2 | Golden tuner-lock and anti-lock, same grid | 3375 points, 8 times; 270000 trials; z threshold 7.0261; **0 survivors** | `GOLDEN-*.json` |
| 3 | Fibonacci and negative arms | 162000 trials; z threshold 6.9545; **0 survivors**; exact invert cancels at −275.65 dB (buffer) and −632.09 dB (grid) | `FIB-NEG-*.json` |
| 4 | Golden-ratio window-scan coincidence test | global p 0.455 (null) | `DISCOVERY-RANKING.md` row 60 |
| 5 | Residual line search, one unblinded look | 661500 trials; z threshold 7.1502; 4123 candidates flagged; residual rms 8.808883434393506e-06 against mid rms 0.08496232577808426. The 4123 are explained as a Gaussian threshold applied to exponentially distributed periodogram bins plus 16-bit rounding lines, not as signals. Injected lines recovered 8/8 at every tested SNR from 0.25 to 8 | `HIDDEN-LISTEN-UNBLIND-*.json`, `REFEREE-REPORT.md` |
| 6 | Odd-feature finder, thresholds frozen first | z flag 5.0; 5 flags; 0 unexplained by the model | `ODD-FINDER-UNBLIND-*.json`, `ODD-FINDER-BLIND-FREEZE-*.json` |
| 7 | Independent replication (replication B, own code, blind) | 0 candidates for anything new; every flag has an ordinary cause (16-bit rounding, rounding of fading tails, one exact sign-flipped file). Full-length line search recovers a steady sine at ≥ 0.064 sigma (about 5.6e-7 of full scale, about −125 dBFS peak) in about 75–88% of cases. Block-level limits 0.29–0.54 sigma (−106 to −112 dBFS). Two sample-entropy cells failed confirmation (p = 0.18, 0.08). One earlier label ("−596 dB") could not be reproduced in 0 of 288 formula combinations | `REFEREE-REPORT.md`, `replication-B/` |
| 8 | Blind-injection rehearsal (twin key) | 0 false alarms in 356 background trials; efficiency 100 percent at ≥ 1× effective minimum detectable level; key and detections hashed before unblinding | `DISCOVERY-RANKING.md` (Foundations), `BLIND-INJECTION-HASH-*.txt` |
| 9 | Look-elsewhere table | 15063 trials excluding the axion-like-particle family; local z 5.22 for 3σ global and 6.61 for 5σ global (5.79 and 7.07 with the 360000-bin axion-like-particle family) | `LOOK-ELSEWHERE.md` |

Fixes disclosed in the run (`WHAT-CHANGED.md`): a circular "outside" proxy was found to be VOID and every conclusion drawn from it was withdrawn; the replacement image-source model gave 0 flags. An exact cancellation between two voices at 72 Hz was found and kept as a deliberate "still point" stem. A 16-bit truncating quantizer was replaced by rounding with dither. A first droplet injection test used the wrong template and was withdrawn.

### 2b. Digital twins of the bench (minimum detectable eps, 80% power, 10 runs per arm)

| Twin | Tier | Min detectable eps | False-alarm rate at eps = 0 |
|---|---|---|---|
| oil lever | 1 | 0.0353 | 0.05 |
| smoke PIV | 1 | 0.0533 | 0.00 |
| dark port | 1 | 0.000353 | 0.00 |
| orientation flip | 1 | 0.0173 | 0.00 |
| thermal floor | 1 | 0.286 | 0.00 |
| echo box | 2 | 0.1 | 0.00 |
| node trap | 2 | 7.5e-07 | 0.00 |
| holo hit map | 2 | 0.126 | 0.00 |

Source: `digital-twins/README.md` (seed 4460, 20 Monte Carlo trials per eps). Dark-versus-bright gain is 7.6 dB in the open twin, 12 dB in the KFR ladder, capped by leak drift and not by the −29.6 dB null (`WHAT-CHANGED.md`, `digital-twins/README.md`). Lock-in with a 13 s ON/OFF cycle gives noise falling as T^-0.5 (fitted slopes −0.53 and −0.49 under an assumed 1/f knee of 0.05 Hz). Blind salting dry run: 32 of 36 hidden injections recovered (89%), 2 false positives (1.6%), median recovered eps 1.07 × truth (IQR 0.97–1.13) (`digital-twins/BENCH-CHALLENGE.md`). A network of home rigs with each site at z = 2 reaches 81% detection with 8 rigs and 99.8% with 16 (same file). Sidereal versus solar separation: the regressor correlation is −0.998 at 7 days, −0.69 at 91 days and 0.0007 at 365 days; an injected sidereal term is detected 10% of the time at 91 days, 70% at 183 days and 100% at 365 days (`WHAT-IFS.md`). Many of the noise inputs are ASSUMED and the twin minimum detectable values could move by about 3× either way (`REFEREE-REPORT.md`).

### 2c. Calibration anchors (the vbench toolkit and the hidden-force atlas)

| Check | Numbers | File |
|---|---|---|
| Light-shining-through-wall twin against ALPS I | twin kinetic-mixing floor 2.905e-07 against 2.911e-7 vector-digitised from the paper's Fig. 5 (ratio 0.998); curve within [0.975, 1.046] over 0.105–0.66 meV; not reproduced above about 0.7 meV. Four-number score: PAPER 2.9e-07, NORMAL 3.6e-07, WORST 5.1e-07, BEST not scored | `LATE-MODULES-H-*.md`, `CITATION-CHECK-vbench.md` |
| NANOGrav 15-year spectral pipeline | free fit log10 A = −14.151 (A about 7.1e-15), gamma 3.12 (chi2 24.86), inside the published 90% intervals 6.4 (+4.2/−2.7)e-15 and 3.2 ± 0.6; fixed-slope A = 2.70e-15 | `LATE-MODULES-H-*.md`, `CITATION-CHECK-vbench.md` |
| Other pulsar arrays, same method | EPTA DR2full log10 A −14.63 (+0.36/−0.51), gamma 4.37 (+0.83/−0.69); IPTA DR2 log10 A −14.20 ± 0.28, gamma 3.83 (+0.68/−0.77); PPTA DR3 30 bins log10 A −14.42 (+0.09/−0.11), gamma 3.38. PPTA DR3 is marked UNCALIBRATED (fixed-slope value is about 1.5σ off, 60 bins fails) and used for no claim | `RULED-OUT-*.md`, `LATE-MODULES-I-*.md` |
| Ring condensate | rim speed, frequency-ratio exponent and phonon quanta reproduced; Mathieu formula n = sinh²(εωT/2) matched to 1.0000 | `LATE-MODULES-I-*.md` |
| Atlas calibration checks | Eot-Wash 2020 curve crosses alpha = 1 at 38.6 μm (text 38.6); MICROSCOPE plateau 1.06e-11 against abstract < 1e-11; ALPS II minimum 2.01e-7 against 2.0e-7; LZ minimum 2.18e-48 at 40 GeV against 2.2e-48 | `hidden-force-atlas/README.md` |
| Toolkit tests | 13 tests in four files; 24 files, 2,512,894 bytes in the public file list | `RELEASE-MANIFEST.md` |

### 2d. Public-data analyses and twins from the overnight modules

All are nulls or consistency checks. None is a detection.

| Module (idea) | Result | File |
|---|---|---|
| DARK-GEARS energy transfer (H11) | xi 95% interval [−0.02, 0.08] (grid step 0.02). Chi2: LCDM 1413.51, w0wa 1409.04 on 1605 points. Marked APPARENTLY TIGHTER only because growth uses a fixed-amplitude approximation; not claimed | `LATE-MODULES-H-*.md`, `RULED-OUT-*.md` |
| DARK-GEARS momentum transfer | A at w = −0.9, 95% interval [0, 0.5] (about 10 b/GeV), comparable to published limits | same |
| CLACKER (H11) | chi2 anti-phase 1410.16, in-phase 1410.27, BALANCE-RIPPLE 1408.33, LCDM 1413.51; dBIC against LCDM +26 (worse) | `LATE-MODULES-H-*.md` |
| LIGHT-DRIVEN-DE, DOWNHILL, BALANCE-RIPPLE (H11) | 95% intervals [0.02, 0.08], [0.0364, 0.153], [0.015, 0.09], excluding zero locally; dBIC +5.3 to +5.5 (disfavoured); shifted/shuffled-history null p 0.22. Local preference only | `RULED-OUT-*.md` |
| Hybrids (4 of them) | no hybrid beats its parent parts on BIC; p global 1 | `RULED-OUT-*.md` |
| BOUNCE low-l cutoff (H9) | dchi2 10.47, p global about 0.001 with an approximate low-l likelihood; free-amplitude p 0.01. Not evidence across 15063 trials | `RULED-OUT-*.md` |
| HILL-RESET (H9) | LiteBIRD detect fractions 0.002 / 0.147 / 0.842 for r = 0 / 0.002 / 0.004; matter bounce with n_s = 1 fails by 8.4 sigma (prediction FM) | `LATE-MODULES-H-*.md` |
| FUEL-CYCLE (H9) | accreted rest-mass 9.14e59 erg/Mpc³, radiated 9.1e58, kinetic 2.6–4.8e57; peak at z 1.87; rhythm link to BALANCE-RIPPLE or CLACKER best p 0.18, others 0.46–0.74 (no link) | `LATE-MODULES-H-*.md` |
| CCC tree-rings, low-variance rings (cyclic precedent: Moss et al., JCAP 04 (2011) 033, doi:10.1088/1475-7516/2011/04/033; Wehus & Eriksen, ApJL 733, L29, 2011, doi:10.1088/2041-8205/733/2/L29) | 0 rings below z −3 (simulations average 0.43); deepest z −2.65; p global 0.987 | `digital-twins/twin-results/ccc_tree_rings.json` |
| PUMP-ECHO (H10) | free-slope power law preferred; dBIC against it: broken power law +2.58, log-normal peak +4.56, blue-tilted inflation +4.88 (violates the extra-radiation limit), PL13/3 + peak +4.51. Twin null p global 0.73; blind 0/6 recovered, 0 false flags | `LATE-MODULES-H-*.md` |
| GW-PATCH (H10) | NANOGrav anisotropy against 2MRS and CMB dipole: min p 0.38 over 6 tests, Sidak 0.94 | same |
| WAVE-RIDE (H10) | photon periodicity in GRB 090510: p global 0.040 (50–500 Hz), 0.080 (100–500 Hz); expected GR effect about 1e-26 s | same |
| SHADOW-GRAVITON (H12) | mixing B unconstrained at 95% for every anchor; 19–37% of the grid excluded; self-acceleration fit chi2 1787 against LCDM 1414 (dBIC +381), strongly disfavoured under an approximate background | `LATE-MODULES-H-*.md`, `LATE-MODULES-I-*.md` |
| GRAVITON-TRAP and SPLIT-TIMING (H12, H13) | demo twins only; Welch-t twin detects a 0.4 sd remote shift 10/15 and 0.6 sd 15/15 (a standard-QM null predicts none) | `LATE-MODULES-H-*.md` |
| MINI-INFLATE (H13, ANALOG) | final quanta fall for m = 1, 2 (0.095 to 0.055 for m = 1) and rise for higher m; four-cycle hybrid 0.050 without splits against 0.101 with a split each turn | same |
| MIRROR-LIGHT, MIRROR-STARS (H8) | 348603 Gaia stars within 100 pc; 144 in the CHOSEN faint-blue box; 57 after quality cuts; X-ray cross-match 0 and 0 matches (eRASS1, ROSAT 2RXS; controls 0.17 per set) | `LATE-MODULES-I-*.md` |
| HIDDEN-COUNT (H8) | at T'/T = 1 zero hidden massless gauge bosons fit (each adds 1.14 to the extra-radiation number against limits of 0.13–0.30). Maximum T'/T for 12 massless bosons: 0.38 (Planck 2018), 0.33 (ACT DR6), 0.35 (BBN) | same |
| WHEEL-RATIO (H8, H21) | Planck 2018 gives dark-to-ordinary matter 5.36 ± 0.06 and a hidden-matter fraction 0.843 ± 0.002. An 85/15 split is 4.7 sigma away (formal, no covariance); a 3:1 (75/25) split is 37 sigma away. Matching 5.36:1 with a mirror sector needs eta'/eta of 54–82 at the largest allowed T'/T | same |
| GHOST-PASS (H8) | an unscreened ionised mirror plasma would have sigma_T/m about 1412 cm²/g at 3000 km/s (CHOSEN, crude), about 3004 times the 0.47 cm²/g cluster bound, so it would not pass through like a ghost. Neutral, compact or screened mirror matter is not excluded by this | same |
| FOAM-REVERSE (H14) | E_QG,1 > 2.95e+17 GeV = 0.024 of the Planck energy (our weak result; published limits are far stronger, see section 3) | `digital-twins/twin-results/foam_reverse.json` |
| LATTICE-CHECK (H18) | 109 highest-energy events; lattice spacing b < 3.73e-12 fm; cubic alignment statistic T = 2.67, p = 0.35; fraction in 20-degree cones f < 0.22 (95%); twin power 0.98 at f = 0.3 | `digital-twins/twin-results/lattice_check.json` |
| LIMB-LOCK (H5-related, "limb beam" idea) | GR deflection 2.781e-09 rad at the Earth's surface; twin 5-sigma change of the signal PAPER 6.8e-06, NORMAL 6.8e-05, WORST 5.5e-04, BEST 2.0e-06; public COSMIC-2 profiles (112) scatter 6280 times the GR signal, so not usable | `LATE-MODULES-I-*.md` |
| BOUNCE-BACK-GRAVITY | lunar-ranging twin with one free parameter (15 cm per normal point) gives 5.03e-14 against the published 5e-14 | same |
| STEADY-STREAM | real GRACE-FO data NOT REACHED (login required); twin 5-sigma 1-day line amplitude 2.4e-11 m (PAPER) to 1.9e-09 m (WORST) | same |
| MOON-SONG (H15) | Apollo 12 impact coda lasts 1110 s above twice the pre-impact noise (peak 30-s rms 70 against 6.6 counts, 11×); 6637 catalogued events show peaks at 13.6, 27.5, 14.8 and 29.6 days (tidal, explained) and 203 days; no unexplained period claimed | same |
| SLICHTER search (proxy data) | splitting-law p 0.77; bound about 0.2–0.5 nm/s² (proxy, not the reference network) | `DISCOVERY-RANKING.md` |
| SPARC, BIG-WAVE, EMERGENT-SPACE, WAVE-DM-RIDE (H17) | BIG-WAVE max-statistic global p 0.27 and 0.30, power about 88% at 0.05 dex per sigma. Lensing: emergent gravity against MOND dBIC +10 (MOND favoured) with hot gas off, sign flips with hot gas. Soliton-core model: dBIC +1.7e3 to +3.9e3 against NFW, not favoured | same |
| Celestial line-up of quakes (H15) | best local p 0.0042 over 42 trials, global about 0.18 | `LOOK-ELSEWHERE.md` |
| BAO-REWIND | injected +50% sphere not recovered (z 1.8 at the true centre); real catalogue reconstruction pending | `DISCOVERY-RANKING.md` |
| Pulsar spin-down dipole | non-globular-cluster millisecond pulsars p 0.64; with globular-cluster pulsars p 0.003, read as a systematic | same |

Pipeline failures reported as failures, not hidden: the MOON-SONG spectral-line detector false-flags 3 of 8 nulls (so no line claims are made); the DENT-SEESAW hybrid blind test recovered only 1 of 6 injections (threshold too strict); an early permutation version of the SPLIT-TIMING test was void (p-floor above threshold); the first ring-condensate twin used a wrong sound-speed scaling and missed the published frequency ratio by 35% before it was fixed.

### 2e. What the bench would look like if built

The ranked home-tier shortlist, cost and hours are in `DISCOVERY-RANKING.md`, `TOP-5-HOME-TESTS.md`, `DETECTOR-BUILD.md` and `BENCH-CHALLENGE.md`. The scoring uses judgement inputs (prior, significance, risk), so the ranking is not a probability of new physics. A null on each of the top picks is the expected outcome.

---

## 3. Rule-outs and limits (stated as published limits)

No row here is a new or tighter physical limit unless stated, and none is. "Our limit" below is what our analysis reached on public data, shown next to the best published number so that a reader can see the gap.

| Idea | Our limit | Best published limit | Comparison |
|---|---|---|---|
| Interacting dark energy, xi | 95% [−0.02, 0.08] | Interacting-DE fits to DESI DR2 (Silva et al., arXiv:2503.23225). See section 5 for an unresolved citation. | Narrower only because of a fixed-amplitude growth approximation. Not like-for-like. Not claimed |
| Dark-scattering drag A at w = −0.9 | 95% upper about 0.5 (about 11 b/GeV) | Carrilho et al. 2024, MNRAS, as quoted in `RULED-OUT-*.md` (KiDS-1000 alone: A_ds below about 20 b/GeV at 68%; with CMB and BAO 10.6 +4.5/−7.3 b/GeV) | Same order. Ours fixes w and uses linear growth |
| Quantum-gravity photon dispersion, GRB 090510 | E_QG,1 > 2.95e+17 GeV (0.024 E_Planck) | Abdo et al. 2009 (doi:10.1038/nature08574): > 1.2 E_Planck; Vasileiou et al. 2013 (doi:10.1103/PhysRevD.87.122001): > 7.6 E_Planck | Ours is about 50 times weaker. Published limits stand |
| Cubic spacetime lattice | b < 3.73e-12 fm; no cubic alignment (p 0.35) | Beane et al. (doi:10.1140/epja/i2014-14148-0): about 1e-12 fm-order | Consistent, not tighter |
| Hidden massless gauge bosons | N = 12: T'/T < 0.38, 0.33, 0.35; none at T'/T = 1 | Full mirror x < 0.64 for ΔN < 1 (Berezhiani, Comelli & Villante 2001); we reproduce 0.635 as calibration | Our own derivation, not new data |
| Hidden-photon kinetic mixing | twin floor 2.905e-07 (calibration to ALPS I) | ALPS I Fig. 5 floor 2.911e-7; ALPS II first science eps < 2.0e-7, g < 1.5e-9 per GeV (arXiv:2512.14110) | Calibration only. No new limit |
| Neutron to mirror neutron | not re-analysed | transmission < 2.5e-8 (Broussard et al. 2022) | Quoted |
| Unscreened mirror plasma | would be about 3004× the cluster bound | Harvey et al., Science 347, 1462, 2015, doi:10.1126/science.1261381: < 0.47 cm²/g (95%); Randall et al., ApJ 679, 1173, 2008, doi:10.1086/587859: < 1.25 cm²/g | Crude estimate; only neutral, compact or screened mirror matter can pass |
| Short-range fifth force at the bench scale | best reachable |alpha| about 97 | Lee et al. 2020 (doi:10.1103/PhysRevLett.124.101101): |alpha| = 1 excluded for lambda above 38.6 μm; Kapner et al. 2007 (doi:10.1103/PhysRevLett.98.021101) | Already excluded in range by torsion balances |
| Composition-dependent force at bench level | eta about 0.08 per bead pair | MICROSCOPE eta (Ti, Pt) = [−1.5 ± 2.3 ± 1.5]e-15 (Touboul et al., PRL 129, 121102, 2022, doi:10.1103/PhysRevLett.129.121102) | Excluded by 12+ orders; a hit would be a modelling error |
| Nonlinear quantum mechanics / signaling | acoustic stand-in 1.5e-06 of the carrier | about 4e-27 (Bollinger et al. 1989) | About 23 orders stronger. Any signal on a bench is a leak by rule |
| Modification of gravity, light deflection | Cassini γ − 1 = (2.1 ± 2.3)e-5 converted by us to alpha < 8.7e-6 (one-sided 95%, scalar convention) | Bertotti, Iess & Tortora, Nature 425, 374, 2003, doi:10.1038/nature01997 | Our conversion, not a new limit |
| Gravity-wave speed | not re-derived | −3e-15 < Δv/c < 7e-16 (Abbott et al. 2017, doi:10.3847/2041-8213/aa920c) | Quoted |
| Gyroscope weight change | not re-tested | Hayasaka & Takeuchi 1989 not reproduced (Faller et al. 1990) | FRINGE / refuted |
| Decay-rate constancy via song or heat | stat MDE 2.3e-4 (annual) | constancy bounds about 1e-3 to 1e-4 (as quoted in `WHAT-IFS.md`) | The neutrino flux from the Earth cannot be steered |

Additional limits from the work itself:
- A tuned time-reversal drive does peak at the intended point within a fraction of the focal spot, and a strong detune moves energy. That is the known time-reversal result (Fink 1997), not a new detection. No breakthrough is claimed.
- Home-rig limits: the rigs are 2–23 orders of magnitude short of existing bounds for the Yukawa, hidden-fuel, signaling and entanglement what-ifs (`BREAKTHROUGH-SHORTLIST.md`).
- Variants of the water and mist ideas that would need a laboratory are not described in this note.
- The ring-condensate and see-saw tank are ANALOG: they reproduce maths, not gravity.
- Several of the modules above that look like discoveries in the local statistic (for example the three dark-energy kernels with intervals that exclude zero) are not evidence after look-elsewhere correction: with 15063 trials a local 4.5 sigma is needed for 3 sigma global.

---

## 4. Open questions for a reviewer

1. Is calibrate-first (a twin may forecast only after it reproduces a published real result in its class) and four-number scoring (PAPER, WORST, NORMAL, BEST, engineering parameters only) a sound way to separate instrument uncertainty from physics assumptions?
2. The look-elsewhere count (15063 trials, local z 6.61) is conservative (Sidak, correlated cells). Is a Gross–Vitells treatment with N0 estimated from low-threshold simulations expected for every module, rather than assumed per row?
3. The ALPS I twin matches the digitised floor and the shape below about 0.7 meV but not above. What published information would a reviewer want to see to model the multi-dataset combination above that?
4. The PTA free-spectrum fits use an independent-bin approximation and ignore bin correlations. How large is the bias, and is the PPTA UNCALIBRATED flag the right call?
5. DARK-GEARS xi comes out narrower than a published fit because growth uses a fixed primordial amplitude and a compressed CMB likelihood. Is it better to drop that row or keep it as a labelled approximation?
6. Is the song-plus-time-reversal focus test (3D surround, shuffled, detuned and phase-scrambled controls) meaningful for a linear low-amplitude model, or is the zero-survivor result trivial by construction?
7. The bench sensitivity inputs (leak drift 1e-3, room noise −59 dB, repeatability 1–3%) are assumed. Which of them would a reviewer measure first?
8. The mirror-matter counting, wheel-ratio and ghost-pass entries mix our derivations with quoted numbers. Are the "OUR DERIVATION" flags enough, or should those rows come out of the atlas?
9. Idea-level: is there a published, tested route by which a cyclic or brane-collision model produces a signal in nanohertz pulsar timing that differs from merging black holes, beyond the spectra tried in PUMP-ECHO?
10. Idea-level: which of the nanohertz polarization tests (NANOGrav transverse-mode search, doi:10.3847/2041-8213/ad2a51) could constrain the "two sides with rings" geometry from the Dec 5 sketch, if at all?
11. Authorship and disclosure: the credit line and AI-use statement are placed in the paper and file headers. Is that adequate for the intended journal?

---

## 5. Corrections to earlier text (flagged, not silently changed)

- **`WHEEL-PORTAL-SKETCH-NOTE.md`, Addendum 3.** The sentence crediting dark matter on a parallel or folded brane to "Arkani-Hamed, Dimopoulos, Dvali & March-Russell, 1999" is not supported. The paper under that author list (PRD 65, 024032, doi:10.1103/PhysRevD.65.024032) is "Neutrino masses from large extra dimensions". Use Berezhiani et al. and Foot (section 1, H8) for mirror and hidden-sector dark matter, and Randall–Sundrum or Dvali–Gabadadze–Porrati for branes and bulk gravity.
- **`RULED-OUT-*.md`, DARK-GEARS row.** It attributes the published interacting-dark-energy numbers (−0.116 +0.060/−0.050, and a 95% lower bound −0.254) to "Li et al. 2025 (arXiv:2503.23225)". That arXiv number is Silva et al., "New constraints on interacting dark energy from DESI DR2 BAO observations" (PRD 111, 123511), and the quoted numbers were not found in its text. The citation is unresolved. Do not cite those numbers until the source is located.
- **Perseus note.** Chandra's release wording "below middle C" is loose. The B-flat is the one above middle C, which `LATE-MODULES-H-*.md` already notes.
- **Planck split.** Joseph's 85/15 and the "about 3 times as massive" figure compare with Planck's 5.36 : 1 (hidden-matter fraction 0.843). The hidden part is about 5.4 times the ordinary part, not 3 times.
- **NANOGrav polarization precedent.** The relevant published search is the NANOGrav 15-year transverse-polarization paper (ApJL 964, L14, 2024, doi:10.3847/2041-8213/ad2a51): HD correlations are the best fit and there is no significant evidence for scalar-transverse correlations (Bayes factors about 2 for HD over ST).

---

## 6. Scope of this note

This note covers only ideas and results that can be stated with public sources: each idea is a hypothesis, each test is described with its published comparison, and nothing here is a claim of new physics. Ideas that were not tied to a test or a public source are not included.

---

## 7. Where things are

This note is part of the `companion/` folder of the vbench repository.

- Song method and write-up: `PUBLIC-METHOD.md`, `PUBLIC-WRITEUP.md` (this folder) and `../music/MUSICAL-EQUATION.md`.
- Hidden-force atlas draft: `hidden-force-atlas/` (the figure `HIDDEN-FORCE-ATLAS.png` and the write-up draft).
- Lists of no-hit results and look-elsewhere counts: `RULED-OUT.md`, `LOOK-ELSEWHERE.md`.
- Sketch note with Addendums 1 to 6: `WHEEL-PORTAL-SKETCH-NOTE.md`.
- Per-track and per-item guides (what, why, how, tests, side stories): `../music/SONG-GUIDE.md` and `STORY-GUIDE.md`.
- Some other working files named in the text (twin result tables, ranking and bench-plan lists, the citation check log) are not part of this companion.

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).

> Update (Dec 5, 2026): Addendum 3 in WHEEL-PORTAL-SKETCH-NOTE.md now cites the correct paper for dark matter on parallel folds, "Manyfold universe", Arkani-Hamed, Dimopoulos, Dvali & Kaloper, JHEP 12 (2000) 010, arXiv:hep-ph/9911386 (abstract verified).
