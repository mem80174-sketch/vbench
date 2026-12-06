# FEEDING test: pre-registration

Status: pre-registered on 5 December 2026 (about 4:15 PM PT), before any twin code for this test was written or run. This file is the plan. Results go in `FEEDING-TEST-RESULTS.md` after the run, and the commit that adds this file is meant to predate the results commit.

Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).

This is a **sensitivity design test** of a digital twin, not a physics measurement. It asks what a laboratory could detect if the "Feeding the other side" hypothesis of Addendum 9, part (f), were true. It cannot say whether nature does it. No rig has been built, no data have been taken, and nothing here is a detection.

## 1. The hypothesis (HYPOTHESIS, from Addendum 9(f))

Joseph's idea (Dec 5, 4:07 PM PT): "a burst could happen on the other side. Perhaps we feed it more than we know." In the wording used in the public files: each time an entanglement link is split, a small amount of energy epsilon might go to the white side instead of being accounted for on our side.

If that were so, the energy balance on our side would be short by epsilon at each split. It would show up as a tiny shortfall, not as a flash. A search that only looks for radiation on our side (the Gran Sasso search of Addendum 9(f)) would not see it.

Stated as a number: **epsilon, the energy shortfall per split, in joules, with epsilon >= 0.** The null hypothesis is epsilon = 0.

Two plain facts keep this honest, both already in Addendum 9(f):

- Breaking entanglement by itself transfers no signal and no energy (the no-communication theorem; Ghirardi, Rimini and Weber 1980). Any apparent shortfall therefore has to be tied to something that accompanies the split, such as a real atomic or level transition, and the control cycles below are built to cancel everything that does not depend on the link.
- Measurement can move energy between a quantum system and its meter. In a circuit-QED experiment, the frequency shift imparted on the probe was found to be in balance with the energy change of the qubit (Phys. Rev. Research 6, 033045 (2024), doi:10.1103/PhysRevResearch.6.033045). That is the expected, conventional bookkeeping, and it is what a real run has to reproduce before any shortfall is called anything else. A proposal in the literature to look for non-conservation of energy under measurement (Carroll and Lodman, arXiv:2101.11052) is cited by arXiv number only; no journal DOI was confirmed.

## 2. The observable

Energy balance over N repeated cycles, compared with matched control cycles that use the same pulses.

- **ON cycle.** The system is prepared, an entanglement link is created, and the link is split (by measuring or decohering one member). The total energy deposited in the calorimeter over the whole cycle is read out once: E_ON.
- **OFF (control) cycle.** The identical pulse sequence, with identical timing, power and routing, but with no entanglement created (the link step replaced by a step that leaves the pulses unchanged). The total deposited energy is read out once: E_OFF.
- Cycles of the two types are interleaved in a randomized order fixed in advance, N of each.
- **Estimator.** D = mean(E_OFF) − mean(E_ON). A positive D is a shortfall on the ON side. Under the hypothesis, with k splits per ON cycle, D = k × epsilon.
- **Statistic.** z = D / s, where s is the two-sample standard error estimated from the data: s = sqrt(var(E_ON)/N + var(E_OFF)/N), using the Student t distribution with 2N − 2 degrees of freedom to convert z to a p-value. One-sided (shortfall only). A positive excess on the ON side is reported as an anomaly to be understood, never as support.

## 3. The null

epsilon = 0. Under the null, E_ON and E_OFF come from the same distribution, D has mean zero, and z follows the Student t distribution. The null is what the twin must return when no epsilon is injected (section 6).

## 4. The decision rule (declared before any run)

1. **Local threshold.** Global 5 sigma, one-sided, corrected for the number M of epsilon models scanned. The correction is the Sidak form already used in this repository: p_local = 1 − (1 − p_5sigma)^(1/M), computed by `vbench.analysis.z_local_for_global5`. For M = 1 this is z = 5.000. For **M = 12, the maximum pre-registered here, it is z_local = 5.459** (p_local = 2.39 × 10^{-8}).
2. **Models scanned (so M is fixed now).** Three epsilon models times four split multiplicities (k = 1, 2, 4, 8 splits per ON cycle) = 12:
   (a) a constant shortfall epsilon per split;
   (b) a shortfall that is a fixed fraction of the pulse energy of the cycle;
   (c) a probabilistic model: with a fixed probability per split, one energy quantum of the platform is not accounted for.
   If fewer are run, M is the number actually run. If more are run, M is raised to the number run and the threshold is recomputed. Nothing is dropped after the data are seen.
