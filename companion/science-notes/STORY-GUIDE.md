# Story guide: the science notes, the atlas and the sketch, with the side stories

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)

Status: DRAFT for a reviewer. Written Dec 5, 2026. Companion to `../README.md` and to `../music/SONG-GUIDE.md` (which does the same job for the tracks).

Each section says what the item is, why it was made, how, what the tests found (with the numbers), the side stories, the dead ends and the open hypotheses. Every idea is a HYPOTHESIS, every number is copied from a file or a source named here, and nothing is a claim of new physics.

---

## 1. Big picture

**One thread.** It starts with a piece of music made only from published natural frequencies (the "universal song"). To make that more than decoration, a test was written down first, before looking: a linear model of a time-reversed drive focused on a "dent", the whole space around the focus measured, and a residual search of the audio. Every check found nothing beyond ordinary physics, and the nothing was kept in the open as a result. That is the first half of the folder: `PUBLIC-WRITEUP.md` (what), `PUBLIC-METHOD.md` and `PUBLIC-METHOD-ADD-EQUATION.md` (how, pre-registered).

**Then the questions grew.** While the song was being built, Joseph kept asking "what if": a hidden or mirror family of forces, a universe that inhales and exhales, waves that arrive late, gravity linked to a hidden side, entanglement as a channel, spacetime as a lattice. For each one the assistant did the same three things: find the closest published precedent, find a public dataset or a calibrated digital twin that could test it, and write down the correction when the idea runs into established physics. The results are in `SCIENCE-NOTES-DEC4-5.md` (the 21 ideas, the tests, the limits, the open questions), `RULED-OUT.md` (every no-hit result) and `LOOK-ELSEWHERE.md` (how many chances to be fooled each module added).

**The map.** The published bounds the modules lean on were gathered on one page, the hidden-force atlas, with quoted numbers strictly apart from our own derived ones.

**The sketch.** On Dec 5 Joseph drew two sides (a bright, white side and our dark side) separated by a wavy surface, with paired water wheels dipping through it. That became `WHEEL-PORTAL-SKETCH-NOTE.md` and, over the day, eight addenda: rings as a giant atom, the "atom cross", mass ratio and cores, seeding and torsion snap-back with late waves, a hollow, breathing nucleus, a breathing ratio with a flare channel and energy recycling, the white side, and original and mirror charges with a held-up floor, a driven nuclear rhythm, a clock-drift test and a floor that rides the waves. Each is mapped to published precedents. None has a result.

**What a reader should take from it.** (1) The song and its tests are honest, replicable and null. (2) The ideas are tested where public data exist and are corrected where they conflict with known physics. (3) What is left open is listed as open, not hidden.

**Labels used everywhere.** HYPOTHESIS: an idea from Joseph with no supporting result. ANALOG: a lab system that mimics a piece of the maths. FRINGE: low prior, included because it is testable. CHOSEN: an input we picked, not a measured value. FM: from memory, unverified. DISPUTED: published and contested.

---

## 2. `PUBLIC-WRITEUP.md`: the plain-language account

- **What it is.** A public sonification and an open test protocol, explicitly "not a claim of a new scientific discovery". It lists the instruments with sources, the octave rule, the Fibonacci and golden-ratio voices, the negative arms, the forward-and-inverse structure and the current result.
- **Why it was made.** So a person with no context can understand the song and re-run the test.
- **How.** Published numbers moved by integer octaves (every ratio exact); a crab canon; Fibonacci integers as hertz (55, 89, 144, 233, 377, 610, 987, 1597); the golden ratio used as a tuner (lock to convergents 3/2, 5/3, 8/5, 13/8, ...) and as a most-irrational spacing (anti-lock); a negative copy by polarity invert, descending ladder and conjugate psi = -1/phi.
- **Tests and results.** Focal-surround n = 324,000, threshold z 7.05, 0 survivors; golden n = 270,000, z 7.03, 0 survivors; Fibonacci/negative z 6.95, 0 survivors; exact positive plus negative cancels (-275.65 dB in the buffer). A tuned time-reversal drive peaks at the intended point, which is Fink (1997) and Draeger and Fink (1997). Details per track are in `../music/SONG-GUIDE.md`.
- **Side stories.** The Crab pulsar is 29.947 Hz (ATNF v2.9.0), not the popular "29.6"; the Perseus note exists in two derivations about 1 percent apart; 55 Hz being A1 in equal temperament is declared a public coincidence; a Saturn voice was left empty rather than invent a note.
- **Dead ends.** A one-dimensional "shuffle" control that still focused (replaced by a 3D wave-vector shuffle).
- **Open.** Whether a zero-survivor result from a linear model is informative at all (open question 6 in the Dec 4-5 notes).

## 3. `PUBLIC-METHOD.md` and `PUBLIC-METHOD-ADD-EQUATION.md`: the pre-registered test

- **What it is.** The test written in enough detail to repeat it. The first file: the pre-registered focus (6, 0, 0) m in an R = 10 m frame, the 40-wave-vector model, the grid, the controls and the current results. The addendum (a new file, nothing overwritten): the frozen residual search and the inside/outside protocol.
- **Why.** A claim that can be made after looking is not a test. The thresholds, the controls and the one-look rule were fixed first.
- **How.** Grid spacing equals the measured focal spot (0.48 m); a 15 x 15 x 15 box (3,375 points); 8 or 16 time steps; look-elsewhere over grid points x times x conditions. Controls: a 10 K water-path detune (2.02 percent, from about 2,020 ppm/K, Bilaniuk and Wong 1993), phase scramble, 3D shuffle. Residual search: Hann-windowed rFFT, median noise floor, controls (silent, phase-shuffled, 15-cent detuned model, random lines), injection-recovery curve reported with any limit.
- **Results.** As in section 2. Plus: phase-scramble mean displacement 3.91 m and 3D shuffle 1.37 m (so the controls do destroy the focus); the one large excursion (forward plus inverse, 3.11 m in one phase step) did not survive correction.
- **Side story.** Each file ends with the same rule: report the number of survivors, including zero, and never upgrade a known linear effect into a discovery.
- **Open.** The "inside and outside" bench protocol was written for a physical rig that has not been built; only the model and the audio were tested.

