# FEEDING test: results of the sensitivity twin

Run on 5 December 2026 (about 4:17 PM PT). The plan was committed first in `FEEDING-TEST-PREREG.md` (commit `a0822a8`, 4:15 PM PT), and the twin code was written after that commit. Twin: `companion/figures/feeding_twin.py`; output numbers: `companion/figures/feeding_twin.json`; figure: `companion/figures/feeding-test-sensitivity.png`. Fixed seed 20261205. Run with `PYTHONPATH=src python3 companion/figures/feeding_twin.py` (about 5 seconds).

Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).

## What this is, and what it is not

This is a **twin**, not a measurement. It tells us the smallest per-split energy shortfall (epsilon) that a laboratory calorimeter with the published noise could catch, and how many cycles that takes. It does **not** tell us whether nature does anything of the kind. No rig exists, no data were taken, and nothing here is a detection of the "Feeding the other side" hypothesis of Addendum 9, section 9.6 (the pre-registration calls it "Addendum 9(f)"; same section). The hypothesis stays a HYPOTHESIS.

## 1. Calibration: the control case comes back null

The twin was calibrated before any sensitivity number was read, against the four criteria declared in the pre-registration. Epsilon was zero in C1 to C3. All four passed on all three platforms, so the sensitivity numbers below are used.

| Criterion | What was checked | Platform A | Platform B | Platform C | Pass? |
|---|---|---|---|---|---|
| C1, control, null returns null (raw cycle data, 20,000 trials, N = 1,000 per arm) | mean of z within ±0.028 of 0; sd of z within ±0.020 of 1 | mean −0.0051, sd 1.0059 | mean −0.0067, sd 1.0032 | mean −0.0102, sd 1.0040 | yes, all three |
| C2, false-positive rate (exact sufficient statistics, 2,000,000 trials) | rate above the one-sided local value for p = 0.00135 (Student t, 1,998 df, t = 3.0037) | 0.001405 | 0.001317 | 0.001327 | yes (4 standard errors = 0.000104) |
| C3, look-elsewhere (12 independent statistics per trial, 200,000 null trials) | rate with the largest z above the Sidak threshold for global p = 0.01 (t = 3.147) | 0.009995 | 0.010125 | 0.009685 | yes (4 standard errors = 0.00089) |
| C4, injection recovery (N = 10^6 per arm, epsilon = epsilon_min, 12 models, threshold 5.459) | fraction of 200,000 trials detected; target 0.90 | 0.8995 | 0.8996 | 0.9008 | yes (4 standard errors = 0.0027) |

For C4 the same injections at half and twice epsilon_min gave detection fractions of 0.018 and 1.000 on every platform: at half the size the signal is not detected, at twice it always is, as it should be. No pass criterion was set for those two.

Because the control case returns null, the false-positive rate matches the nominal one, and the injected epsilon is recovered at the rate the formula predicts, the twin is declared calibrated for what it models. That is a statement about the code, not about nature.

## 2. The numbers

Rule used (pre-registered): epsilon_min(N) = (z_local + 1.2816) × delta_E × sqrt(2/N), the smallest shortfall per split detected with 90% power at global 5 sigma, for N cycles in each arm (ON and OFF) and one split per ON cycle. With 12 models scanned z_local = 5.459; with 1 model z_local = 5.000. These are **statistics-only** numbers.

Because epsilon_min is proportional to the single-shot resolution delta_E, in units of delta_E it is the same for every platform: **0.0953 delta_E at 10^4 cycles per arm, 0.00953 at 10^6, 0.00095 at 10^8, and 0.000095 at 10^10** (12 models).

**Smallest detectable shortfall per split, 12 models scanned (joules):**

| Platform (published resolution delta_E, time constant tau) | N = 10^4 | N = 10^6 | N = 10^8 | N = 10^10 |
|---|---|---|---|---|
| A: NIS thermometer, Gasparinetti 2015 (2.3 × 10^{-20} J, about 100 μs) | 2.19 × 10^{-21} | 2.19 × 10^{-22} | 2.19 × 10^{-23} | 2.19 × 10^{-24} |
| B: SNS nanobolometer, Kokkoniemi 2019 (0.3 × 10^{-21} J, 30 μs) | 2.86 × 10^{-23} | 2.86 × 10^{-24} | 2.86 × 10^{-25} | 2.86 × 10^{-26} |
| C: graphene bolometer, Kokkoniemi 2020 (2.0 × 10^{-23} J, 500 ns) | 1.91 × 10^{-24} | 1.91 × 10^{-25} | 1.91 × 10^{-26} | 1.91 × 10^{-27} |

