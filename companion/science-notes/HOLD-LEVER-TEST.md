# HOLD-LEVER test: results

Status: the plan in `HOLD-LEVER-TEST-PREREG.md` was committed as `2583435` on 5 December 2026, **before** any hold-offset or lever-track audio was rendered. This file is the result of that plan. It is a **sonification design test, not a physics measurement**. Nothing here is a detection, and nothing is claimed about the real sky.

Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).

## 1. The generator

The published generator script is not in this repository. It was reconstructed from the original song-mapping script (66-partial comb, k mapped to 110–880 Hz, rewind 0–8 s from scale 1.0 to 0.5, hold 8–10 s at 0.5, replay 10–18 s back to 1.0, residual scan 18–22 s). The compact array file `hold-lever/bao_rewind_song_arrays.npz` holds only the k-modes, the pre- and post-reconstruction spectra, and residual slice 48, which is what the song uses. Those arrays come from the twin run on mock catalogues; the real BOSS reconstruction was not run.

A baseline render at hold scale 0.5, encoded as a 128 kb/s mp3, was compared with the published `../music/PUBLIC-BAO-REWIND.mp3` before the pre-registration was written: same length (22.0 s), lag 0, correlation 1.0. The reconstruction is a faithful copy of the published track. The step-0 file `../music/PUBLIC-BAO-HOLD-0-ARMS-UP.mp3` is the same render (correlation 1.0 with the published track, confirmed again after the renders).

The residual-scan formula was not edited: env from the absolute-value row of slice 48, pitch 220 + 440 × env hertz, gated by sin(2π × 4 t) > 0. It does not take the hold scale as an input.

## 2. What was rendered (after the pre-registration commit)

| File | Duration | Hold |
|---|---|---|
| `../music/PUBLIC-BAO-HOLD-0-ARMS-UP.mp3` | 22 s | offset 0, scale 0.5, V with arms up |
| `../music/PUBLIC-BAO-HOLD-1-LEVEL.mp3` | 22 s | offset +1 octave, scale 1.0, level arms |
| `../music/PUBLIC-BAO-HOLD-2-ARMS-DOWN-1.5.mp3` | 22 s | offset +1.5 octaves, scale √2, arms slope down |
| `../music/PUBLIC-BAO-HOLD-3-ARMS-DOWN-2.mp3` | 22 s | offset +2 octaves, scale 2.0, steeper down |
| `../music/PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3` | 22 s | offset +3 octaves, scale 4.0, steepest down |
| `../music/PUBLIC-BAO-HOLD-LEVER-FADER.mp3` | 36 s | hold follows 1.5 + 1.5 sin(2π t / 16) octaves on 0–32 s; scan 32–36 s |

Figures: `../figures/spectrogram-BAO-HOLD-0-ARMS-UP.png` through `spectrogram-BAO-HOLD-4-ARMS-DOWN-3.png`, `../figures/spectrogram-BAO-HOLD-LEVER-FADER.png`, and the stacked comparison `../figures/hold-lever-stacked-steps.png`. Numbers: `hold-lever/measure.json`. Code: `hold-lever/render_hold_lever.py`, `hold-lever/measure_hold_lever.py`, `../figures/make_hold_lever_figs.py`.

## 3. Positive control: the arms did move

The pre-registered control takes the highest bin of the hold (8.5–9.5 s, 40–4,000 Hz). It passed at step 1 (146.02 Hz against 146.69 Hz expected, error 0.46 percent) and failed at steps 2, 3 and 4, because a second hold line that was already as loud as the first at step 0 (140.64 Hz and 73.35 Hz, both 0 dB) becomes the global maximum once it is scaled up. That is a limit of picking a single global peak, not a failed render.

A line-by-line check of the six loudest step-0 hold lines, each scaled by (hold scale)/0.5, finds a matching peak within 0.5 percent at every step (all 6 of 6 pass the 1 percent rule at steps 1, 2, 3 and 4). The hold, and therefore the arms, moved as pre-registered. The stacked spectrogram shows the V opening to a flat line and then inverting.

## 4. The scan cluster (the pre-registered metric)

Onsets: 16 in every scan, including the lever track. Times on the 22 s tracks agree with step 0 to at most 0.045 milliseconds (mean absolute shifts 0.001 to 0.007 ms). On the lever track the scan starts at 32 s instead of 18 s, as pre-registered, so the absolute times are 14 s later; relative to the start of the scan they agree to at most 7.3 ms (mean 0.48 ms). All of those are under the 20 ms rule.