## 4. `RULED-OUT.md`: every no-hit result

- **What it is.** About 48 module rows (plus an older-modules list) with: the limit actually reached, the confidence level, the data used, the best published limit and a comparison flag. "No row is a new or tighter physical limit", and none is.
- **Why.** So that nothing that failed is quietly dropped. A reviewer can see the whole list, not a hand-picked set.
- **How.** Each module is a public-data analysis or a calibrated twin. Hybrids (modules combined) are scored against their parent parts on BIC with look-elsewhere correction; blind injections are run inside the hybrids.
- **Results worth knowing.**
  - The "surprise combo" list is empty: no hybrid beats both of its parts after the BIC penalty and look-elsewhere correction (all p global = 1).
  - Dark-energy kernels that exclude zero locally ([0.02, 0.08], [0.0364, 0.153], [0.015, 0.09]) are disfavoured on BIC (+5.3 to +5.5) and a shifted/shuffled-history null gives p = 0.22.
  - Pulsar-timing fits (EPTA DR2, IPTA DR2, PPTA DR3) reproduce published spectra to within stated intervals except PPTA DR3, which is flagged UNCALIBRATED and used for no claim.
  - Mirror-sector counts: at T'/T = 1 no hidden massless gauge boson fits (each adds 1.14 to the extra-radiation number against limits of 0.13 to 0.30); an unscreened mirror plasma would be about 3,004 times the cluster-scattering bound.
  - Hybrid blind injections: for example the MINI-INFLATE x DENT-SEESAW drive recovered 1 of 6 injections (threshold too strict, reported as a pipeline failure), while the CLACKER weak-drive test recovered 13 of 13.
- **Side stories.** A first dark-energy row attributed published numbers to the wrong arXiv paper (flagged in the Dec 4-5 notes, section 5, and not to be cited until located). A lunar test passes injected periodicity (7 of 7) but its line detector false-flags 3 of 8 nulls.
- **Dead ends.** The BAO rewind did not recover its planted +50 percent sphere (z 1.8 at the true centre). Real-data legs that are only PENDING (GRACE-FO behind a login, BOSS reconstruction, NANOGrav pair correlations) are listed as pending.
- **Open leads (not evidence).** The low-ell cutoff in the cyclic/bounce test (dchi2 10.47, p global about 0.001 with an approximate likelihood; free-amplitude p 0.01) is "not evidence across 15,063 trials".
- **A last line worth quoting.** A Lean file checks only the bookkeeping invariants used here (trial counts never drop when hybrids are added, and so on). It proves nothing about the physics.

## 5. `LOOK-ELSEWHERE.md`: how many chances to be fooled

- **What it is.** One row per module family with its trial count, whether the count is a twin count or an estimate, and the local z needed for a 3-sigma global result.
- **Why.** A local 3-sigma hit among thousands of tries is expected. Each added module raises the bar.
- **How.** Sidak correction across all modules and grid cells, with the Gross-Vitells (2010) upcrossing treatment for scans. Total: **15,063 trials** (excluding an axion-like-particle family of 360,000 bins). Thresholds: local z 5.22 for 3-sigma global and 6.61 for 5-sigma global (5.79 and 7.07 with the axion-like family).
- **Results.** The best local hit in the run, a celestial line-up of quakes (local p 0.0042 over 42 trials), corrects to a global p of about 0.18. With 15,063 trials a local 4.5 sigma is needed for a 3-sigma global result.
- **Side story.** The count grew as modules were added (11,013 at one review, 13,794 at another, 15,063 now), yet the 5-sigma threshold barely moved (about 6.6), because it grows with the logarithm of the count.
- **Open.** Whether to estimate N0 from low-threshold simulations for every module instead of assuming it per row (open question 2 in the Dec 4-5 notes).

## 6. The hidden-force atlas (`hidden-force-atlas/`)

- **What it is.** A draft map of published exclusion limits for hidden-force couplings against range, with a figure, data tables, digitiser scripts and a write-up. It is "not complete" and "not a discovery".
- **Why.** The modules quote bounds from different fields on different axes (Yukawa alpha vs range, dark-photon epsilon vs mass, extra radiation, cluster scattering, direct detection). One page keeps them honest.
- **How.** Every row is QUOTED (a number in a source that was opened; V checked, S secondary, FM from memory) or DERIVED (our own calculation, never mixed with quoted bounds). 1,189 rows of curves were read off published figures by vector extraction (exact path vertices from the PDF; Eot-Wash, ALPS I, LZ) or colour-mask raster extraction (about 2.5 percent stated accuracy; MICROSCOPE, LLR, ALPS II), each with a calibration check against a number in the paper's own text.
- **Calibration checks (all passed).** Eot-Wash 2020 crosses alpha = 1 at 38.6 um (text 38.6); the 2007 curve at 55.6 um (text 56); MICROSCOPE plateau 1.06e-11 against the abstract's "< 1e-11"; ALPS II minimum 2.01e-7 against Table IV's 2.0e-7; ALPS I floor 2.911e-7 against 2.905e-7 converted; LZ minimum 2.18e-48 at 40 GeV against 2.2e-48.
- **The digital twin of ALPS I.** Inputs from the paper only, no fitted parameter: floor ratio 0.998 to the digitised curve, shape within [0.975, 1.046] over 0.105 to 0.66 meV, not reproduced above about 0.7 meV where the published limit combines several data sets. An earlier "about 2e-7" reference was unsourced and withdrawn.
- **Side stories.** A full mirror copy reproduces the published 6.14 x^4 and x < 0.64 for Delta N < 1. The Cassini deflection bound was converted by us into an alpha limit (8.7e-6), marked as our conversion.
- **Gaps (stated, not hidden).** The MICROSCOPE 2022 final-data curve, a universal-alpha LLR curve, the ALPS II prospects line and MAGIS-100/AION curves are missing; the MICROSCOPE curve is the 2018 first-results curve.
- **Open.** Whether the derived rows (mirror counts, wheel ratio, ghost-pass) should come out of the atlas altogether (open question 8).

