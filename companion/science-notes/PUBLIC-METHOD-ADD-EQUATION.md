# Public method addendum: frozen residual search, protocol, overlay

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)

This addendum is a new file. It does not overwrite `PUBLIC-METHOD.md`.

It freezes the residual-search pipeline and the thresholds **before** the residuals of this compose are unblinded. The search is then unblinded once. Thresholds are not retuned after looking.

## Residual definition

r(t) = s_measured(t) − s_model(t), where s_model is the musical equation in `MUSICAL-EQUATION.md` (voices, percussion, filters, decay tails, boxcar gates, leftover/feedback). In this run the public WAV is generated from that equation, so the floating-point residual is numerical error and the 16-bit WAV residual also includes quantization. Raw residual arrays are saved under `residuals/` and are never discarded.

## Line search (frozen)

- One-sided rFFT of a Hann-windowed residual.
- Local noise floor: median-smoothed power.
- A peak is a candidate only if its local SNR z is at least the look-elsewhere-corrected 5-sigma threshold, with n = (independent frequency bins) × (songs) × (conditions).
- Controls, also frozen: silent, phase-shuffled surrogate, detuned model (each frequency shifted by 15 cents), and random-line or random-notch banks of the same count.

## Injection-recovery (frozen)

Known weak sinusoids are injected at a grid of SNRs. The frozen pipeline is rerun. We report the recovery fraction versus SNR, and we quote upper limits only together with that curve.

## Protocol (inside and outside)

Top songs are played forward and inverted, as harmonica harmonics, across the dent, with the path and angle sweeps. We measure at the same time:

- Inside: the dent volume and the declared focal point (gain, spectrometer, decay/heat, residuals).
- Outside: a ring of stations beyond the dent rim, and a far-field station (noise, waves, heat, light, residuals).

The primary metric is the inside-minus-outside difference, forward versus inverse, against the controls.

## Overlay

(a) Forward + inverse sum (null test). In a linear system the two cancel; the residual is a measure of nonlinearity or of anything the system added, compared with the linear-model and numerical-noise floors.

(b) Inside/outside overlay: coherence, cross-correlation, transfer function, and a difference map. Content present only inside is attributed to the dent (in the model).

(c) Overlay (a) and (b) together.

Look-elsewhere correction is applied. This is a public, linear, low-amplitude protocol. It is not a high-intensity test.

## Noise budget

Every noise source is listed in `NOISE-BUDGET.json` (not included in this companion; thermal/Johnson, quantization, numerical/float, sim discretization, environmental model, leakage), with its level and how it was modeled.