3. **Fixed N.** N cycles per arm is chosen before the run and not extended after looking. No optional stopping.
4. **Randomization and blinding.** The order of ON and OFF cycles is randomized with a seed. The seed is written to a file and its SHA-256 is recorded before the run; the labels are applied to the data only after the analysis code is frozen.
5. **A shortfall counts as a candidate only if all of these hold:**
   (i) z reaches the global threshold above in the pre-declared model;
   (ii) D scales with k (dose-response: the four multiplicities give D proportional to k within errors);
   (iii) it vanishes when the entanglement is replaced by a sham with the same pulses and only classical correlations;
   (iv) it persists in a repeat on a second device;
   (v) a pre-listed check of conventional causes (calorimeter drift, thermal leak, unaccounted real transitions, measurement back-action as in the circuit-QED result above) does not account for it.
6. **Reporting.** Whatever the outcome, the result is reported as a limit: the smallest epsilon per split excluded at 90% power at the global threshold. A null is published as a limit, like every other rule-out in this repository. Anything that is not a candidate under rule 5 is described as such.

## 5. Candidate platforms, with verified published figures only

All resolutions below are the authors' own estimates derived from a measured noise-equivalent power (NEP) and time constant, not direct single-photon measurements, unless stated. They were checked against the papers and Crossref records on 5 December 2026.

| Platform (reference) | Published figures used | Role in the twin |
|---|---|---|
| NIS tunnel-junction electron thermometer; Gasparinetti et al., Phys. Rev. Applied 3, 014007 (2015), doi:10.1103/PhysRevApplied.3.014007 | 90 μK/√Hz noise-equivalent temperature at 10 MHz bandwidth; relaxation time of order 100 μs; estimated single-shot energy resolution δE = 2.3 × 10^{-20} J (h × 34 THz). The authors state the sample was not optimized for resolution. | Modeled (Platform A). |
| SNS nanobolometer; Kokkoniemi et al., "Nanobolometer with ultralow noise equivalent power", Commun. Phys. 2, 124 (2019), doi:10.1038/s42005-019-0225-6 | NEP 20 zW/√Hz with a Josephson parametric amplifier (50 zW/√Hz without); a time constant of 30 μs at NEP 60 zW/√Hz; the authors' abstract states a suggested calorimetric energy resolution of 0.3 zJ = h × 0.4 THz at a time constant of 30 μs. | Modeled (Platform B), with δE = 0.3 zJ and tau = 30 μs. |
| Graphene bolometer; Kokkoniemi et al., "Bolometer operating at the threshold for circuit quantum electrodynamics", Nature 586, 47–51 (2020), doi:10.1038/s41586-020-2753-3 | NEP 30 zW/√Hz; thermal time constant 500 ns (minimum observed 200 ns); finest energy resolution derived from the NEP, 20 yJ at 55 mK (h × 30 GHz). | Modeled (Platform C), with δE = 20 yJ and tau = 500 ns. |
| Josephson-junction threshold detector; Govenius, Lake, Tan and Möttönen, Phys. Rev. Lett. 117, 030802 (2016), doi:10.1103/PhysRevLett.117.030802 | Threshold detection of pulses of about 200 photons at 8.4 GHz, 1.1 × 10^{-21} J (7.0 meV); a 330-photon pulse is read out with fidelity 0.75 (supplement). | **Not modeled.** It is a yes-or-no threshold detector as operated, not an energy-resolving readout, and no energy-resolution figure for it is copied here. Shown only as a reference line on the figure. |
| Trapped ions | None copied. | **Not modeled.** No verified noise or resolution figure was copied. |
| Photon pairs | None copied. | **Not modeled.** No verified noise or resolution figure was copied. |

Superconducting qubits with on-chip calorimetry are the natural home for the ON/OFF protocol, because the pulses, the entangling step and the calorimeter can sit on one chip. The three modeled devices are calorimeters of that kind; none of the cited papers contains an entangle-and-split experiment.