## 7. `WHEEL-PORTAL-SKETCH-NOTE.md`: the sketch and its eight addenda

All labelled HYPOTHESIS. The sketch shows a white-light side above and "our side" below, a wavy surface labelled spacetime between them, paired bucket water wheels dipping through it, and the note "they run cross perpendicular like waves thru rings".

- **The base note.** Mapped to Randall and Sundrum (1999) for the separating brane, Holdom (1986) kinetic mixing for the touching wheels, and the plus/cross polarizations of gravitational waves for "perpendicular, like waves through rings". Test hooks: hidden-photon coupling limits (in the atlas) and extra polarizations beyond plus and cross (PTA and ground detectors).
- **Addendum 1, rings as a giant atom.** Rings as electrons with three or more states, a nucleus in the middle, energy from the larger side boosting ours. Precedents: Randall-Sundrum, the ekpyrotic model (Khoury, Ovrut, Steinhardt and Turok 2001). **Correction kept in the text:** the nearest real three-state analogue is the three neutrino flavours; an electron and a positron are particle and antiparticle, and a neutron is three quarks, not an electron state.
- **Addendum 2, the atom cross.** The centre point between the sides may hold a unique, possibly gravity-related, cosmic nucleus; each side may also have its own large core. Precedent: gravity propagating through the bulk; the observational hook is the PTA background (NANOGrav 15-year).
- **Addendum 3, mass ratio, cores, inflate and deflate.** The Planck split (Omega_c h^2 = 0.120, Omega_b h^2 = 0.0224, ratio about 5.4, not 3) read as hidden side to our side; mirror and shadow matter (Berezhiani; Foot); the cyclic model (Steinhardt and Turok 2002). **Correction kept in the text:** an earlier attribution of dark matter on a parallel brane to a 1999 Arkani-Hamed, Dimopoulos, Dvali and March-Russell paper was wrong (that paper is about neutrino masses); the right paper is "Manyfold universe" (arXiv:hep-ph/9911386, JHEP 12 (2000) 010).
- **Addendum 4, seeding, torsion snap-back, late waves, a lopsided nucleus.** Inflation drives energy into our side and flattens the waves, which explains a quiet start; stretched space builds torsion and snaps back into the central nucleus; the wheels' buckets re-release it as late waves; the nucleus is amorphous and bulges toward the stronger side. Precedents: Guth 1981; Poplawski 2010 (Einstein-Cartan bounce); reheating (Kofman, Linde and Starobinsky 1994); BICEP/Keck r < 0.036; a negative-time photon experiment (arXiv:2409.03680, no backward signalling). The note itself says the DOIs and arXiv ids still need verification before publication. In this pass the journal records for Guth, Kofman et al. and Poplawski were found on Crossref. The arXiv id for the negative-time photon paper and the BICEP/Keck r < 0.036 figure were not confirmed (the lookups returned nothing usable), so they remain unverified.
- **Addendum 5, a hollow, breathing nucleus.** See the side story below.
- **Addendum 6, breathing ratio, flare channel, energy recycling.** The 5.36 ratio may rise and fall; rapid negative inflation on the hidden side might feed gamma-ray flares; lost energy would be taken up by the gravity nucleus ("cosmic atom reuse cycling"). See the side story below. A sky-averaged swing of 2 to 12 times is ruled out by the agreement of Planck 2018 and cluster gas fractions.
- **Addendum 7, the white side.** Rounding residuals and negatives feed the white side; "two negatives make a positive"; inverse nucleosynthesis; a white-side breakdown table checked against N_eff, BBN, T'/T, the Bullet Cluster and Mantz 2014; ER=EPR for the gravity nucleus; a fractal-coastline white side against our homogeneity scale. See the side story below.
- **Addendum 8, original and mirror charges, a held-up floor, a driven rhythm, a clock-drift test, and a floor that rides the waves.** White-side forces as the originals ("pure" plus and minus), our charges as their mirror images ("anti-positive / anti-negative"), with white-side negatives the stronger force; a ground-state atom spends no energy, but the floor may be held up by an entanglement link or tunnel and may ride the universe's waves; a time-crystal-like rhythm inside the nucleus, driven from the white side. See the side story below.
- **Test hooks across the addenda.** Cosmic expansion history (energy inflow), PTA anisotropy and a spectrum feature beyond the SMBH-binary power law, CMB hemispherical asymmetry, the tensor-to-scalar ratio, sterile-neutrino searches, a species-dependent drift of atomic clocks if the entanglement link or tunnel wobbled, and a common-mode periodic modulation of clock frequencies matching the sky-uniform signal proposed in Addendum 5.
- **What was tested.** Only the spectral-shape fits to the NANOGrav free spectrum (PUMP-ECHO, section 8) and the Planck ratio check (WHEEL-RATIO). No addendum has a direct test.
- **Open.** Whether any of the Addendum 2 to 5 geometry could be constrained by the NANOGrav transverse-polarization search, if at all (open question 10).

### Side story: Addendum 5, the hollow, breathing nucleus

