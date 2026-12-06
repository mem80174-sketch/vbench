# Song guide: what each track is, why it was made, how, and what was tested

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)

Status: DRAFT for a reviewer. Written Dec 5, 2026. Companion to `../README.md`. Not part of the `vbench` package or its paper.

This guide exists so that a reader who opens one `.mp3` can find out, in one place, why it exists, how it was built, which tests it went through, the exact numbers those tests gave, what went wrong on the way, and which questions are still open. Everything stated as a number was read from a result file or measured on the mp3 in this folder while writing the guide (marked **[measured on the mp3]**). Where a number could not be found, the guide says so.

---

## 1. Big picture

### What the project is

The "universal song" is a piece of music assembled only from published natural frequencies, so that a listener (and a reviewer) can hear one object that ties together the Earth, the Sun, pulsars, the hydrogen line, the cosmic microwave background and gravitational waves. Each published number is moved into hearing range by whole octaves only (multiply by 2^k), so every ratio stays exact. Every input and its source is in `PUBLIC-VOICES.json`. It is a public, open-science entry point: a thing to listen to, with a test protocol and all the nulls attached.

### Why it exists

Joseph's starting thought (Dec 4, 2026, about 10:28 PM PT) was to take what nature "rings at" and play it together. The ideas that followed are the tracks' history (times are from the science notes where they exist):

1. Play it forward and also time-reversed, and "send it negative" (about 11:11 PM PT). That gave the crab-canon tracks and the negative arms.
2. Use the golden ratio as a tuner (about 11:09 PM PT) and use the Fibonacci numbers themselves as frequencies. That gave the `FIBNEG` tracks.
3. Measure the space around the focus, not only the focus, because the peak may move or spread outward (about 11:07 PM PT). That gave the 3D surround test.
4. A broad "dent" at the focus, like a cup or a bend in space made by an invisible body pressing space down (overnight). That gave the dent-region cup test (section 4.4).
5. Add the Moon, the BAO sound horizon, bubbles, mist, elements and a harmonica as extra voices and stems. Those are the later tracks.

### The "dent", in plain words

"Dent" is Joseph's word for a broad cup-like bend in space. Three different things carry that word in the material, and a reader should not blur them:

- **The declared focus (a number).** In the field model the dent is the pre-declared point (6, 0, 0) m, at 0.6 R inside an R = 10 m cavity frame, sound speed 343.2 m/s. That is where a time-reversed drive is aimed. It is acoustics. The model contains sound waves, not curved space-time.
- **The cup template (a curve).** For the "space-bend" picture, the dent-region test fits a softened gravitational-potential well, Phi = A / sqrt(1 + (x/w)^2), with A < 0 meaning a cup. That is a public analogy (a Plummer potential), used as a shape to look for, not a gravity measurement.
- **The idea (a hypothesis).** That a song built from the right harmonics, driven where the dent is, might build up there more than elsewhere. A separate sketch (`../science-notes/WHEEL-PORTAL-SKETCH-NOTE.md`) explores a different space-bend picture at cosmic scale; any link between the two is Joseph's, and untested. Nothing here supports the idea yet; this guide shows exactly where it was looked for.

### How the songs were used in the tests (the honest picture)

The songs were never played into a physical dent. What was done is this:

1. **The audio was treated as data.** The musical equation (`MUSICAL-EQUATION.md`) generates the audio exactly, so the difference between the file and the equation (the residual) should be rounding and nothing else. A frozen search looked for anything else in it.
2. **The song's playing conditions were fed to a field model of the dent.** Forward, inverse, forward plus inverse, boxcar-gated, detuned, golden-ratio and Fibonacci/negative conditions were run through a linear time-reversal model aimed at the dent, and the whole space around it was measured on a 3D grid against shuffled, detuned and phase-scrambled controls.
3. **Leftover points from the wider test set, taken around the dent, were fitted with the cup template** with harmonic-locked subsets against controls.
4. **Coincidence tests** asked whether the golden-ratio ratios lined up with anything more often than chance.
5. **A few tracks are sonifications of other tests** (BAO rewind, Moon), described in their own entries.

### What came out, in one paragraph

After look-elsewhere correction the number of survivors is **0 in every focus-and-surround test** (324,000, 270,000 and 162,000 trials; local z thresholds 7.0515, 7.0261 and 6.9545). A tuned time-reversal drive does focus on the dent point; that is the known acoustic result (Fink 1997), not a new effect. The residual search flagged 4,123 lines that all have ordinary causes. The cup fit on dent-region leftovers shows no cup that survives controls (depth z = -0.95 on 1,896 points). One earlier "survivor" in the cup test was an artefact of how the points were weighted, was found and withdrawn (section 4). The golden-ratio and Fibonacci pitches are musical and arithmetic choices; the model cannot tell them from rational ones. No new physics is claimed. A null is a result, and it is reported as one.

### How to read a track entry

Each track below answers: **What you hear**, **Why it is here**, **How it was made**, **Tests it went through**, **Results and limits**, **Open ideas**. Spectral lines listed under "What you hear" were found by a Hann-windowed FFT of the mp3 over 20 to 2,500 Hz **[measured on the mp3]**; dB values are relative to the loudest line.

---

## 2. The input table, in one place

All 26 rows (24 with a value, 2 deliberately empty) are in `PUBLIC-VOICES.json`. The ones that matter for the tracks:

| Voice | Published value | Octave step k | Audible Hz |
|---|---|---|---|
| Reference tone (musical tonic, not a physical constant) | 5.82 Hz | +4 | 93.12 |
| Schumann F1, F2, F3, F4, F5 (measured averages) | 7.83, 14.3, 20.8, 27.3, 33.8 Hz | +4, +3, +2, +2, +2 | 125.28, 114.4, 83.2, 109.2, 135.2 |
| Colour tone (musical choice) | 528 Hz | 0 | 528.0 |
| Crab pulsar spin (ATNF v2.9.0) | 29.947 Hz | +2 | 119.788 |
| PSR J1748-2446ad, PSR B1937+21, Vela | 716.35556, about 642, about 11.2 Hz | 0, 0, +3 | 716.356, 642.0, 89.6 |
| Solar p-mode envelope peak | 3.10 mHz | +15 | 101.581 |
| Earth hum edges and modes 0S0, 0S2 | 2 mHz, 7 mHz, 0.8147 mHz, 0.3093 mHz | +16, +14, +17, +18 | 131.072, 114.688, 106.784, 81.081 |
| Perseus cluster pressure wave (Chandra 2003) | about 1 cycle per 3.0e14 s | +55 | 120.096 |
| GW150914 chirp ends | 35 to 150 Hz | 0 or +2 | 140 to 150 |
| CMB TT peak ratios (Planck 2018; multipoles, not hertz) | peak 2 / peak 1 = 14.196, peak 3 / peak 1 = 21.365 on the 5.82 Hz tonic | +3, +2 | 113.572, 85.458 |
| Kepler-223 adjacent ratios 4:3 and 3:2 on the tonic | 7.76 and 8.73 | +4 | 124.16, 139.68 |
| HI 21 cm line | 1,420,405,751.768 Hz | -18 | 5,418.418 |