For one model (no look-elsewhere penalty), every entry is smaller by a factor 6.741 / 6.281 = 1.073 (for example platform C at 10^6 cycles: 1.78 × 10^{-25} J).

**Cycles needed to reach one 6 GHz photon (3.98 × 10^{-24} J) [computed], and the run time at a repetition period of 5 tau (10 tau per ON/OFF pair):**

| Platform | N per arm (12 models) | Total cycles | Run time | Same, one model |
|---|---|---|---|---|
| A | 3.04 × 10^9 | 6.08 × 10^9 | 3.04 × 10^6 s, about 35 days | 2.64 × 10^9 per arm, about 31 days |
| B | 5.17 × 10^5 | 1.03 × 10^6 | 155 s | 4.49 × 10^5 per arm, 135 s |
| C | 2,300 | 4,600 | 11.5 ms | 1,997 per arm, 10 ms |

In plain words (12 models, statistics only):

- **Platform C (graphene bolometer)** could catch a shortfall of about 2 × 10^{-25} J per split in a million cycles per arm, which is about one twentieth of a 6 GHz photon. A full 6 GHz photon per split takes only about 2,300 cycles per arm. At ten billion cycles per arm the statistics reach about 2 × 10^{-27} J.
- **Platform B (SNS nanobolometer)** could catch about 3 × 10^{-24} J (about 0.7 of a 6 GHz photon) in a million cycles per arm, and a full 6 GHz photon in about half a million cycles (a couple of minutes of run time).
- **Platform A (NIS thermometer)** could catch about 2 × 10^{-22} J (about 55 photons of 6 GHz) in a million cycles per arm; reaching one 6 GHz photon takes about three billion cycles per arm, about five weeks.

The platform ordering simply follows the published energy resolutions. The Govenius 2016 threshold detector is not modeled; its 1.1 × 10^{-21} J threshold pulse is a reference line on the figure only.

## 3. What these numbers do not include

- **Systematics.** The numbers assume nothing but independent Gaussian noise at the published resolution. Real runs have drift, 1/f noise, heat leaks and calibration errors, and any ON-versus-OFF systematic difference does not average down with N. The right-hand panel of the figure shows the effect with floors that are **ASSUMED, not sourced** (1% and 10% of delta_E): for platform C the 12-model sensitivity stops improving at about 1.3 × 10^{-24} J (1%, about a third of a 6 GHz photon) or 1.3 × 10^{-23} J (10%, about three and a half 6 GHz photons), however many cycles are run. No headline number uses these floors, but they show why the ten-billion-cycle figures are an upper limit on what is reachable, not a forecast. No verified figure for a real ON-versus-OFF systematic floor was found, so none is copied.
- **Assumption A1.** The published "energy resolution" of each device is a number the authors derived from a measured NEP and time constant (and, for A, an estimate from the noise-equivalent temperature and the heat capacity). The twin treats it as the one-standard-deviation, single-shot, independent noise of a cycle. The papers do not all define it in exactly this way, and the real single-shot noise of a readout that includes the entangling step could be larger.
- **Nothing was run on an entangle-and-split cycle.** None of the cited papers does that. The twin has no model of the entangling step, of measurement back-action, or of conventional energy exchange between a qubit and its meter (which a real run must show balances, as in Phys. Rev. Research 6, 033045 (2024)).
- **The platform comparison is of detectors, not of the idea.** A smaller epsilon_min only means a finer calorimeter.
- **Not modeled:** trapped ions and photon pairs (no verified noise or resolution figure was copied), and the Govenius threshold detector (yes-or-no readout).

## 4. Pointers

- Plan: `FEEDING-TEST-PREREG.md` (commit `a0822a8`). Twin and numbers: `companion/figures/feeding_twin.py`, `companion/figures/feeding_twin.json`. Figure: `companion/figures/feeding-test-sensitivity.png`.
- Hypothesis and its precedents: `WHEEL-PORTAL-SKETCH-NOTE.md`, Addendum 9, part 9.6 ("Feeding the other side").
- On "being first": nothing in this repository claims it. The literature pointers in the pre-registration are not a search for earlier tests of this exact idea. What exists here is a plan and a twin; a real test needs a laboratory with a calorimeter and an entangling step on the same chip, and no one has been contacted.

Status: labeled hypothesis, not a result. The twin was calibrated on the control case and then used only for sensitivity; it is not a test of Addendum 9.