- **The idea (Dec 5, 1:00 PM PT).** "The unique nucleus may be hollowed or a fluctuating hollow space that shrinks and expands."
- **Which nucleus, stated explicitly.** Joseph clarified: "the gravity one between the light dark". It is the gravity nucleus at the atom cross, the single point between the bright (white) side and our dark side. It is **not** the per-side cores of Addenda 2 and 3. Those remain a separate, speculative item. The hollow, breathing property is proposed only for the nucleus in the middle.
- **Why the idea is natural.** It follows from Addendum 4: if stretching builds torsion that snaps back into the nucleus, a nucleus that is not solid could store and release it by filling and emptying.
- **Precedents (checked against Crossref on Dec 5, 2026).** A hollow centre: Mutschler et al., Nature Physics 13, 152-156 (2017), doi:10.1038/nphys3916, a measured central proton-density depression (a "bubble") in 34Si, a depletion rather than an empty hole. A breathing motion: the isoscalar giant monopole resonance, the nuclear "breathing" mode; review by Garg and Colo, Progress in Particle and Nuclear Physics 101, 55-95 (2018), doi:10.1016/j.ppnp.2018.03.001. Both are ordinary atomic nuclei. The match is in shape and motion only, not in scale or cause.
- **Test hook.** A sky-uniform periodic modulation of late waves in the pulsar-timing band (one central source) as opposed to the direction-dependent pattern of a black-hole binary. The nearest published analysis is the NANOGrav 15-year individual-source search (ApJL 951, L50, doi:10.3847/2041-8213/ace18a), which found no compelling individual source; whether a sky-uniform modulation was tested there was not checked. In polarization language a "breathing" pattern is the scalar-transverse mode, for which the 15-year polarization search found no significant evidence. No period or amplitude is predicted, so any search is a scan that needs the look-elsewhere correction.
- **Dead end avoided.** The precedents are not presented as support for a cosmic hollow nucleus.
- **Status.** HYPOTHESIS. No test has been run for Addendum 5.

### Side story: the ratio of about 5.3 and the Sun's five-minute oscillation (COINCIDENCE TEST)

- **The idea (Dec 5, 1:08 PM PT).** Joseph's guess is that the hidden side is about 5 to 5.5 times our side, "maybe 5.32 ish", and that this may link to the Sun's oscillation "in the 5s".
- **The number.** Checked against Planck 2018 results VI (arXiv:1807.06209): Omega_c h^2 = 0.1200 +/- 0.0012, Omega_b h^2 = 0.02237 +/- 0.00015, ratio 5.364 +/- 0.065. 5.32 is 0.7 sigma below that; 5.0 is 5.6 sigma below; 5.5 is 2.1 sigma above. This is dark to ordinary matter. Reading it as hidden to our side is the sketch's hypothesis.
- **The solar link.** The solar five-minute oscillation is a frequency, about 3.1 mHz. The ratio is a pure number. They are in different units. Writing the period in minutes gives 322.6 s = 5.38 min (5.26 to 5.40 across three instruments). In seconds it is 322.6 and in hours 0.0896. The "5" belongs to the choice of unit.
- **Chance level.** About 4.1 percent per unit for a number to land in 5 to 5.5 if it is log-uniform, about 19 percent if five common units are allowed. No mechanism connects them. Labelled a coincidence test, not evidence.
- **Plan.** Joseph plans more addenda for a later publication.

### Side story: Addendum 6, a breathing ratio, a flare channel, and energy recycling

- **The idea (Dec 5, 1:16 PM PT).** "That 5.36 times larger may increase and decrease like the waves and atom rings wheels." Because the gravity nucleus sits mostly on the hidden side, that side is more powerful, and the nucleus may be lopsided and hollow at times, the hidden side "could rapid negative inflate," enlarging the 5.36 ratio by maybe 2, 3, 4, 8 or 12, and also decreasing it. This "could also account for the gamma bursts from black holes especially the big center ones." "The burst is the build up from the rapid negative inflation forcing thru," with "a super massive amount of energy" lost into our side and "probably grabbed by the gravity nucleus. Almost like cosmic atom reuse cycling." He also noted that 5.32 is 0.04 below 5.36 (the 0.7 sigma already stated).
- **Which nucleus.** The same gravity nucleus at the atom cross as in Addendum 5, between the bright side and our dark side, not the per-side cores.
- **Constraint, from published numbers (not a new limit of our own).** Planck 2018 VI (CMB, z about 1090): Omega_c h^2 = 0.1200 +/- 0.0012, Omega_b h^2 = 0.02237 +/- 0.00015, ratio 5.364 +/- 0.065, Omega_b / Omega_m = 0.156. Mantz et al., MNRAS 440, 2077 (2014), doi:10.1093/mnras/stu368, from five relaxed clusters at z < 0.16: h^{3/2} Omega_b / Omega_m = 0.089 +/- 0.012, and with a local Hubble prior Omega_b / Omega_m = 0.14 +/- 0.02, consistent with Planck at 1 sigma. BBN prior used there, from Cooke et al., ApJ 781, 31 (2014), doi:10.1088/0004-637X/781/1/31: Omega_b h^2 = 0.02202 +/- 0.00045, in agreement with Planck's 0.02237 +/- 0.00015 (this checks the baryon density, not the dark-to-baryon ratio). A persistent sky-averaged factor-of-2 change would move Omega_b / Omega_m from about 0.16 to about 0.085, outside 0.14 +/- 0.02; factors 3, 4, 8 and 12 move it further. Sky-averaged, slowly varying swings of 2 to 12 times are therefore ruled out. Fast or local oscillations that average out can still survive. No joint likelihood was run, so a numerical bound on the residual amplitude is a proposed test, not a derived limit.
- **Gamma bursts, with a correction.** Long GRBs come from massive-star collapse (Woosley and Bloom, ARAA 44, 507, 2006, doi:10.1146/annurev.astro.43.072103.150558). Short GRBs come from neutron-star mergers, confirmed by GW170817 / GRB 170817A (Abbott et al., ApJL 848, L13, 2017, doi:10.3847/2041-8213/aa920c). An extra channel could hide in supermassive-black-hole flares and jets, and in the Fermi bubbles (Su, Slatyer and Finkbeiner, ApJ 724, 1044, 2010, doi:10.1088/0004-637X/724/2/1044). Test hook: a flare excess from galactic-centre supermassive black holes not explained by accretion. No rate is assumed, and no test of this hook has been run.
- **Precedents, not confirmation.** Interacting dark-energy and dark-matter models (Wang, Abdalla, Atrio-Barandela and Pavon, Rep. Prog. Phys. 79, 096901, 2016, doi:10.1088/0034-4885/79/9/096901). Penrose's conformal cyclic cosmology (AIP Conf. Proc., pp. 233-243, 2012, doi:10.1063/1.4727997); a search for the predicted CMB rings is already a null in this folder (p global 0.987).
- **Status.** HYPOTHESIS. The factors 2, 3, 4, 8 and 12 are suggested examples, not measurements.