One computed reference scale, used only to read the figure: a single microwave photon of 6 GHz carries h × 6 × 10^9 Hz = 3.98 × 10^{-24} J **[computed]**, with h = 6.62607015 × 10^{-34} J s (exact).

## 6. The twin: what it will do and what it must pass (declared before it is written)

A calibrate-first digital twin, in the style of the other twins in this repository. It uses the platform figures in section 5 and **no other instrument number**.

**Model (stated assumptions).** Each cycle is read out once. The reading is the true deposited energy plus independent Gaussian noise of standard deviation equal to the platform's published energy resolution δE (assumption A1: the quoted resolution is taken as a one-standard-deviation, single-shot, uncorrelated noise; the papers do not all define it that way, so this is an assumption of the twin and it is stated in the results). The injected shortfall is a pure shift of the ON mean. No drift, no non-Gaussian tails, no pulse-to-pulse energy variation: that makes the twin an optimistic, statistics-only bound.

**Minimum detectable epsilon.** At global 5 sigma with M models scanned, with a power of 90% (z_power = 1.2816): epsilon_min(N) = (z_local + 1.2816) × δE × sqrt(2/N), for N cycles per arm and k = 1.

**Systematics.** No verified figure exists for the ON-versus-OFF systematic difference of a real run, so none is copied. A separate illustrative panel shows what a floor of 1% and 10% of δE (labeled ASSUMED, not sourced) would do. It is not used for any headline number.

**Repetition time.** For a time estimate only, the repetition period is chosen as 5 tau of the platform (CHOSEN, so the calorimeter relaxes to under 1% between cycles). The total time is then 2 N × 5 tau for N cycles in each arm.

**Calibration criteria (all must pass, or the twin is reported as not calibrated and no sensitivity number is used):**

- C1, **control, null returns null.** 20,000 trials of N = 1,000 cycles per arm with epsilon = 0, drawn as raw cycle data for each of the three platforms: the mean of z is within 4 standard errors of 0 (that is, within ±0.028), and the standard deviation of z is within 4 standard errors of 1 (within ±0.020 after the Student-t correction is taken into account).
- C2, **false-positive rate, exact.** With 2,000,000 trials per platform of the sufficient statistics (group means and sample variances drawn from their exact distributions), the fraction of nulls with z above the one-sided local value for p = 0.00135 equals 0.00135 within 4 binomial standard errors.
- C3, **look-elsewhere.** 200,000 null trials, each scanning M = 12 independent statistics: the fraction in which the largest z exceeds the Sidak threshold for a global p of 0.01 equals 0.01 within 4 binomial standard errors. (A global p of 0.01 is used because 5 sigma is too rare to test by Monte Carlo; the 5-sigma thresholds themselves come from `z_local_for_global5`.)
- C4, **injection recovery.** For each platform, inject epsilon = epsilon_min (M = 12, N = 10^6 cycles per arm): the fraction of 200,000 trials that cross the M = 12 threshold equals 0.90 within 4 binomial standard errors. Also inject 0.5 × epsilon_min and 2 × epsilon_min and report the fractions; no pass criterion is set for those two.

**Quantities that will be reported, for each platform, with M = 1 and M = 12:**

- epsilon_min at N = 10^4, 10^6, 10^8 and 10^10 cycles per arm;
- the N needed for epsilon_min to reach 6 GHz × h (3.98 × 10^{-24} J), and the corresponding total run time at 10 tau per ON/OFF pair;
- epsilon_min as a multiple of the single-shot resolution δE.

A figure of the sensitivity curves, epsilon_min against N, one line per platform, with the Govenius threshold level and the 6 GHz photon energy as reference lines.

## 7. Limits of this plan, stated now

- The twin shows what a laboratory could detect, not whether nature does it. A null from the twin is not a null from nature, and a "detectable" number is not a detection.
- Real devices have drift, 1/f noise, heat leaks and calibration errors that the twin does not include. Its numbers are lower bounds on what a lab could reach.
- None of the cited papers performs an entangle-and-split cycle. Combining an entangling step with a calorimeter is an engineering step that has not been shown here.
- No lab has been contacted, and no one is being asked to run this. Nothing in this plan is a claim that this would be the first such test; that has not been checked beyond the literature pointers above.
- The hypothesis stays a hypothesis. Public wording uses "entanglement link" or "tunnel".