Two small things to know. First, the Perseus row uses the press-release arithmetic (one cycle per 300 million million seconds, 3.333e-15 Hz). A later provenance note re-derived the period from the paper (about 9.6 million years, 3.30e-15 Hz) and, at +57 octaves, got 475.70 Hz, 35 cents above B-flat 4 (466.16 Hz), good only to about a semitone because the source says "about" twice. The two derivations differ by about 1 percent; the track uses the first. Second, Saturn's ring modes are in the table as an empty row on purpose: no single "Saturn note" exists in the literature, so none was invented.

---

## 3. Track by track

All 22 listening copies are in this folder: the 16 original tracks and the six hold-lever renders of section 3.6A. `TRACKS.md` lists every file with its length and its figure, and each section below ends with the file to play and its pictures. They were all generated from the files named in `README-COMPOSE-EQUATION.md`, `MUSICAL-EQUATION.md`, `PUBLIC-AUDIO-MAP.json` and the voices table. The generator scripts are **not** included, so a reader rebuilds from the equation and the voices table (section 6 says how).

### 3.1 `PUBLIC-CHORD.mp3`: the in-tune chord

- **What you hear.** Seven sustained tones, 60 s, mono, 44.1 kHz, peak -3.0 dBFS. Lines **[measured on the mp3]**: 125.3 Hz (0 dB), 93.1 (-0), 528.0 (-3), 114.4 (-3), 83.2 (-3), 135.2 (-7), 109.2 (-7). Everything else is at least 85 dB lower. Each line is one row of the voices table: Schumann F1 to F5 mapped up, the 5.82 Hz tonic mapped to 93.12 Hz, and the 528 Hz colour tone.
- **Why it is here.** It is the simplest object: the Earth-ionosphere resonances, in exact ratio, around the author's reference tone. It is the baseline against which every later track adds something.
- **How it was made.** Sine voices at the audible frequencies above, gated and swelled as in `MUSICAL-EQUATION.md`, normalised to -3 dBFS, 0.5 s fades.
- **Tests it went through.** Played forward and in tune, it matches the "tuned forward" condition of the focal-surround test (section 4.1). The field model uses the playing condition, not the audio file. The chord's generating equation is part of the residual line search (section 4.3).
- **Results and limits.** Tuned forward: the peak of the field stays within one grid step (0.48 m, the focal spot size) of the dent at every time step; mean displacement 0.30 m, maximum 0.48 m; 0 survivors. The chord does not couple to the Schumann cavity, the Earth or the pulsars. A tone chosen from a physical frequency does not drive that physical system.
- **Open ideas.** Whether any audible ratio set built from the Earth-ionosphere resonances has an acoustics-only reason to sound "more stable" than a control set has not been tested.


**Listen and look.** Play: `PUBLIC-CHORD.mp3` (60 s).

![Spectrogram of the in-tune chord: seven steady lines, each one a row of the voices table.](../figures/spectrogram-CHORD.png)

*Spectrogram of the in-tune chord: seven steady lines, each one a row of the voices table.* (`figures/spectrogram-CHORD.png`)

### 3.2 `PUBLIC-FORWARD-INVERSE.mp3`: the crab canon

- **What you hear.** The same material forward and time-reversed (60 s, mono). Lines **[measured on the mp3]**: 125.3 Hz (0 dB), 93.1 (-0), then 528.0 (-27), 114.4 (-40), 135.2 (-42), 83.2 (-43), 109.2 (-44). The two core tones dominate; the rest sit 27 to 44 dB below them. This differs from the chord, where all seven are within 7 dB. The reason was not isolated in this guide.
- **Why it is here.** A crab canon plays a line and its own reversal at once (Bach, Musical Offering, Canon 1 a 2, 1747). It tests the idea "play it forward, and play it backward". A third, quieter voice inverts the intervals about the geometric mean of the mapped 5.82 and 7.83 Hz tones. That mean is sqrt(93.12 x 125.28) = 108.01 Hz. An interval inversion about it sends f to 108.01^2 / f, which maps 93.12 Hz and 125.28 Hz onto each other. That is arithmetic, not an effect.
- **How it was made.** Forward voice plus its sample-reversed copy, plus the quiet inverted-interval voice, normalised as above.
- **Tests it went through.** It matches the "tuned inverse" and "tuned forward plus inverse" conditions of the focal-surround test (the model uses the condition, not the file), and the forward-plus-inverse overlay (section 4.3).
- **Results and limits.** Tuned inverse is identical to tuned forward on the grid (mean displacement 0.30 m, maximum 0.48 m). Forward plus inverse is the only condition with a large excursion: mean displacement 0.4344 m, maximum 3.1108 m in one phase step, annular-maximum fraction 0.125, local z of the mean displacement -1.119. That did not survive look-elsewhere correction (threshold 7.0515). A finite set of waves produces side lobes; a ring-shaped maximum can occur without any new effect.
- **Open ideas.** A real room with a speaker array could check the model's 0.48 m spot and side lobes directly; that is a replication of Fink and Draeger, not of anything new.


**Listen and look.** Play: `PUBLIC-FORWARD-INVERSE.mp3` (60 s).

![Spectrogram of the crab canon: the material forward and time-reversed, with the quieter inversion.](../figures/spectrogram-FORWARD-INVERSE.png)

*Spectrogram of the crab canon: the material forward and time-reversed, with the quieter inversion.* (`figures/spectrogram-FORWARD-INVERSE.png`)

### 3.3 `PUBLIC-SYMPHONY.mp3`: the full arrangement

- **What you hear.** 60 s, mono. Lines **[measured on the mp3]**: 93.1 Hz (0 dB), 125.3 (-2), 119.8 (-6, the Crab pulsar x4), 716.4 (-8, PSR J1748-2446ad), 85.5 (-9, CMB peak-3 ratio), 131.1 (-10, Earth hum 2 mHz), 113.6 (-10, CMB peak-2 ratio), 139.7 (-10, Kepler-223 3:2), 101.6 (-12, solar p-mode), 81.1 (-15, Earth mode 0S2). All ten are in the voices table. The arrangement also carries a 1 Hz / 0.25 Hz percussion pulse and a short schematic GW150914 chirp between the published 35 and 150 Hz bounds.
- **Why it is here.** This is the track meant for a first listen: one sound with the Earth, the Sun, pulsars, the CMB, a planetary-system ratio and gravitational waves in it. It is an entry point for a reviewer, not a measurement.
- **How it was made.** All voices in the table summed with the gate and swell of the equation, the pulse train, and the chirp. Official NASA, Chandra and LIGO renderings of the same data remain the references; this track does not replace them.
- **Tests it went through.** The field model does not read this file; the playing conditions it names are modelled in 4.1. The residual search and odd-feature finder ran on the generating equation (section 4.3).
- **Results and limits.** See 3.2 and 4.3. The chirp is a sketch of the published sweep, not LIGO data.
- **Open ideas.** A Saturn voice (kronoseismology) is a stated gap. A later published mode table could fill it without inventing a note.


**Listen and look.** Play: `PUBLIC-SYMPHONY.mp3` (60 s).

![Spectrogram of the full symphony: the cosmic voices, the 1 Hz / 0.25 Hz pulse and the schematic GW150914 chirp.](../figures/spectrogram-SYMPHONY.png)

*Spectrogram of the full symphony: the cosmic voices, the 1 Hz / 0.25 Hz pulse and the schematic GW150914 chirp.* (`figures/spectrogram-SYMPHONY.png`)

### 3.4 `PUBLIC-CHORD-FIBNEG.mp3`, `PUBLIC-FORWARD-INVERSE-FIBNEG.mp3`, `PUBLIC-SYMPHONY-FIBNEG.mp3`: Fibonacci pitches and negative arms