### Side story: Addendum 7, the white side, its size, its energy and its shape

All HYPOTHESIS. Numbers marked [computed] were calculated for this guide from the quoted inputs; [code] numbers come from the song code and the mp3 files.

- **The budget, corrected.** Planck 2018 (doi:10.1051/0004-6361/201833910): ordinary matter about 4.9%, dark matter about 26.4% (earlier rounded to 26.5%), dark energy about 68.5%. Dark matter plus dark energy is the **dark family**, about 95% (94.9%), against ordinary matter at 4.9%. It is not "95% dark matter". No earlier public sentence had said that.
- **Rounding, fractions and negatives [code].** 25 voices miss the nearest piano note by a mean of 30.0 cents (rms 33.4, max 48.6; 15 positive, +393.3 cents; 10 negative, -356.9; net +36.4). The Fibonacci conjugate arm shrinks from -0.414 to 0.0005 cents. 52.9% of the BAO residual slice is negative. They have no conversion to energy density, so they give the idea inputs, not a prediction.
- **Two negatives make a positive [computed].** Adding magnitudes instead of signed values gives 20.6 times the signed net for the ET residuals and 3.6 times for the voice polarities. The only size Planck allows for a gravitating white side is a ceiling: at most 5.36 times our ordinary matter.
- **Inverse nucleosynthesis.** Reverse fusion and fission absorb energy (photodisintegration of iron costs about 124.4 MeV, Bethe 1990). The cap is 8.79 MeV per nucleon, 0.94% of rest-mass energy, at most about 0.25% of the total if the white side is 26.4%, against 68.5% dark energy. So it cannot power the whole dark family; a small exchange term is not excluded. Negative energy and the Dirac sea are history only; energy must balance between sectors.
- **White-side breakdown (percent of total as seen from our side).**

| Version | Fractions | N_eff (2.99 +/- 0.17) | BBN and T'/T | Bullet sigma/m | Mantz 2014 | Verdict |
|---|---|---|---|---|---|---|
| 1. Mirror swap | ours: ordinary 4.9, dark matter 26.4; white: ordinary 26.4 (5.36x), "dark" 4.9; dark energy 68.5 shared | exact copy at T'/T = 1: Delta N_eff 6.14 (BBN), about 7.4 (CMB) | needs x below 0.7 (BBN), about 0.44 (Planck N_eff), 0.30 (CMB + LSS) | hard-sphere atoms about 5.3e7 cm2/g against < 1.25 (68%) and < 0.47 (95%) | 0.157 vs 0.161 +/- 0.022: passes | ruled out at T'/T = 1; cold version strained |
| 2. Asymmetric mirror (beta 1 to 5) | white ordinary 4.9 to 24.6; remaining cold dark matter 21.5 to 1.8; dark energy 68.5 | Delta N_eff 6.14 x^4 (BBN), 7.45 x^4 (CMB): 0.05 and 0.06 at x = 0.3 | passes below x about 0.3 | strained for beta of several | passes | passes four, strained on the Bullet Cluster |
| 3. Larger white side, two negatives make a positive | not derivable; ceiling 26.4 | n/a | n/a | n/a | n/a | no prediction as stated |
| 4. Inverse nucleosynthesis | at most 0.25% of total | would show in N_eff and helium if dumped before BBN | n/a | n/a | n/a | ruled out as the whole energy source; a small exchange term is not excluded |

- **ER = EPR.** Maldacena and Susskind (2013, doi:10.1002/prop.201300020, arXiv:1306.0533): entangled black holes are joined by an Einstein-Rosen bridge. The gravity nucleus linked to two or more cores is an extension of that idea; no observable is known, and no signal can pass. What would count: a correlation between signals that should be causally independent, after counting every comparison.
- **Coastline against homogeneity.** Mandelbrot 1967 (Science 156, 636). Scrimgeour et al. 2012 (MNRAS 425, 116): our galaxy distribution reaches fractal dimension 3 (within 1%) above 71 +/- 8, 70 +/- 5, 81 +/- 5 and 75 +/- 4 h^-1 Mpc in four redshift slices, and a dimension below 2.97 is excluded from about 80 to 300 h^-1 Mpc at 99.99%. The 70 to 100 in the request is 70 to 81 in the paper. The white side would stay rough at all scales; if its matter gravitates, the measured matter distribution already limits that.
- **Illustration.** `../figures/illustration-interlocking-sides.png` (labelled illustration, HYPOTHESIS): interlocking halves with the gravity nucleus at the centre and three entanglement strands to the cores.
- **Status.** HYPOTHESIS. Only arithmetic and published-limit checks were done.


### Side story: Addendum 8, original and mirror charges, a held-up floor, a driven rhythm, a clock test, and a floor that rides the waves

All HYPOTHESIS. DOIs that could be checked were checked against Crossref on Dec 5, 2026. Three older papers have no Crossref DOI (Lüders 1954; Pauli 1955 original; Casimir 1948) and are cited by journal or book only.