Peak-frequency shifts against step 0, using the pre-registered 80 ms window and the highest bin in 150–800 Hz:

| Step | Mean \|Δf\| (Hz) | Max \|Δf\| (Hz) | Mean \|Δsemitones\| | Max \|Δsemitones\| | Formal box (pre-registered rule) |
|---|---|---|---|---|---|
| 1 (+1 octave) | 2.86 | 37.68 | 0.090 | 0.836 | Unclear (max \|Δf\| above 16 Hz) |
| 2 (+1.5) | 4.37 | 37.68 | 0.157 | 1.079 | Unclear (same) |
| 3 (+2) | 4.54 | 37.68 | 0.162 | 1.079 | Unclear (same) |
| 4 (+3) | 18.84 | 261.09 | 1.035 | 15.652 | Unclear (mean and max \|Δf\| above the cuts) |
| Lever scan | 12.28 | 72.67 | 0.356 | 1.984 | Unclear (max \|Δf\| above 16 Hz) |

Twelve to fourteen of the 16 pulses have Δf = 0.0 Hz at every 22 s step. The pulses that break the 16 Hz cap are the same ones whose pitch is poorly determined in a short window: pulse 11 sits on the 800 Hz edge of the pre-registered band (799.4 Hz at step 0, 761.7 Hz at the later steps, 37.7 Hz), and pulse 15 in step 4 jumps from 177.6 Hz to 438.7 Hz. Pulse 15 was already messy at baseline (peak 177.6 Hz, centroid 471.8 Hz). If the scan had followed the hold, the whole cluster would have moved by 12, 18, 24 or 36 semitones. The mean shift is 0.09 to 1.0 semitones, far below the "design artefact" floor of half the hold offset.

A supplementary check, not part of the pre-registered rule: the 4 s scan waveform, amplitude-normalised, has correlation 0.999997, 0.999987, 0.999983, 0.999978 and 0.999902 with the step-0 scan at steps 1, 2, 3, 4 and the lever track. The scan is the same signal to that precision. The leftover from 1 is the global peak-normalisation of each track (the louder hold slightly rescales the scan) and, for the lever track, the 16-bit then mp3 chain.

## 5. Verdict

**The residual-scan pings are data-tied: they stay fixed while the arms swing.** The scan is drawn from the mock residual slice and is independent of the sweep. That is a property of this sonification, not a measurement of the sky. The scan pulses staying fixed is true by construction in the generator (the scan does not take the hold as an input), so the test confirms that the code behaves as designed, not anything about the sky.

The pre-registered formal box is **unclear**, because a few short-window peak-frequency picks exceed the 16 Hz cap, and because the single-bin hold control did not pass at every step. Those are limits of the pre-registered pickers, not evidence that the cluster moved with the arms. The design-artefact box is not met at any step. The count, the times, the mean semitone shift, the line-by-line hold check and the scan-waveform correlations all say the same thing: the arms move, the scan does not.

## 6. The seesaw picture, in plain words

Joseph's earlier idea, written in the science notes as a hypothesis, is that a broad dent can be widened and see-sawed to make waves. This test is an illustration in sound of a related picture, not a test of that idea in physics. The hold is the pivot. Raising the pivot flattens the arms and then tips them downward; the lever/fader track is that seesaw running continuously, two cycles in 32 s, with the same residual scan at the end. No claim is made that the mock-array song is a measurement of a dent or of a wave in space.

## Display note: pings look brighter after step 0 (added 2026-12-05)

Joseph noticed that from step 1 onward the scan pings, and the gold lines, look brighter in the spectrograms. The audio does not change: the scan's RMS level (-34.1 dBFS) and peak (-21.8 dBFS) are identical in every step and in the lever track. The change is in the display. Each spectrogram sets its colour scale from its own brightest bin (vmax = image max, 70 dB range). At step 0 the sweep holds the brightest bin (-41.9 dB). As the hold rises, the gliding tones move faster across STFT bins, so their brightest bin falls (-46.4 to -48.6 dB), the scan's brightest bin (-44.0 dB) becomes the image max, and the whole scale shifts about 2 dB. The pings stay put in time, pitch and loudness; only the colour scale moves. A fixed vmax across steps removes the effect.
