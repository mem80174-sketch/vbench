# Musical equation for the public compose

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)

The WAV is generated exactly from this equation (plus the documented filters, fades and 16-bit quantization), so it is reproducible. Seed 4460, sr=44100, duration=60 s, fade=0.5 s, peak -3 dBFS.

## Formula

For each ear (stereo):

    s_L(t) = Σ_k σ_k A_k G_k(t) W_k(t) panL_k(t) sin(2π f_k t + φ_k) + P_L(t) + H_L(t) + C_L(t) + F_fb,L(t)
    s_R(t) = the same with panR_k(t) and the R parts of P, H, C, F_fb

Then:

    x = shelf_Mie( peakEQ_nebula( s ) )
    y(t) = A_norm * fade(t) * x(t)
    s_inverse = −y   (exact polarity invert; one operation only)

- σ_k is the parity sign (odd = −1 and inverse; even = +1).
- G_k(t) is the boxcar gate (open 0.5 s of each 1.0 s) with an exponential tail of time constant τ_k after each release (NOTE-AFTERMATH decay).
- W_k(t) is a slow swell (time-scaled 27 s solar-rotation envelope). The 11 yr cycle is not audible in 60 s and is omitted as a near-constant.
- panL, panR are equal-power orbital pans, θ_k = 2π f_pan,k t, except EYE-centered percussion and other static mid voices (pan 1/√2, 1/√2).
- P(t) is the discrete ping train at f_ping = 0.00309 Hz × 2^9 = 1.58208 Hz, parity on hits, accent numbers {2,8,20,28,50,82,126}, never a continuous train.
- H(t) is the harmonica (Richter-style blow/draw, just ratios on the folded 5.82 Hz tonic, 10 holes, alternation at 0.25 Hz as a rhythm value only).
- C(t) is the assistant-added canon: a delayed copy at Δt = T/φ.
- F_fb is the leftover/feedback term. In this generate-from-equation run it is 0 in float; after 16-bit, leftovers are the saved residuals.
- Filters: a mild schematic water/Mie high shelf, and peaking EQ at visible-octave-mapped M42 line frequencies with published relative weights.
- A_norm is chosen so the peak of y is −3 dBFS.

## Visible-octave map

f_audible(λ) = 220 Hz × (750 nm / λ), so 750 nm maps to 220 Hz and 380 nm maps to 220 × (750/380) Hz, ratio exactly 750/380 ≈ 1.9737 (just under one octave, not stretched to 2:1).

## Voices in this render