- **Original and mirror charges.** White-side forces are the originals ("pure" plus and minus); our charges are their mirror images ("anti-positive / anti-negative"); white-side negatives are the stronger force. Precedents: the CPT theorem (Lüders 1954, no DOI; Pauli 1955, no original DOI) and the mirror-matter discussion already in Addendum 7. CPT is a symmetry of the laws, not a ranking of two sides, and it does not make white-side negatives the stronger force.
- **Atoms don't run dry.** Correction, stated kindly: a ground-state atom spends no energy; the quantum floor is why. Joseph's sharpened version: the atom sits at its lowest, but not THE lowest, a floor held up by an entanglement link or tunnel to the gravity nucleus and the white side. Precedents that the surroundings can set a floor, not proof of that link: Coleman 1977, Phys. Rev. D 15, 2929–2936, doi:10.1103/PhysRevD.15.2929 (false vacuum); Lamb and Retherford 1947, Phys. Rev. 72, 241–243, doi:10.1103/PhysRev.72.241; Casimir 1948 (no DOI) and the Lamoreaux 1997 measurement, Phys. Rev. Lett. 78, 5–8, doi:10.1103/PhysRevLett.78.5.
- **A driven, time-crystal-like rhythm inside the nucleus.** Precedents: Wilczek 2012, Phys. Rev. Lett. 109, 160401, doi:10.1103/PhysRevLett.109.160401; the Watanabe and Oshikawa 2015 no-go for a ground-state time crystal, Phys. Rev. Lett. 114, 251603, doi:10.1103/PhysRevLett.114.251603; Zhang et al. 2017, Nature 543, 217–220, doi:10.1038/nature21413, and Choi et al. 2017, Nature 543, 221–225, doi:10.1038/nature21426, both driven discrete time crystals with no free energy. A driven rhythm is not ruled out by the no-go; there is still no observation of a time crystal inside a nucleus.
- **Test, if the link wobbled.** Clocks of different species would drift against each other. Rosenband et al. 2008, Science 319, 1808–1812, doi:10.1126/science.1154622: ν_Al+/ν_Hg+ = 1.052871833148990438(55), fractional uncertainty 5.2 × 10^{-17}, α̇/α = (−1.6 ± 2.3) × 10^{-17} per year. Derevianko and Pospelov 2014, Nature Physics 10, 933–936, doi:10.1038/nphys3137, is a method paper, not a numerical exclusion. Wcisło et al. 2018, Sci. Adv. 4, eaau4869, doi:10.1126/sciadv.aau4869: |δα/α| < 1.6 × 10^{-16} (95% CL) for a defect size d = 10,000 km, almost two orders of magnitude better than their previous best (approaching three orders at d = 900 km); no signal consistent with a dark-matter coupling. BACON Collaboration 2021, Nature 591, 564–569, doi:10.1038/s41586-021-03253-4: frequency ratios at fractional uncertainties at or below 8 × 10^{-18}, and improved constraints on ultralight bosonic dark-matter couplings (the mass-dependent bounds are in that paper's Fig. 4; a single number was not copied from the figure). These limits constrain a wobble; they do not test the link.
- **"The floor rides the waves."** Like the breathing nucleus of Addendum 5, the atom is not at its lowest point all the time: it rises and sinks with the universe's waves, so we only ever see the perceived floor or floors, and cannot see into the dips or over the humps. Precedents, not confirmation: zero-point motion from the uncertainty principle (Heisenberg 1927, Z. Phys. 43, 172–198, doi:10.1007/BF01397280); gravitational redshift of clocks at 33 cm (Chou et al. 2010, Science 329, 1630–1633, doi:10.1126/science.1192720, shift (4.1 ± 1.6) × 10^{-17}) and at the millimetre scale within one atomic sample (Bothwell et al. 2022, Nature 602, 420–424, doi:10.1038/s41586-021-04349-7, predicted gradient −1.09 × 10^{-19} mm^{-1}, reported −9.8(2.3) × 10^{-20} mm^{-1}, comparison uncertainty 7.6 × 10^{-21}); clocks as gravitational-wave detectors (Kolkowitz et al. 2016, Phys. Rev. D 94, 124043, doi:10.1103/PhysRevD.94.124043, a design paper for a differential two-satellite comparison, not a detection); and that only energy differences are measurable, while absolute vacuum energy couples only to gravity (Weinberg 1989, Rev. Mod. Phys. 61, 1–23, doi:10.1103/RevModPhys.61.1). Test hook: a common-mode periodic modulation of clock frequencies, matching the sky-uniform periodic signal proposed in Addendum 5. No test of this hook has been run.
- **Status.** HYPOTHESIS. Only published-limit checks were quoted. Public wording uses "entanglement link" or "tunnel".



## 8. `SCIENCE-NOTES-DEC4-5.md`: the 21 ideas, the tests, the limits

- **What it is.** The collection of what came out of the Dec 4 afternoon and evening and the overnight runs into Dec 5. Section 1: 21 ideas (H1 to H21), each with a precedent and a test hook. Section 2: tests actually run. Section 3: rule-outs against published limits. Section 4: 11 open questions. Section 5: corrections. Sections 6 and 7: scope and where things are.
- **Why.** It is the one place where the ideas, the tests and the corrections are side by side, so a reviewer can follow an idea to its test and see where it failed or conflicts with known physics.
- **How.** Every number is copied from a named output file. Twins validate design and sensitivity, not new physics. "Survivors" means above the global 5-sigma threshold after look-elsewhere correction.
- **The ideas in one line each.** H1 the universal song; H2 forward, backward and negative; H3 the golden ratio as a tuner; H4 measure around the focus; H5 the dent as a space bend you widen and see-saw; H6 a cancelled still point as a zero reference; H7 leftovers and rounding as a signal channel; H8 a hidden or mirror family of forces; H9 black holes as pumps and cycles; H10 late primordial waves; H11 dark energy and dark matter as gears; H12 the graviton as a link; H13 entanglement and "time messages"; H14 spacetime foam and a reverse prism; H15 the Moon and tides; H16 a spinning rig and the old gyroscope claim; H17 big and small galaxies and the cosmic web; H18 a cubic-lattice spacetime; H19 time crystals; H20 cosmic rays; H21 the wheel-portal sketch.
- **Corrections inside it (kept visible).** A sound plus its exact invert cancels by linearity (not an effect). A lab-scale see-saw radiates gravitational waves 15 to 20 orders of magnitude below LIGO's reach. Entanglement cannot carry a message (no-signaling; Hensen 2015 loophole-free Bell test). A symmetric mirror sector cannot supply the dark-matter amount at the temperature ratio the early universe allows. The gyroscope weight-loss claim was not reproduced (Faller 1990). A time crystal inside a nucleus has no observation behind it. "Outran spacetime" is ordinary cosmology, not a local speed violation. Joseph's "about 3 times as massive" compares with Planck's 5.36 to 1.
- **Notable numbers.** Residual search: 661,500 trials, threshold 7.1502, 4,123 flags all explained, 8/8 injections recovered. Replication: nothing new; sensitivity about -125 dBFS. Twins: for example a dark-port minimum detectable epsilon of 0.000353. Calibration anchors: the ALPS I twin at 0.998; the NANOGrav 15-year free fit log10 A = -14.151, gamma 3.12, inside the published 90 percent intervals. Limits against published: our quantum-gravity photon-dispersion bound is about 50 times weaker than the published one; the cubic-lattice bound is consistent with, not tighter than, Beane et al.
- **Pipeline failures reported as failures.** The lunar line detector false-flags 3 of 8 nulls; the DENT-SEESAW hybrid recovered 1 of 6; an early permutation test was void; the first ring-condensate twin missed the published frequency ratio by 35 percent before a sound-speed fix.
- **Side stories.** Joseph found time reflection of light in news coverage on Dec 4 (about 4:29 PM PT), which led to Bacot et al. 2016 and Moussa et al. 2023 as H2's precedent. The Perseus pitch (475.70 Hz at +57 octaves) is good to about a semitone because the source says "about" twice.
- **Open questions.** The 11 listed in section 4 of that file: calibrate-first scoring, the look-elsewhere method, the ALPS I twin above 0.7 meV, PTA bin correlations, the DARK-GEARS approximation, whether the song focus test is trivial, which bench inputs to measure first, the mirror rows, a cyclic-model signal in nanohertz timing, polarization constraints on the two-sides geometry, and the authorship statement.

## 9. `../posts/X-POST-DRAFT.txt`: the draft post

- **What it is.** Two short posts and an attachment note. It has **not** been posted and goes out only when Joseph presses Post.
- **Why.** To invite a reviewer to listen and to say, in public, that the result is a null.
- **Text.** Post 1 (248 characters): "A public sonification: published frequencies, played as music, with a pre-registered focus test. After look-elsewhere correction we have no survivors in the pre-registered focus test. That is not a breakthrough. Listen: PUBLIC-COMPOSE-EQUATION.mp3." Post 2 points to the forward and inverse tracks, the musical equation and the note pool, recommends headphones and says "No new-physics claim." The attachment is `PUBLIC-COMPOSE-EQUATION.mp3`; a 1080 x 1080 video version exists but is not in this folder.
- **Wording.** Joseph approved, at 1:19 PM PT, replacing "no hidden-sector survivors" with "no survivors in the pre-registered focus test," because the song tests are not a search for a hidden force (`PUBLIC-METHOD.md`). The hidden-sector bounds stay in the atlas and the modules. The draft has been updated in this folder and has not been posted.


## 10. Noise, leftovers and honesty

A plain list of every noise floor, leftover, near-miss, withdrawn result, miss, control that could not be told apart, small-sample caveat and unverified citation in this folder. The song-and-dent items also appear, with the same numbers, in `../music/SONG-GUIDE.md`. Nothing in this list is a detection.

### Noise floors

- Quantization, 16-bit: budget rms about 8.6e-6 of full scale (LSB / sqrt(6)) at a peak of -3 dBFS. Measured compose residual rms 8.808883434393506e-06 against mix rms 0.08496232577808426 (about 80 dB down).
- Float64 numerical rounding, far below quantization. Exact invert cancellation: -275.65 dB in the audio buffer, -632.09 dB on the focus grid.
- Sampling 44,100 Hz (Moon track 22.05 kHz). Thermal / Johnson and room noise were not added to the digital files (thermal is listed only for a future lab readout).
- Hann-window leakage, folded into the independent-bin count (n/4) and the injection-recovery curve.
- Look-elsewhere, song tests: z 7.0515 / 324,000 trials; 7.0261 / 270,000; 6.9545 / 162,000; residual search 7.1502 / 661,500. Whole-run table: 15,063 trials (plus a separate 360,000-bin axion-like family), local z 5.22 for 3-sigma global and 6.61 for 5-sigma global (5.79 and 7.07 with that family).
- Field-model background mean intensity at 8 m: 43.226907.
- Replication-B public upper limits: full-length recovery of a steady sine at about 0.064 sigma (about -125 dBFS peak) in about 75 to 88 percent of cases; block-level 0.29 to 0.54 sigma (-106 to -112 dBFS).
- Bench-twin assumed inputs: leak drift 1e-3, room noise -59 dB, repeatability 1 to 3 percent. Twin minimum-detectable values could move by about 3 times either way. Home-rig limits sit 2 to 23 orders of magnitude short of existing bounds for several of the what-ifs.
- Atlas calibration floors, for comparison, not as new limits: ALPS I twin 2.905e-07 against a digitised 2.911e-7 (ratio 0.998; shape within [0.975, 1.046] over 0.105 to 0.66 meV; not reproduced above about 0.7 meV). Eot-Wash 2020 crosses alpha = 1 at 38.6 um (text 38.6). LZ minimum 2.18e-48 at 40 GeV against 2.2e-48.

### Leftovers and near-miss candidates, and their fate

- Residual line search: 4,123 flags, all explained as a Gaussian threshold on exponential periodogram bins plus 16-bit rounding; dither re-test; full-mix residual clean. Injections recovered 8 of 8 at SNR 0.25 to 8.
- Odd-feature finder: 5 flags, 0 unexplained.
- Replication B: 0 new candidates. Two sample-entropy cells failed confirmation (p = 0.18, 0.08). An earlier "-596 dB" label could not be reproduced in 0 of 288 formula combinations.
- Forward plus inverse excursion: max displacement 3.1108 m, annular fraction 0.125, z = -1.119, did not survive the threshold 7.0515.
- The 72 Hz exact cancellation was kept as a deliberate still-point stem.
- Local dark-energy kernel intervals that exclude zero ([0.02, 0.08], [0.0364, 0.153], [0.015, 0.09]) are disfavoured on BIC (dBIC +5.3 to +5.5); a shifted or shuffled-history null gives p = 0.22. Not evidence after look-elsewhere correction.
- BOUNCE low-ell cutoff: dchi2 10.47, p global about 0.001 with an approximate likelihood; free-amplitude p 0.01. "Not evidence across 15,063 trials."
- Celestial line-up of quakes: best local p 0.0042 over 42 trials, global about 0.18.
- WAVE-RIDE photon periodicity: p global 0.040 (50-500 Hz) and 0.080 (100-500 Hz).
- Surprise-combo list: empty. No hybrid beats both of its parts after the BIC penalty and look-elsewhere correction (all p global = 1).
- WHEEL-RATIO: an 85/15 split is 4.7 sigma from Planck's 5.36 +/- 0.06; a 3:1 split is 37 sigma away. That is a comparison with Planck, not a new measurement.

### Withdrawn artefacts and pipeline failures

- Dent-region cup fit r1: a drive depth of z about -29 was an artefact of residual-weighted resampling and was withdrawn. r2, the fair test, has 0 survivors; dent-wide z = -0.9496, r^2 = 0.000295.
- A circular "outside" proxy was voided and replaced (0 flags).
- A one-dimensional shuffle that still focused was replaced by a 3D wave-vector shuffle.
- A truncating 16-bit quantizer was replaced by rounding with dither.
- A first droplet test used the wrong template and was withdrawn.
- An early permutation version of SPLIT-TIMING was void (p-floor above threshold).
- The first ring-condensate twin missed the published frequency ratio by 35 percent before a sound-speed fix; the later twin matches the Mathieu formula to 1.0000.
- MOON-SONG line detector: the first rule failed on 6 of 8 nulls; the replacement still false-flags 3 of 8, so no line claims are made.
- DENT-SEESAW hybrid blind test recovered only 1 of 6 injections (threshold too strict), reported as a pipeline failure.
- PPTA DR3 is flagged UNCALIBRATED (fixed-slope about 1.5 sigma off; 60-bin fit fails) and is used for no claim.
- A DARK-GEARS citation of published interacting-dark-energy numbers was attributed to the wrong paper and is unresolved; those numbers are not to be cited until the source is found.
- Addendum 3 first cited the wrong 1999 paper for dark matter on a parallel brane; the corrected citation is "Manyfold universe", arXiv:hep-ph/9911386.

### Misses, and controls that could not be told apart

- BAO rewind: injected +50 percent sphere not recovered, z = 1.8 at the true centre. Real BOSS reconstruction pending.
- Golden-angle and rational-angle wave-vector sets: identical printed numbers (mean displacement 0.30 m, peak intensity 1,284.9653).
- On the primary surround grid, a 10 K detune and an out-of-phase gate also left the peak at mean 0.30 m, max 0.48 m.
- PUMP-ECHO: a free-slope power law is preferred; broken, peaked and blue-tilted alternatives have dBIC +2.58 to +4.88.
- MIRROR-STARS X-ray cross-match: 0 and 0 matches (controls 0.17 per set).
- SHADOW-GRAVITON mixing unconstrained at 95 percent; a self-acceleration fit is strongly disfavoured (dBIC +381) under an approximate background.
- Real-data legs still pending: GRACE-FO (login), BOSS reconstruction, NANOGrav pair correlations.

### Small-sample caveats

- Golden anti-lock table: 8 releases per row; the all-phi arm was the most lock-prone (mean fractional miss 0.245), contrary to the idea.
- Dent-region day/night tags were stand-ins from the point index, not measured conditions.
- The 12-second solos decode near 0 dBFS, not -3 dBFS.
- BAO + approximate CMB prefers w0-wa at 2.1 sigma against DESI's own 3.1 sigma; ours is an approximation, not a replication.
- Lock-in slopes of -0.53 and -0.49 assume a 1/f knee of 0.05 Hz, which has not been measured.

### Unverified citations and two derivations

- Addendum 4: arXiv:2409.03680 and BICEP/Keck r < 0.036 were not confirmed in this pass.
- Two Perseus derivations, about 1 percent apart; the track uses the press-release arithmetic.
- The AIP proceedings record for Penrose 2012 (doi:10.1063/1.4727997) was verified on Crossref, including the page range 233-243; the volume number was not present in that record and is not invented here.

## 11. All open hypotheses and questions in one place

1. The dent as a space bend (H5): only a template fit on leftovers and an analog tank exist; no measurement.
2. The hidden or mirror family (H8): bounded by Planck extra radiation, ALPS, cluster scattering; a neutral, compact or screened mirror matter is not excluded.
3. Late waves and the breathing nucleus (H10 and Addenda 4 and 5): no feature beyond the SMBH-binary power law was preferred; a sky-uniform periodic modulation was not searched.
4. The hidden-to-ours ratio (Addendum 3 and its side note): 5.364 +/- 0.065 from Planck; the solar link is a coincidence test.
5. A breathing ratio and a flare channel (Addendum 6): sky-averaged swings of 2 to 12 times are ruled out by Planck vs Mantz et al. 2014; a fast or local oscillation, and a flare excess not explained by accretion, remain untested.
6. Interacting dark energy (H11): local intervals exclude zero, global corrected significance does not.
7. Cyclic or bounce models (H9): a low-ell cutoff, p 0.001 uncorrected.
8. Time reflection and negative time (H2, Addendum 4): no backward signalling is allowed in either precedent.
9. The white side's size, energy and shape (Addendum 7): only a ceiling (5.36 times our ordinary matter) and an energy cap (at most about 0.25% of the total from inverse nucleosynthesis) exist; a cold mirror version passes N_eff, BBN, T'/T and Mantz but is strained by the Bullet Cluster; the nucleus entanglement and the coastline contrast have no observable yet.
10. What a physical rig would show (song, dent): the bench twins give minimum detectable levels only; no rig has been built.
11. A held-up floor, a driven nuclear rhythm, and a floor that rides the waves (Addendum 8): existing clock comparisons already limit a species-dependent drift (Rosenband 2008 α̇/α = (−1.6 ± 2.3) × 10^{-17} per year; Wcisło 2018 |δα/α| < 1.6 × 10^{-16} for d = 10,000 km; BACON 2021 ratio uncertainties at or below 8 × 10^{-18}); a common-mode periodic modulation matching Addendum 5 has not been searched here.

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).
