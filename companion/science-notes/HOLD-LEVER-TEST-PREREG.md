# HOLD-LEVER test: pre-registration

Status: pre-registered on 5 December 2026, before any hold-offset or lever-track audio was rendered. This file is the plan. Results go in `HOLD-LEVER-TEST.md` after the renders.

This is a **sonification design test**, not a physics measurement. It asks whether the residual-scan pings in `PUBLIC-BAO-REWIND.mp3` are tied to the mock-array data independently of the rewind/replay sweep, or whether they move when the sweep's hold is raised. Nothing here is a detection, and nothing is claimed about the real sky. The arrays are from a twin run on mock catalogues; the real BOSS reconstruction was not run.

Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).

## 1. What is being changed

The published track is a 66-partial comb (wavenumber k mapped to 110–880 Hz) that slides down by a factor of two over 0–8 s (rewind), holds for 2 s, slides back up over 10–18 s (replay), then plays a 4 s residual-scan (18–22 s). On a spectrogram the hold sits at the bottom and the two slides form arms that angle up from it, a V.

Only the **hold's frequency scale** is changed. The start of the rewind and the end of the replay stay at scale 1.0 (partials 110–880 Hz). The residual-scan formula is not changed (see section 4).

The hold scale in the original is 0.5 (one octave below the endpoints). Offsets below are measured from that original hold, in octaves: new hold scale = 0.5 × 2^(offset).

| Step | Offset from the original hold | Hold scale | Expected arm shape |
|---|---|---|---|
| 0 | 0 | 0.5 | V, arms up (the published track) |
| 1 | +1 octave | 1.0 | Level arms (hold at the same height as the endpoints) |
| 2 | +1.5 octaves | 0.5 × 2^1.5 = √2 ≈ 1.41421356237 | Arms slope down from the hold |
| 3 | +2 octaves | 2.0 | Steeper downward slope |
| 4 | +3 octaves (the more extreme step) | 4.0 | Steepest downward slope in this test |

Steps 0–4 keep the original timing: 8 + 2 + 8 + 4 = 22 s, 44,100 Hz, mono, fade 0.05 s, peak 0.7, 128 kb/s mp3.

## 2. The lever/fader track (pre-registered shape)

A 36 s track in which the hold slides up and down continuously and the arms follow, a seesaw motion.

- 0–32 s: four gestures of 8 s (rewind 3 s, hold 2 s, replay 3 s). Each rewind starts at scale 1.0 and meets the current hold scale; the hold follows that scale through its 2 s; the replay returns from the current hold scale to 1.0.
- The hold offset, in octaves above the original hold, is a sine of period 16 s:

  offset(t) = 1.5 + 1.5 × sin(2π t / 16), for t in 0–32 s.

  So the offset moves smoothly between 0 and +3 octaves (hold scale 0.5 to 4.0) and completes two full cycles in 32 s. During each 2 s hold the scale continues to follow this sine, so the hold itself slides, it is not a flat step.
- 32–36 s: the same 4 s residual scan as the original, with the same formula and the same data row, not scaled by the hold.
- Fade 0.05 s, peak 0.7, 44,100 Hz, mono, 128 kb/s mp3. Duration 36 s.

## 3. The metric (pre-registered)

**Question.** At each step, and in the last 4 s of the lever track, do the top-right residual-scan pings stay fixed, or do they move with the arms?

**How the cluster is measured** (the same way at baseline and at every step):

1. Take the scan segment: 18–22 s on the 22 s tracks; 32–36 s on the lever track.
2. Count and time: independent onset detector on the scan segment. Broadband envelope (absolute value of the analytic signal, smoothed over 10 ms). Peaks at least 20 percent of the segment's peak and at least 0.15 s apart. Record the number of onsets and their times in seconds from the start of the track.
3. Pitch of each onset: in an 80 ms window starting at the onset, take the magnitude spectrum (Hann, zero-padded to 16,384). In the band 150–800 Hz, record (a) the frequency of the highest bin and (b) the spectral centroid. Convert a shift to semitones as 12 × log2(f_step / f_baseline), using the highest-bin frequency.
4. Match onsets to the baseline cluster by order in time (onset 0 to onset 0, and so on). If the counts differ, report that and match by nearest time instead.
5. Report, for each step and for the lever-track scan: count, times, peak Hz, centroid Hz, Δt in milliseconds, Δf in Hz, and Δsemitones. Summaries: mean and maximum of |Δt|, |Δf| and |Δsemitones|.

**Positive control (the arms really moved).** In the 8–10 s hold of each 22 s track, measure the highest bin of the magnitude spectrum in 40–4,000 Hz over a 1.0 s window starting at 8.5 s. This frequency must scale as hold_scale / 0.5 relative to step 0, to within 1 percent. If it does not, the render is wrong and the scan result is not used.

**Verdict rule (declared before the renders):**

- **Data-tied (scan independent of the sweep).** Every step, and the lever-track scan, has 16 onsets; every |Δt| is under 20 ms; the mean |Δf| of the peak frequencies is under 8 Hz (one bin of a 0.125 s gate) and the maximum |Δf| is under 16 Hz.
- **Design artefact (scan moves with the arms).** The mean |Δsemitones| of the cluster is at least half of that step's hold offset (for example at least 12 semitones at the +2 octave step). In that case the scan is not independent of the sweep, and that fact is published as a limit of the sonification.
- **Unclear.** Anything in between is described as such, not forced into either box.

## 4. What is held fixed

The generator is a reconstruction of the original song-mapping script, checked against the published `PUBLIC-BAO-REWIND.mp3` before this plan was written: same length (22.0 s), lag 0, correlation 1.0 after mp3 encoding. The reconstruction uses the same 66 k-modes, the same 110–880 Hz map, the same contrast-to-amplitude rule (partial amplitude = max(wiggle − 0.85, 0)), the same rewind/hold/replay morph, and the same residual-scan formula:

- row = mean over the 96 vertical bins of the absolute value of mock residual slice 48 (96 × 96);
- row stretched to 0–1;
- scan = env × sin(2π (220 + 440 × env) t) × (sin(2π × 4 t) > 0).

That formula does not take the hold scale as an input. The test is whether the *rendered sound* of the scan stays fixed when only the hold scale changes. The scan formula is not edited for this test. The compact array file `hold-lever/bao_rewind_song_arrays.npz` holds only the k-modes, the pre- and post-reconstruction spectra, and slice 48, which is what the song uses.

## 5. Files that will be written after the renders (not part of this commit)

- `companion/music/PUBLIC-BAO-HOLD-0-ARMS-UP.mp3` through `PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3`
- `companion/music/PUBLIC-BAO-HOLD-LEVER-FADER.mp3`
- spectrograms and a stacked comparison in `companion/figures/`
- `companion/science-notes/HOLD-LEVER-TEST.md` (results and verdict)
- a row in `companion/music/SONG-GUIDE.md`

## 6. Link to the "seesaw" picture (plain wording)

Joseph's earlier idea, written in the science notes as a hypothesis, is that a broad dent can be widened and see-sawed to make waves. This test is an illustration in sound of a related picture, not a test of that idea in physics: the hold is the pivot, and the two arms (rewind and replay) see-saw as the pivot is raised or lowered. The lever/fader track is that motion running continuously. No claim is made that the mock-array song is a measurement of a dent or of a wave in space.