- F10: f = 55.0 Hz, σ = 1.0, A = 0.07, f_pan = 0.05 Hz, τ = 0.55 s, role = fib
- F11: f = 89.0 Hz, σ = -1.0, A = 0.07, f_pan = 0.060000000000000005 Hz, τ = 0.55 s, role = fib
- F12: f = 144.0 Hz, σ = 1.0, A = 0.07, f_pan = 0.07 Hz, τ = 0.55 s, role = fib
- F13: f = 233.0 Hz, σ = -1.0, A = 0.07, f_pan = 0.08 Hz, τ = 0.55 s, role = fib
- F14: f = 377.0 Hz, σ = 1.0, A = 0.07, f_pan = 0.09 Hz, τ = 0.55 s, role = fib
- F15: f = 610.0 Hz, σ = -1.0, A = 0.07, f_pan = 0.1 Hz, τ = 0.55 s, role = fib
- F16: f = 987.0 Hz, σ = 1.0, A = 0.07, f_pan = 0.11 Hz, τ = 0.55 s, role = fib
- TONE41: f = 41.0 Hz, σ = -1.0, A = 0.06, f_pan = 0.07 Hz, τ = 0.5 s, role = tone
- TONE72A: f = 72.0 Hz, σ = 1.0, A = 0.06, f_pan = 0.07 Hz, τ = 0.5 s, role = tone
- TONE56: f = 56.0 Hz, σ = -1.0, A = 0.06, f_pan = 0.07 Hz, τ = 0.5 s, role = tone
- TONE72B: f = 72.0 Hz, σ = -1.0, A = 0.06, f_pan = 0.07 Hz, τ = 0.5 s, role = tone
- TONE52: f = 52.0 Hz, σ = -1.0, A = 0.06, f_pan = 0.07 Hz, τ = 0.5 s, role = tone
- 15Hz: f = 15.0 Hz, σ = -1.0, A = 0.05, f_pan = 0.0 Hz, τ = 0.7 s, role = ratio
- 16Hz: f = 16.0 Hz, σ = 1.0, A = 0.05, f_pan = 0.0 Hz, τ = 0.7 s, role = ratio
- 528: f = 528.0 Hz, σ = 1.0, A = 0.05, f_pan = 0.08 Hz, τ = 0.45 s, role = color
- 5.82fold: f = 93.12 Hz, σ = 1.0, A = 0.06, f_pan = 0.04 Hz, τ = 0.6 s, role = tonic
- SchF1: f = 125.28 Hz, σ = -1.0, A = 0.04, f_pan = 0.03 Hz, τ = 0.8 s, role = schumann
- SchF2: f = 114.4 Hz, σ = 1.0, A = 0.04, f_pan = 0.03 Hz, τ = 0.8 s, role = schumann
- SchF3: f = 83.2 Hz, σ = 1.0, A = 0.04, f_pan = 0.03 Hz, τ = 0.8 s, role = schumann
- HI: f = 5418.417937347412 Hz, σ = 1.0, A = 0.04, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- Cs133: f = 4383.388409614563 Hz, σ = 1.0, A = 0.04, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- Halpha_vis: f = 251.4170780764308 Hz, σ = 1.0, A = 0.05, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- Hbeta_vis: f = 339.4153827165573 Hz, σ = 1.0, A = 0.04, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- OIII_vis: f = 329.53864589574596 Hz, σ = 1.0, A = 0.045, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- NaD2_vis: f = 280.1382015127463 Hz, σ = 1.0, A = 0.035, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- NaD1_vis: f = 279.85454348091565 Hz, σ = 1.0, A = 0.035, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- red750: f = 220.0 Hz, σ = 1.0, A = 0.03, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- vio380: f = 434.2105263157895 Hz, σ = 1.0, A = 0.03, f_pan = 0.06 Hz, τ = 0.5 s, role = line
- plasma_fp: f = 3152.3506970183676 Hz, σ = 1.0, A = 0.03, f_pan = 0.02 Hz, τ = 1.0 s, role = nebula

## FLOW, bubbles, river model, mist, and element chord

A FLOW voice (and a separate FLOW stem) is stream turbulence plus a Minnaert bubble chorus (f≈3.26/R, R=3.26/f for chosen pool notes) plus a slightly delayed, slightly Doppler-shifted copy of the song (v=1 m/s in this render, c_water=1482 m/s). The Hamilton and Lisle 2008 river model is the analog: space 'flowing' over the dent. A pour does not make a sonic horizon for sound in water; a surface-wave horizon is the honest analog.

The element chord uses NIST-class lines of H, O, Si, He and Au, octave- or visible-mapped with exact ratios. Mist/cloud-chamber percussion uses the published sea-level muon flux scaled to a stated 100 cm^2 area.

Inspired by the inventor's own bubble concepts; no design specifics. Sonoluminescence is a public precedent only; no collapse-energy numbers are used in the public audio.

## Prism and reverse prism

BK7 Sellmeier (Schott public catalog) gives n(λ). A prism would disperse the visible-octave chord across angle. The reverse prism is modeled as recombination at the declared focus (a white chord: all of those notes present together). The spectrometer (rFFT / spectrogram) reads the mix at the focus.

## Reproducibility

The generator scripts and source catalogs are not included in this companion. Every input frequency is listed with its source in `PUBLIC-VOICES.json`.

