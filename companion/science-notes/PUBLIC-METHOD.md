# Public method: a pre-registered, replicable test

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)

This note states the test in enough detail to repeat it. It makes no claim beyond the data. The current number of look-elsewhere survivors is 0.

## What is being tested

Question. In a linear, low-amplitude time-reversal model, does a coherent, in-tune, time-reversed drive produce a focus at a pre-declared point (and only there) more than shuffled, detuned, or phase-scrambled controls, after correction for the number of looks?

The surround question, added before the data below were read as a discovery claim: measure the space around the focus, because the peak may move or spread outward a bit. Look for off-center peaks, annular (ring) maxima, and drift of the peak over time or phase, including forward, inverse, boxcar gate, golden, and positive/negative phases.

These are checks of public wave physics (time reversal, locking, interference). They are not a search for a hidden force, and they are not a high-intensity or damage test. No such intensity scaling is part of this public protocol.

## Pre-registered focus

The intended focus is the point (6, 0, 0) m, a "dent" at 0.6 R in an R = 10 m cavity frame, with sound speed 343.2 m/s.

## The model (open, linear)

A band-limited three-dimensional time-reversal superposition of 40 wave-vectors (Fibonacci-sphere directions, wavelengths 0.5-2.0 m). Amplitudes are equal. In the tuned case, phases are aligned at the intended focus at t = 0. This is a Fink / Draeger-style check, not a built device.

## Sampling around the focus

- Measure the tuned-focus transverse FWHM (in the current run, 0.48 m). That is the grid spacing.
- Build a 3D box centered on the intended focus, with radial rings and height / axis layers at that spacing, extending outward until the tuned field has fallen to about background (about 1.15 times the mean intensity on an 8 m shell), and at least a few spot sizes out. The current box is 15 x 15 x 15 points, extent 3.36 m (3,375 points).
- Sample 8 or 16 time / phase steps over a mean-mode cycle.

## Controls

- Detuned: a published-scale 10 K water-path fractional shift (Bilaniuk and Wong, 1993: about 2020 ppm/K, so about 2.02% for 10 K).
- Phase-scrambled: random phases on the modes.
- Shuffled: permute wave-vector directions (this destroys the focus law). A later one-dimensional shuffle that only permuted mode indices was defective and still focused; do not use that version.

## Golden, Fibonacci, and negative arms (added to the same protocol)

- Tuner-lock: lock targets at the Fibonacci convergents 3/2, 5/3, 8/5, 13/8, 21/13, ... and compare residuals to phi. Phi itself is not a finite fraction.
- Anti-lock: space voices and release times by phi versus a rational such as 3/2, and compare how often releases land on beat maxima.
- Fibonacci frequencies: 55, 89, 144, 233, 377, 610, 987, 1597 Hz, and the inverted-ratio descending ladder.
- Negative: polarity invert; descending ladder; conjugate psi = -1/phi with |psi| spacing and a sign flip on the phase.
- Compare positive alone, negative alone, and positive+negative together (including exact-invert cancellation and f versus f*|psi| beats).

## Look-elsewhere correction

A 5-sigma global threshold is converted to a local z threshold with n = (grid points) x (times) x (primary conditions). A "survivor" is a pre-registered off-center, annular, or displacement / intensity claim that meets that local threshold against the control distribution. Focusing at the intended point in the tuned case is the expected public time-reversal result; it is not scored as a new discovery.

## Current results (this pack)

Focal-surround, primary conditions (tuned forward, inverse, forward+inverse, boxcar gate in phase and out of phase, 10 K detune):

- n = 324,000; local z threshold ≈ 7.05; survivors = 0.
- Tuned peak stays within a fraction of the 0.48 m spot (mean displacement 0.30 m, on a 0.48 m grid).
- Phase-scramble mean displacement ≈ 3.91 m; three-dimensional shuffle mean displacement ≈ 1.37 m.
- Forward+inverse showed a large maximum displacement in one phase step (3.11 m) and a small annular-max fraction (0.125). That did not survive look-elsewhere correction.

Golden arms, including the same surround:

- n = 270,000; local z threshold ≈ 7.03; survivors = 0.
- Convergent residuals to phi, for the record: 3/2 is about 131 cents away; 5/3 about 51 cents; 8/5 about 19 cents; 13/8 about 7.4 cents; 21/13 about 2.8 cents, and so on, never zero.

Fibonacci / negative arms, including the same surround:

- local z threshold ≈ 6.95; survivors = 0.
- Positive plus exact invert: field cancels (grid cancellation is a numerical zero). That is linearity.
- Positive plus the conjugate produces a beat structure; no look-elsewhere survivor.

## Open data and code in this folder

- `PUBLIC-VOICES.json` -- published frequencies, sources, and octave maps.
- `PUBLIC-CHORD.mp3`, `PUBLIC-FORWARD-INVERSE.mp3`, `PUBLIC-SYMPHONY.mp3` (in `../music/`; WAV masters not included) -- first public listening tracks (kept).
- `PUBLIC-CHORD-FIBNEG.mp3`, `PUBLIC-FORWARD-INVERSE-FIBNEG.mp3`, `PUBLIC-SYMPHONY-FIBNEG.mp3` -- later tracks with Fibonacci pitches and negative arms.
- `FOCAL-SURROUND.json`, `GOLDEN.json`, `FIB-NEG.json` -- numerical results (not included in this companion).
- `PUBLIC-WRITEUP.md` -- plain-language account.
- This file.

Only public, published inputs are used in this protocol.

## How to report a future run

State n, the local threshold, the control distributions, and the number of survivors, including zero when there are zero. Do not upgrade a public time-reversal or linear-cancellation effect into a discovery claim.