- **What you hear.** The same three layouts with the Fibonacci integers as hertz: 55, 89, 144, 233, 377, 610, 987 and 1597 Hz, plus the "negative" arms. Lines **[measured on the mp3]**: chord: 55.0 Hz (0 dB), 89.0 (-7), 144.0 (-10), 82.5 (-11, 55 x 3/2), then a cluster at 958 to 1,065 Hz (about -19 to -21). Forward-inverse: 125.3, 93.1, 233.0, 89.0, 377.1, 55.0, 144.1, 82.5, 610.1, 958.2. Symphony: 89.0 (0 dB), 55.0 (-1), 143.9 (-3), 377.0 (-4), 233.0 (-4), 82.5 (-5), 610.0 (-6), 125.3 (-9), 93.1 (-10), 958.2 (-10). The 958 to 1,065 Hz lines sit around the 987 Hz Fibonacci pitch; I did not separate whether they come from gating sidebands, the conjugate arm or the swell.
- **Why they are here.** Joseph asked that the Fibonacci numbers be used as actual frequencies, that the golden-ratio convergents 3/2, 5/3, 8/5, 13/8 be the intervals, and that the song also be sent "negative".
- **How they were made.** Fibonacci integers are already audible, so they are not octave-shifted. (55 Hz is also A1 in equal temperament; that is a public coincidence and is not treated as a detection.) The negative has three parts: a polarity-inverted copy (applied once; a pure sine's invert equals a pi phase flip, so doing both would cancel the negative and return the voice to positive); a descending ladder, the same pitches in reverse, i.e. the inverted-ratio series 2/3, 3/5, 5/8, 8/13; and a conjugate arm built on psi = -1/phi = -0.618, with pitches 33.992, 55.005, 88.997, 144.002, 232.999, 377.001, 609.9995 and 987.0003 Hz, and a sign flip on the phase. Since phi x psi = -1 and phi + psi = 1, each pitch f beats against f x |psi|: f = 55 gives 21.008 Hz, f = 89 gives 33.995 Hz.
- **Tests they went through.** The golden test (tuner-lock and anti-lock arms, section 4.2) and the Fibonacci/negative test (section 4.2).
- **Results and limits.** Positive plus its exact invert cancels: -275.65 dB in the audio buffer and -632.09 dB on the focus grid. That is ordinary linearity. In the field model, positive alone and negative alone are identical (mean displacement 0.30 m); positive plus conjugate raises the mean field intensity from 39.84 to 45.61 (beats) and gives mean displacement 0.9675 m with a maximum of 5.8197 m; 0 survivors (n = 162,000, threshold 6.9545).
- **Open ideas.** The model is linear, so it cannot tell a Fibonacci chord from any other chord of the same band. Whether a nonlinear medium would "care" is outside this low-amplitude public protocol.


**Listen and look.** Play: `PUBLIC-CHORD-FIBNEG.mp3` (60 s); `PUBLIC-FORWARD-INVERSE-FIBNEG.mp3` (60 s); `PUBLIC-SYMPHONY-FIBNEG.mp3` (60 s).

![Spectrogram of the chord with Fibonacci pitches and negative arms.](../figures/spectrogram-CHORD-FIBNEG.png)

*Spectrogram of the chord with Fibonacci pitches and negative arms.* (`figures/spectrogram-CHORD-FIBNEG.png`)

![Spectrogram of the crab canon on the Fibonacci / negative-arm material.](../figures/spectrogram-FORWARD-INVERSE-FIBNEG.png)

*Spectrogram of the crab canon on the Fibonacci / negative-arm material.* (`figures/spectrogram-FORWARD-INVERSE-FIBNEG.png`)

![Spectrogram of the symphony with Fibonacci pitches (F-numbered lines) and negative arms.](../figures/spectrogram-SYMPHONY-FIBNEG.png)

*Spectrogram of the symphony with Fibonacci pitches (F-numbered lines) and negative arms.* (`figures/spectrogram-SYMPHONY-FIBNEG.png`)

### 3.5 `PUBLIC-COMPOSE-EQUATION.mp3` and `PUBLIC-COMPOSE-EQUATION-INVERSE.mp3`: the written musical equation

- **What you hear.** 60 s, stereo, peak -3.2 dBFS **[measured on the mp3]**. The loudest lines are the same in both files: 372.5 Hz (0 dB, four times the 93.12 Hz tonic, from the harmonica), 610.1 (-4), 143.9 (-4), 186.2 (-5), 88.9 (-5), 232.9 (-5), 987.1 (-5), 377.1 (-5), 52.1 (-5), 55.9 (-6). The Fibonacci voices F10 to F16 are 55, 89, 144, 233, 377, 610 and 987 Hz.
- **Why it is here.** The song was also written as an equation, so that anyone can regenerate it and so that "anything else in the file" has a precise meaning: the residual. The equation also holds the pieces that were added later: the T/phi delayed canon, a harmonica, a visible-light-to-audio map (220 Hz x 750 nm / lambda), spectral-line voices (H, Na, O III, Cs, HI) and peaking filters at M42 line frequencies.
- **How it was made.** `MUSICAL-EQUATION.md` gives the formula and all 29 listed sine voices with amplitude, pan rate and decay constant. Seed 4460, 44,100 Hz, 60 s, 0.5 s fade, -3 dBFS normalisation. Five additional tones (41, 72, 56, 72 and 52 Hz) are chosen inputs, not measured values.
- **The inverse.** The inverse file is exactly the forward file with the sign flipped. Decoded from the two mp3s, the sample-by-sample correlation is -1.0 and the sum is exactly zero **[measured on the mp3]**, so their magnitude spectra are identical, as the list above shows.
- **Tests it went through.** The residual line search (one unblinded look), the odd-feature finder, the independent blind replication and the blind-injection rehearsal (section 4.3).
- **Results and limits.** See 4.3. A spectrogram is in `SPECTROGRAM-COMPOSE-EQUATION.png`.
- **Open ideas.** A different renderer (a second synthesiser from the same equation) would test whether the equation is complete as written.


**Listen and look.** Play: `PUBLIC-COMPOSE-EQUATION.mp3` (60 s); `PUBLIC-COMPOSE-EQUATION-INVERSE.mp3` (60 s).

![Spectrogram of the written musical equation, forward.](../figures/spectrogram-COMPOSE-EQUATION.png)

*Spectrogram of the written musical equation, forward.* (`figures/spectrogram-COMPOSE-EQUATION.png`)

![Spectrogram of the written musical equation, inverse.](../figures/spectrogram-COMPOSE-EQUATION-INVERSE.png)

*Spectrogram of the written musical equation, inverse.* (`figures/spectrogram-COMPOSE-EQUATION-INVERSE.png`)

![The original spectrogram of the equation rendering, kept from the first release.](SPECTROGRAM-COMPOSE-EQUATION.png)

*The original spectrogram of the equation rendering, kept from the first release.* (`SPECTROGRAM-COMPOSE-EQUATION.png`)

### 3.6 `PUBLIC-BAO-REWIND.mp3`: a rewind-and-replay of a clustering test

- **What you hear.** 22 s, mono. Pitches 110 to 880 Hz. The track is labelled in its metadata as a sonification of mock arrays with a deterministic mapping and no measurement: rewind 0 to 8 s, hold 8 to 10 s, replay 10 to 18 s, residual scan 18 to 22 s. Broad lines **[measured on the mp3]**: 140.8 Hz, 73.0, 370.7, 211.5, 147.6.
- **Why it is here.** The idea behind the track: if you "rewind" the matter in the universe back toward its starting positions, a leftover pattern in the replay might show what is hidden. The published method of that kind is baryon-acoustic-oscillation (BAO) reconstruction.
- **How it was made.** A twin of the reconstruction was run on mock catalogues, and the steps were mapped to pitch. The real BOSS catalogue and its random sets are staged but the reconstruction was **not run**.
- **Tests it went through.** BAO-REWIND (look-elsewhere: 6 anisotropy bins, local z for 3-sigma global 3.51).
- **Results and limits.** An injected +50 percent sphere was **not recovered**: z = 1.8 at the true centre. The residual tails were non-Gaussian. This is a failure of the rewind twin to find a planted signal, reported as such. No finding on real data exists.
- **Open ideas.** Run the real BOSS reconstruction; test why the planted sphere is missed (smoothing scale, bin size, or the twin itself).
- **Hold-lever test (sonification design, not a physics measurement).** The hold was raised in five pre-registered steps (offset 0, +1, +1.5, +2, +3 octaves) and in a 36 s lever/fader track where the hold slides up and down and the arms follow. The residual-scan ping cluster (times, count, and, to a fraction of a semitone on average, pitches) stayed fixed. A short-window pitch picker was unstable on two pulses, so the pre-registered formal box is unclear; the scan waveform itself matches the original scan at correlation 0.9999 or above. Write-up: `../science-notes/HOLD-LEVER-TEST.md`. The audio is in this folder as `PUBLIC-BAO-HOLD-*.mp3`.


**Listen and look.** Play: `PUBLIC-BAO-REWIND.mp3` (22 s).

![Annotated spectrogram of BAO-REWIND: rewind (0-8 s), hold (8-10 s), replay (10-18 s) and residual scan (18-22 s). The two slides make the V-shaped "arms".](../figures/spectrogram-BAO-REWIND.png)

*Annotated spectrogram of BAO-REWIND: rewind (0-8 s), hold (8-10 s), replay (10-18 s) and residual scan (18-22 s). The two slides make the V-shaped "arms".* (`figures/spectrogram-BAO-REWIND.png`)

![Speech-like windows: where the sound most resembles talking (green windows; dashed box = best window when none passes). The first panel pair is BAO-REWIND.](../figures/speech-segments-markers.png)

*Speech-like windows: where the sound most resembles talking (green windows; dashed box = best window when none passes). The first panel pair is BAO-REWIND.* (`figures/speech-segments-markers.png`)

### 3.6A The hold-lever tracks (`PUBLIC-BAO-HOLD-0-ARMS-UP.mp3` to `PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3`, and `PUBLIC-BAO-HOLD-LEVER-FADER.mp3`)

- **What you hear.** Five 22 s mono steps, and one 36 s lever/fader track, all 128 kb/s. In the original V the hold sits low and the two slides angle up from it. Raising the hold first flattens the arms, then tips them downward. The 36 s track is that seesaw running continuously, two cycles in 32 s, with the same residual-scan chatter in the last 4 s. The scan pings do not ride the arms.
- **Why they are here.** Joseph asked whether the top-right residual-scan cluster would stay fixed if the hold were raised, and for a lever/fader track in which the hold slides and the arms swing with it, as a sound picture of a pivot with see-sawing arms.
- **How they were made.** The published mapping was reconstructed (the baseline matches `PUBLIC-BAO-REWIND.mp3` at correlation 1.0, lag 0). Only the hold's frequency scale was changed; the residual-scan formula was not. Offsets and the metric were written down and committed (`2583435`) before any of these files was rendered.
- **Tests they went through.** The hold-lever test itself (`../science-notes/HOLD-LEVER-TEST.md`).
- **Results and limits.** The scan is data-tied (it stays fixed while the arms move). This is a sonification design test, not a physics measurement. The pre-registered formal box is unclear because of a few short-window pitch picks and a single-bin hold control; those are limits of the pickers. No claim about the real sky.


**Listen and look.** Play: `PUBLIC-BAO-HOLD-0-ARMS-UP.mp3` (22 s); `PUBLIC-BAO-HOLD-1-LEVEL.mp3` (22 s); `PUBLIC-BAO-HOLD-2-ARMS-DOWN-1.5.mp3` (22 s); `PUBLIC-BAO-HOLD-3-ARMS-DOWN-2.mp3` (22 s); `PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3` (22 s); `PUBLIC-BAO-HOLD-LEVER-FADER.mp3` (36 s).

![The five hold steps stacked: as the hold rises the arms go from up, to level, to down, while the residual-scan pings stay put. Sonification design test, not a physics measurement.](../figures/hold-lever-stacked-steps.png)

*The five hold steps stacked: as the hold rises the arms go from up, to level, to down, while the residual-scan pings stay put. Sonification design test, not a physics measurement.* (`figures/hold-lever-stacked-steps.png`)

![Step 0 (offset 0): arms angle up, as in the original track.](../figures/spectrogram-BAO-HOLD-0-ARMS-UP.png)

*Step 0 (offset 0): arms angle up, as in the original track.* (`figures/spectrogram-BAO-HOLD-0-ARMS-UP.png`)

![Step 1 (+1 octave): arms close to level.](../figures/spectrogram-BAO-HOLD-1-LEVEL.png)

*Step 1 (+1 octave): arms close to level.* (`figures/spectrogram-BAO-HOLD-1-LEVEL.png`)

![Step 2 (+1.5 octaves): arms start to slope down.](../figures/spectrogram-BAO-HOLD-2-ARMS-DOWN-1.5.png)

*Step 2 (+1.5 octaves): arms start to slope down.* (`figures/spectrogram-BAO-HOLD-2-ARMS-DOWN-1.5.png`)

![Step 3 (+2 octaves): arms slope further down.](../figures/spectrogram-BAO-HOLD-3-ARMS-DOWN-2.png)

*Step 3 (+2 octaves): arms slope further down.* (`figures/spectrogram-BAO-HOLD-3-ARMS-DOWN-2.png`)

![Step 4 (+3 octaves): steepest downward arms.](../figures/spectrogram-BAO-HOLD-4-ARMS-DOWN-3.png)

*Step 4 (+3 octaves): steepest downward arms.* (`figures/spectrogram-BAO-HOLD-4-ARMS-DOWN-3.png`)

![The 36 s lever/fader track: the hold slides up and down like a fader and the arms see-saw with it.](../figures/spectrogram-BAO-HOLD-LEVER-FADER.png)

*The 36 s lever/fader track: the hold slides up and down like a fader and the arms see-saw with it.* (`figures/spectrogram-BAO-HOLD-LEVER-FADER.png`)

### 3.7 `PUBLIC-STEM-BAO-NOTE.mp3`: the sound-horizon note

- **What you hear.** 6 s, mono. A decaying note at 320.3 Hz with harmonics 1 to 7 **[measured on the mp3]**: 320.3 Hz (0 dB), 960.8 (-11, n = 3), 1,601.5 (-14, n = 5), 640.7 (-16, n = 2), 2,242.2 (-17, n = 7), 1,281.2 (-22, n = 4), 1,921.8 (-25, n = 6). Odd harmonics are louder.
- **Why it is here.** The baryon acoustic scale is the "pitch" of the early universe: a sound wave that travelled until the universe became transparent. Whittle's "Big Bang Acoustics" transposed that by about 50 octaves; this stem does it by 64.
- **How it was made.** The fundamental compression has a period of 2 x eta_* in conformal time. With eta_* = 279.765 Mpc, that period is 5.7591e16 s, a frequency of 1.7364e-17 Hz. Shifted up 64 octaves it is 320.305 Hz, nearest to E, 49.7 cents flat. Harmonic n has weight (1/n) x (1 + 0.5 x (-1)^(n+1)), so baryon loading boosts the odd ones. Fitted sound horizon in the same file: 147.05 Mpc (the "about 150 Mpc" figure is right to about 2 percent).
- **Tests it went through.** None on the audio. The twin behind it fitted public DESI and BOSS BAO tables with an approximate compressed-CMB prior; DR2 BAO plus CMB prefers w0-wa at 2.1 sigma against DESI's own 3.1 sigma with the full likelihood. Ours is an approximation and is not a replication.
- **Results and limits.** It is a note, with an analogy to the acoustic scale. It is not a measurement.


**Listen and look.** Play: `PUBLIC-STEM-BAO-NOTE.mp3` (6 s).

![Spectrogram of the sound-horizon note: 320.3 Hz and its harmonics, decaying.](../figures/spectrogram-STEM-BAO-NOTE.png)

*Spectrogram of the sound-horizon note: 320.3 Hz and its harmonics, decaying.* (`figures/spectrogram-STEM-BAO-NOTE.png`)

### 3.8 `PUBLIC-TRACK-MOON-SONG.mp3`: the Apollo 12 impact, sped up

- **What you hear.** 20 s, mono, **22.05 kHz** sample rate (not 44.1) **[measured on the mp3]**. Broad energy 108 to 280 Hz: 121.9 Hz, 196.8, 108.6, 280.3.
- **Why it is here.** "The Moon in the song." The Apollo 12 lunar module was crashed into the Moon on Nov 20, 1969, and the surface seismometer rang for a long time. The track plays that real record time-compressed by 270: audible frequency = real frequency x 270, real band 0.2 to 3.3 Hz, window -15 to +75 minutes around the impact (90 min / 270 = 20 s).
- **Tests it went through.** MOON-SONG (look-elsewhere 12 trials, local z 3.69): the impact coda lasts 1,110 s above twice the pre-impact noise; the peak 30-s rms is 70 counts against 6.6 before (11 times). Periodicity of 6,637 catalogued events: peaks at 13.6, 27.5, 14.8 and 29.6 days (tidal, explained) and at 203 days (near the literature value, which is from memory and unverified); no unexplained period claimed.
- **Results and limits.** The spectral-line detector on this data false-flags 3 of 8 nulls, so it is not trusted and no line claims are made. The first detection rule failed (6 of 8) and was replaced; the replacement still fails, which is why that module is listed as a failure of the detector, not a lunar result.


**Listen and look.** Play: `PUBLIC-TRACK-MOON-SONG.mp3` (20 s).

![Spectrogram of the Apollo 12 impact record, sped up 270 times.](../figures/spectrogram-TRACK-MOON-SONG.png)

*Spectrogram of the Apollo 12 impact record, sped up 270 times.* (`figures/spectrogram-TRACK-MOON-SONG.png`)

![Where the static and the bass buzz come from: waveform, modulation spectrum, band power and the clipping check.](../figures/static-bass-buzz-diagnosis.png)

*Where the static and the bass buzz come from: waveform, modulation spectrum, band power and the clipping check.* (`figures/static-bass-buzz-diagnosis.png`)

### 3.9 The five 12-second solos

- **`PUBLIC-STEM-BIG-SMALL-12s.mp3`** (stereo). The sum of the HI line, the Cs-133 line, H-alpha and H-beta: a "big" cosmic hydrogen line next to "small" laboratory atomic lines. Lines under 2,500 Hz **[measured on the mp3]**: 251.4 Hz (0 dB) and 339.4 (-2), which are H-alpha and H-beta mapped by 220 Hz x 750 nm / lambda, and their octaves 502.8 (-9) and 678.8 (-11). The HI line (5,418 Hz) and Cs-133 line (4,383 Hz) are above that range.
- **`PUBLIC-STEM-BUBBLES-12s.mp3`** (stereo). A Minnaert bubble chorus: the resonance of a bubble of radius R is about 3.26 / R hertz (R in metres), and the notes are chosen from the pool tones. Strongest line 141.0 Hz, then 55.2 (-19), 528.1 (-22), 220.0 (-23), 89.0 (-24). Bubbles are here because the inventor's own sketches use bubbles; no design is given.
- **`PUBLIC-STEM-ELEMENT-CHORD-12s.mp3`** (stereo). NIST-class lines of H, O, Si, He and Au mapped with exact ratios. Lines **[measured on the mp3]**: 251.4, 339.4, 280.8, 422.5, 2,246.0, 406.6 Hz, all within 1 dB, then silence at -81 dB.
- **`PUBLIC-STEM-HARMONICA-12s.mp3`** (stereo). A just-intonation harmonica on the folded 5.82 Hz tonic. Ratios to 93.12 Hz **[measured on the mp3]**: 186.2 (x2), 209.5 (x9/4), 232.8 (x5/2), 248.3 (x8/3), 279.3 (x3), 310.4 (x10/3), 349.2 (x15/4), 372.5 (x4), 558.8 (x6), 139.9 (x3/2). Blow and draw alternate at 0.25 Hz, a rhythm value only. Harmonics are exact because the ratios are small integers; they are the harmonics asked for in the dent protocol ("harmonica harmonics across the dent").
- **`PUBLIC-STEM-MIST-12s.mp3`** (stereo). Cloud-chamber percussion using the published sea-level muon flux scaled to a stated 100 cm^2 area, as a rhythm, not a measurement. Mostly low-frequency, 29 to 100 Hz, not tonal.

These solos were not run through any test on their own. They are the pieces of the full equation, kept separate so a reader can hear them one at a time. **A level note:** the README says the tracks peak about -3 dBFS; the five 12-second solos decode to 0.0 to +0.1 dBFS **[measured on the mp3]**, which is mp3 overshoot on a normalised file and can clip on some players. Lower the volume or re-render if that matters.


**Listen and look.** Play: `PUBLIC-STEM-BIG-SMALL-12s.mp3` (12 s); `PUBLIC-STEM-BUBBLES-12s.mp3` (12 s); `PUBLIC-STEM-ELEMENT-CHORD-12s.mp3` (12 s); `PUBLIC-STEM-HARMONICA-12s.mp3` (12 s); `PUBLIC-STEM-MIST-12s.mp3` (12 s).

![BIG-SMALL solo: the "big" hydrogen line (5,418 Hz) and Cs-133 line (4,383 Hz) next to the "small" H-alpha and H-beta lines (251.4 and 339.4 Hz), gated once per second.](../figures/spectrogram-STEM-BIG-SMALL-12s.png)

*BIG-SMALL solo: the "big" hydrogen line (5,418 Hz) and Cs-133 line (4,383 Hz) next to the "small" H-alpha and H-beta lines (251.4 and 339.4 Hz), gated once per second.* (`figures/spectrogram-STEM-BIG-SMALL-12s.png`)

![BUBBLES solo: the Minnaert bubble chorus.](../figures/spectrogram-STEM-BUBBLES-12s.png)

*BUBBLES solo: the Minnaert bubble chorus.* (`figures/spectrogram-STEM-BUBBLES-12s.png`)

![ELEMENT-CHORD solo: spectral lines of H, O, Si, He and Au mapped to audible pitch.](../figures/spectrogram-STEM-ELEMENT-CHORD-12s.png)

*ELEMENT-CHORD solo: spectral lines of H, O, Si, He and Au mapped to audible pitch.* (`figures/spectrogram-STEM-ELEMENT-CHORD-12s.png`)

![HARMONICA solo: just-intonation harmonics on the 93.12 Hz tonic.](../figures/spectrogram-STEM-HARMONICA-12s.png)

*HARMONICA solo: just-intonation harmonics on the 93.12 Hz tonic.* (`figures/spectrogram-STEM-HARMONICA-12s.png`)

![MIST solo: cloud-chamber percussion with a mist bed (the rain or waterfall sound).](../figures/spectrogram-STEM-MIST-12s.png)

*MIST solo: cloud-chamber percussion with a mist bed (the rain or waterfall sound).* (`figures/spectrogram-STEM-MIST-12s.png`)

![Every ping in the five 12-second solos, detected from the mp3 and compared with the schedule in the equation (the "radar" beeps).](../figures/ping-raster-12s-stems.png)

*Every ping in the five 12-second solos, detected from the mp3 and compared with the schedule in the equation (the "radar" beeps).* (`figures/ping-raster-12s-stems.png`)

---

### 3.10 All tracks together: overlays and the space maps

These pictures put every track's pings and sounds in one place. The sky and distance maps use real catalogue positions and distances. The white-side maps are a **HYPOTHESIS** layer drawn from the sketch note's geometry; they carry real computed residuals, but the white side itself is not a measured thing. Details: `../science-notes/PING-MAP.md`.

![All tracks overlaid on one time-frequency plot: spectral ridges and pings.](../figures/everything-overlay-time-frequency.png)

*All tracks overlaid on one time-frequency plot: spectral ridges and pings.* (`figures/everything-overlay-time-frequency.png`)

![The same, stacked track by track.](../figures/everything-stacked-time-frequency.png)

*The same, stacked track by track.* (`figures/everything-stacked-time-frequency.png`)

![Sky map, our side: sources with real sky positions (Mollweide), each marked with the sound it became.](../figures/space-sky-our-side.png)

*Sky map, our side: sources with real sky positions (Mollweide), each marked with the sound it became.* (`figures/space-sky-our-side.png`)

![The same sources against distance, log scale, from catalogue values.](../figures/space-distance-ladder.png)

*The same sources against distance, log scale, from catalogue values.* (`figures/space-distance-ladder.png`)

![The same sources in 3D, with log distance.](../figures/space-3d-log-distance.png)

*The same sources in 3D, with log distance.* (`figures/space-3d-log-distance.png`)

![White-side mirror map (HYPOTHESIS): the points mirrored through the sketch geometry, carrying the real rounding residuals and negative values.](../figures/space-white-side-mirror.png)

*White-side mirror map (HYPOTHESIS): the points mirrored through the sketch geometry, carrying the real rounding residuals and negative values.* (`figures/space-white-side-mirror.png`)

![Our side and the white side overlaid (HYPOTHESIS layer on top of real positions).](../figures/space-overlay-our-plus-white.png)

*Our side and the white side overlaid (HYPOTHESIS layer on top of real positions).* (`figures/space-overlay-our-plus-white.png`)

![The white side stacked above our side, as in the sketch (HYPOTHESIS layer).](../figures/space-stacked-white-over-our.png)

*The white side stacked above our side, as in the sketch (HYPOTHESIS layer).* (`figures/space-stacked-white-over-our.png`)

![The residuals alone: equal-temperament cents, Fibonacci conjugate arm, voice polarity, mp3 against wav, BAO slice. Real computed values only.](../figures/residuals-white-side-panel.png)

*The residuals alone: equal-temperament cents, Fibonacci conjugate arm, voice polarity, mp3 against wav, BAO slice. Real computed values only.* (`figures/residuals-white-side-panel.png`)

![Illustration, HYPOTHESIS, not data: interlocking halves, our side and the white side, with the gravity nucleus and three entanglement links.](../figures/illustration-interlocking-sides.png)

*Illustration, HYPOTHESIS, not data: interlocking halves, our side and the white side, with the gravity nucleus and three entanglement links.* (`figures/illustration-interlocking-sides.png`)

### 3.11 Science figures that travel with the guides

These two are not tied to a track but are part of the same release.

![Feeding test twin: how small a per-split energy shortfall each lab platform could detect. A sensitivity curve, not a result about nature.](../figures/feeding-test-sensitivity.png)

*Feeding test twin: how small a per-split energy shortfall each lab platform could detect. A sensitivity curve, not a result about nature.* (`figures/feeding-test-sensitivity.png`)

![Hidden-force atlas (draft): published exclusion limits for hidden-force couplings against range.](../science-notes/hidden-force-atlas/HIDDEN-FORCE-ATLAS.png)

*Hidden-force atlas (draft): published exclusion limits for hidden-force couplings against range.* (`science-notes/hidden-force-atlas/HIDDEN-FORCE-ATLAS.png`)


---

## 4. Tests, with numbers, mapped to what they test

### 4.1 Focal-surround: the space around the dent

- **What it asks.** In a linear low-amplitude time-reversal model, does a coherent in-tune drive focus on the pre-declared dent, and does anything ring-shaped or drifting appear around it that shuffled, detuned or phase-scrambled controls do not show?
- **Model.** A band-limited 3D time-reversal sum of 40 wave vectors (Fibonacci-sphere directions, wavelengths 0.5 to 2.0 m, equal amplitudes), aimed at (6, 0, 0) m in an R = 10 m frame, c = 343.2 m/s. Tuned: phases aligned at the focus at t = 0.
- **Sampling.** Measured tuned-focus transverse FWHM = 0.48 m, which is the grid spacing. A 15 x 15 x 15 box (3,375 points, extent 3.36 m), radial rings at 0, 0.48 ... 3.36 m and layers at -1.44 ... +1.44 m, extended to where the field has fallen to about 1.15 times the mean intensity on an 8 m shell (that background mean is 43.23). 16 phase steps.
- **Look-elsewhere.** n = 324,000, local z threshold 7.0515 for a global 5 sigma.
- **Results (mean / max displacement of the peak from the dent, m).** Tuned forward 0.30 / 0.48; tuned inverse 0.30 / 0.48; forward plus inverse 0.4344 / 3.1108; boxcar gate in phase 0.30 / 0.48; gate out of phase 0.30 / 0.48; detuned by 10 K of water path 0.30 / 0.48. Controls: phase-scrambled mean 3.9085; 3D shuffle mean 1.3675; null mean 2.638 with sd 1.970. **Survivors: 0.**
- **Reading.** The tuned peak stays on the dent to within one grid step. Detuning and gating do not move it on this grid. This is Fink 1997 and Draeger and Fink 1997, not a detection.
- **Dead end disclosed.** An earlier one-dimensional "shuffle" control only permuted mode indices and still focused, so it was not a control. It was replaced by a 3D shuffle that permutes the wave-vector directions, which does destroy the focus.

### 4.2 Golden ratio and Fibonacci/negative arms

- **Convergent residuals to phi** (cents above or below phi; never zero): 3/2 -131.14, 5/3 +51.27, 8/5 -19.40, 13/8 +7.44, 21/13 -2.84, 34/21 +1.08, 55/34 -0.41, 89/55 +0.16, 144/89 -0.06. A tuner can lock exactly to a convergent but not to phi.
- **Golden focal-surround.** Same grid, 8 time steps, n = 270,000, threshold 7.0261. Tuner-lock targets 3/2 to 55/34 and phi itself give mean displacement 0.24 to 0.30 m. The golden-angle wave-vector set and the rational-angle control give the same numbers to the printed digits (mean 0.30 m, peak intensity 1284.9653), so **the model cannot distinguish them**. **Survivors: 0.**
- **Anti-lock table (does phi spacing avoid beats?).** Mean fractional miss of gate releases from beat maxima, 8 releases each: phi voices with phi-timed releases 0.245; phi voices with 3/2-timed 0.2682; 3/2 with 3/2 0.26; 3/2 voices with phi-timed 0.25; 5/3 with 5/3 0.2917; 8/5 with phi-timed 0.2789. A smaller number means more lock-prone. The all-phi arm is the **smallest**, not the largest, so this small table does not support the "anti-lock" expectation. With 8 releases per row it is also not a significance test. This is a dead end, not a finding.
- **Fibonacci/negative focal-surround.** n = 162,000, threshold 6.9545, 0 survivors. Conditions (mean / max displacement m): positive alone 0.30 / 0.48; negative alone (polarity invert) 0.30 / 0.48; positive plus exact invert 5.8197 / 5.8197 with zero field (this is the cancellation, so there is no peak to locate); conjugate alone 0.18 / 0.48; positive plus conjugate 0.9675 / 5.8197; descending ladder 0.18 / 0.48; detuned 0.30 / 0.48.
- **Golden-ratio window-scan coincidence test.** Global p = 0.455 (null).

### 4.3 The audio as data: residual search, odd-feature finder, replication

- **Residual.** r(t) = s_measured(t) - s_model(t), where s_model is the equation. The search (frozen before unblinding, one look) is a one-sided rFFT of a Hann-windowed residual against a median-smoothed noise floor. Controls: silent, phase-shuffled surrogate, a detuned model (each frequency shifted 15 cents), random lines or notches.
- **Numbers.** n = 661,500 trials, local z threshold 7.1502. The residual rms is 8.809e-06 against a mix rms of 0.08496, i.e. about 80 dB down. 4,123 candidates were flagged. They are explained as a Gaussian threshold applied to exponentially distributed periodogram bins plus 16-bit rounding lines; later, undithered quantisation distortion was confirmed by a dither re-test, and the full-mix residual is clean. Injected weak sinusoids were recovered 8 of 8 at every SNR from 0.25 to 8.
- **Odd-feature finder** (thresholds frozen first): z flag 5.0, 5 flags, 0 unexplained by the model.
- **Independent replication** (own code, blind, a second analysis): 0 candidates for anything new; every flag had an ordinary cause (16-bit rounding of repeating or drifting waveforms, rounding of fading tails, one exact sign-flipped file). Full-length search recovers a steady sine of about 0.064 sigma (about -125 dBFS peak) in about 75 to 88 percent of cases; block-level limits 0.29 to 0.54 sigma (-106 to -112 dBFS). Two sample-entropy cells failed confirmation (p = 0.18, 0.08). One earlier label ("-596 dB") could not be reproduced in any of 288 formula combinations and is not quoted.
- **Blind-injection rehearsal** (twin key): 0 false alarms in 356 background trials, 100 percent efficiency at or above 1 times the effective minimum detectable level.
- **Fixes disclosed.** A circular "outside" proxy was found to be void and every conclusion drawn from it was withdrawn; the replacement image-source model gave 0 flags. A truncating 16-bit quantizer was replaced by rounding with dither. An exact cancellation between two voices at 72 Hz was found and kept as a deliberate "still point" stem. A first droplet test used the wrong template and was withdrawn.
- **Forward plus inverse overlay.** In a linear system the two cancel exactly. Here the sum of the two compose mp3s is exactly zero.

### 4.4 The dent-region cup fit

- **What it asks.** Taking the leftover points (what remains after the known-physics twin) from the branches of the working test set that were marked as dent-related, does a cup-shaped well show up, and does it deepen under a drive built from harmonic-locked subsets, more than in off-dent, day-like and random controls?
- **Template.** Phi(x) = A / sqrt(1 + (x/w)^2), A < 0 a cup, fitted on a centred index after sorting by a smoothed force. A public analogy.
- **Final version (r2) results.** Dent region, n = 1,896: depth A = -0.08041, width w = 0.04956, SE 0.08468, z = -0.9496, r^2 = 0.000295, so a shallow cup consistent with noise. The same recipe off-dent, n = 13,900: A = +0.01695 (z = +2.003, a mild hill, not a cup). Drive subset, n = 317: mean force -0.1012 (z = -1.76); off-dent control -0.02548 (z = -0.44); day-like control, n = 632: +0.02138 (z = +0.52); the whole dent set: mean -0.01361 (z = -0.59). Harmonic-locked subsample, n = 271: A = +0.1443 (z = +1.19) against a random subsample of the same size: A = -0.126 (z = -0.40). 8 trials, threshold 5.387. **Survivors: 0. The cup does not deepen coherently and it does not hold up against controls.**
- **A survivor that was an artefact (kept on record).** The first version (r1) reported 1 survivor with a drive depth of z about -29. It had resampled the dent points with weights that favoured already-negative values, which makes any negative number look like a deep cup. It was withdrawn and replaced by r2, in which subsets are tagged only and not reweighted. r1 is kept, marked as withdrawn.
- **Limits of this test.** The day-like and night-like and other drive tags in this test were deterministic stand-ins taken from the point index; they were not measured conditions and not a physical drive. The test can say "the leftover points show no cup"; it cannot say anything about driving a real dent.

### 4.5 What the tests cannot say

A simulation or twin only knows the rules put into it, so none of these tests can discover a force. The cavity model has sound, not space-time. The cup is a template. Zero survivors in a linear model may be trivial by construction (open question 6 in `../science-notes/SCIENCE-NOTES-DEC4-5.md`). The reason the tests were still run is that a pre-registered, public null is the thing a reviewer can check.

---

## 5. Side stories and dead ends

- **A leftover empty row.** The Saturn row stays empty rather than inventing a note.
- **Two Perseus derivations.** Section 2.
- **The inverse is not mysterious.** The inverse compose file is the forward file with the sign flipped. Anyone summing them gets silence; that is a check of the file, not an effect.
- **The "dent" word.** It names a point in the acoustic model, a cup-shaped template, and an idea. The guide keeps them apart on purpose.
- **Three side modules.** BAO rewind (did not recover its planted signal), Moon (a detector that false-flags), and a cup test whose first positive was an artefact. All three are reported as failures of the method, not discoveries.

## 6. How to reproduce

1. Take every frequency and its source from `PUBLIC-VOICES.json`. Do not substitute values.
2. Octave-map by integer powers of two only, except the Fibonacci pitches, which are already audible.
3. Build the sum in `MUSICAL-EQUATION.md` (the gate, swell, orbital pans, ping train at 0.00309 Hz x 2^9, harmonica, T/phi canon, filters, -3 dBFS normalisation, seed 4460).
4. Invert by multiplying by -1 once.
5. Run the focus-and-surround and the frozen residual search from `../science-notes/PUBLIC-METHOD.md` and `PUBLIC-METHOD-ADD-EQUATION.md`, and report survivors including zero.

The generator scripts are not part of this folder. The numeric result files named in the notes (`FOCAL-SURROUND`, `GOLDEN`, `FIB-NEG`, the dent-region fit, the residual search) are also not included; the numbers in this guide are copied from them.


## 7. Noise, leftovers and honesty

This section collects every noise floor, leftover, near-miss, withdrawn result, miss, control that could not be told apart, small-sample caveat and unverified citation that belongs to the songs and the dent tests. Nothing here is upgraded into a detection. Wider module leftovers are in `../science-notes/STORY-GUIDE.md`.

### Noise floors (from the noise budget and the residual search)

- Quantization, 16-bit uniform: the budget lists an rms of about 8.6e-6 of full scale (LSB / sqrt(6)), at a peak of -3 dBFS. The unblinded residual of the compose has rms 8.808883434393506e-06 against a mix rms of 0.08496232577808426 (about 80 dB down), which matches that floor.
- Numerical / float64 rounding: expected far below quantization. A positive sine plus its exact invert cancels to -275.65 dB in the audio buffer and -632.09 dB on the focus grid.
- Sampling: 44,100 Hz, 60 s, analytic sines (no interpolation). The Moon track is the exception, at 22.05 kHz.
- Thermal / Johnson noise: listed for a future lab readout, not added to the digital files.
- Environmental / room noise: not added to the digital compose. Earth modes are voices, not a noise floor.
- Spectral leakage: Hann-window sidelobes in the residual FFT, folded into the independent-bin count (taken conservatively as n/4) and into the injection-recovery curve.
- Look-elsewhere thresholds used on the song tests: focal-surround local z 7.0515 (n = 324,000); golden 7.0261 (n = 270,000); Fibonacci/negative 6.9545 (n = 162,000); residual line search 7.1502 (n = 661,500). Across the whole run, 15,063 trials (excluding a 360,000-bin axion-like family) give local z 5.22 for 3-sigma global and 6.61 for 5-sigma global.
- Background mean intensity on the 8 m shell of the field model: 43.226907. The grid stops where the tuned ring has fallen to about 1.15 times that.
- Independent replication (full-length line search): a steady sine is recovered at about 0.064 sigma (about 5.6e-7 of full scale, about -125 dBFS peak) in about 75 to 88 percent of cases. Block-level limits 0.29 to 0.54 sigma (-106 to -112 dBFS).
- Bench-twin noise inputs (leak drift 1e-3, room noise -59 dB, repeatability 1 to 3 percent) are assumed, not measured. Twin minimum-detectable values could move by about 3 times either way.

### Leftovers and near-miss candidates, and their fate

- Residual line search, one unblinded look: 4,123 candidates flagged. They are explained as a Gaussian threshold applied to exponentially distributed periodogram bins, plus 16-bit rounding lines. A later dither re-test confirmed undithered quantization distortion; the full-mix residual is clean. Injected lines were recovered 8 of 8 at every tested SNR from 0.25 to 8. No leftover is claimed as a signal.
- Odd-feature finder (thresholds frozen first): z flag 5.0; 5 flags; 0 unexplained by the model.
- Independent replication: 0 candidates for anything new. Every flag had an ordinary cause (16-bit rounding of repeating or drifting waveforms, rounding of fading tails, one exact sign-flipped file). Two sample-entropy cells failed confirmation (p = 0.18 and 0.08) and are not candidates. One earlier label ("-596 dB") could not be reproduced in any of 288 formula combinations and is not quoted.
- Forward plus inverse on the focal-surround grid: mean displacement 0.4344 m, maximum 3.1108 m in one phase step, annular-maximum fraction 0.125, local z of the mean displacement -1.119. That did not survive look-elsewhere correction (threshold 7.0515). Finite-N time-reversal side lobes can make a ring-shaped maximum without a new effect.
- An exact cancellation between two voices at 72 Hz was found and kept as a deliberate "still point" stem, not as a detection.
- Blind-injection rehearsal: 0 false alarms in 356 background trials; 100 percent efficiency at or above 1 times the effective minimum detectable level.

### Withdrawn artefacts and broken controls

- Dent-region cup fit, first version (r1): 1 "survivor" with a drive depth of z about -29. That number came from resampling points with weights that favoured already-negative values. It was withdrawn. The fair repeat (r2), tagged only and not reweighted, has 0 survivors (8 trials, threshold 5.387). Dent-wide well depth A = -0.08041, z = -0.9496, r^2 = 0.000295, n = 1,896, consistent with noise. r1 is kept on record as withdrawn.
- A circular "outside" proxy was found to be void; every conclusion drawn from it was withdrawn. The replacement image-source model gave 0 flags.
- A one-dimensional "shuffle" control only permuted mode indices and still focused, so it was not a control. It was replaced by a 3D shuffle of wave-vector directions (mean displacement 1.3675 m, against 0.30 m tuned).
- A truncating 16-bit quantizer was replaced by rounding with dither.
- A first droplet-injection test used the wrong template and was withdrawn.

### Misses, and controls that could not be told apart

- BAO rewind: an injected +50 percent sphere was not recovered (z = 1.8 at the true centre). Residual tails were non-Gaussian. The real BOSS reconstruction was not run.
- Golden-angle wave-vector set and the rational-angle control gave the same printed numbers (mean displacement 0.30 m, peak intensity 1,284.9653). The linear model cannot tell them apart.
- A 10 K water-path detune, and an out-of-phase boxcar gate, also left the peak on the 0.48 m grid (mean 0.30 m, max 0.48 m) in the primary surround run, so on this grid those controls did not move the peak either.

### Small-sample caveats

- The golden anti-lock table used 8 releases per row. The all-phi arm had the smallest mean fractional miss (0.245), not the largest, which goes against the "anti-lock" expectation. That is a dead end on a small sample, not a finding.
- The dent-region day-like and night-like tags were deterministic stand-ins from the point index, not measured conditions.
- The 12-second stereo solos decode to about 0.0 to +0.1 dBFS, not -3 dBFS, so they can clip on some players.

### Unverified citations and two derivations

- In the sketch note, Addendum 4, the arXiv id 2409.03680 and the BICEP/Keck figure r < 0.036 were not confirmed in this pass and remain unverified.
- The Perseus row exists in two derivations about 1 percent apart (press-release arithmetic at +55 octaves, 120.096 Hz, versus the paper period at +57 octaves, 475.70 Hz). The track uses the first. The pitch is good only to about a semitone because the source says "about" twice.

## 8. Open questions this guide leaves for a reviewer

1. Is a zero-survivor result from a linear time-reversal model informative at all about a "dent", or trivial by construction?
2. Is a cup template on leftover residuals a meaningful way to look for a bend, or should that test be dropped?
3. What would a real-world acoustic check of the 0.48 m spot and the forward-plus-inverse side lobes need (array size, room)?
4. Is the all-phi arm's smaller fractional miss a real effect on a larger sample, or noise on 8 releases?
5. Which of the BAO twin's failures to recover a planted sphere belongs to the twin and which to the method?
6. Should the Perseus row follow the press arithmetic or the paper's period?

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).
