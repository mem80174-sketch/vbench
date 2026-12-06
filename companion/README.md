# Companion material: music and hypothesis notes

**Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).**

This folder is a **companion** to the `vbench` toolkit. It is **not part of the `vbench` package and not part of the JOSS paper** (`paper.md`); it is excluded from the installed package and from source distributions. It is here so a reviewer can read and hear the wider project the toolkit grew out of, and judge the software separately.

## How to read it

- **Every idea in these notes is labeled a HYPOTHESIS.** Each one is paired with the closest published precedent and, where possible, a way real data could test it. Nothing here claims new physics.
- **A simulation cannot discover new physics.** A computer model only knows the rules put into it. The toolkit's four-number scoring (PAPER / WORST / NORMAL / BEST) varies engineering parameters only, never physical constants. Models can show whether an instrument could see an effect; only real experiments and real data can show whether the effect exists.
- Results that found nothing are reported as limits, not hidden (see `science-notes/RULED-OUT.md` and `science-notes/LOOK-ELSEWHERE.md`).
- Some files name working files that are not included here (for example WAV masters, a video, generator scripts, twin result tables). Only the files listed below are in this folder.

## Layout

```
companion/
  README.md
  music/            listening copies (22 mp3), track index, the musical-equation text, input-frequency table
  figures/          spectrograms, ping and space maps, overlays, and the scripts and numbers behind them
  science-notes/    hypothesis notes, method and write-up, ruled-out list, hidden-force atlas, hold-lever and feeding tests
  posts/            draft social-post text (a draft only; nothing was posted)
```

## Guides

Two guides explain what each item is, why it was made, how, which tests it went through, the exact results, side stories, dead ends and open hypotheses:

- `music/SONG-GUIDE.md`: every track, the "dent" and how the songs were used in the tests, with each track's spectrogram and the space maps.
- `music/TRACKS.md`: one-table index of all 22 mp3 files with length, format, size, what each is and its figure.
- `science-notes/STORY-GUIDE.md`: the science notes, the hidden-force atlas, the sketch and its addenda, and the draft post.

## How to listen

Open any `.mp3` in `music/` in a normal audio player. The tracks are mono or stereo, 44.1 kHz (the Moon track is 22.05 kHz), and the long tracks peak about -3 dBFS (the five 12-second solos decode near 0 dBFS, so keep the volume moderate). They are stacked mid and high tones and can sound bright on headphones, so start at a moderate volume. The orbital pans and Shepard–Risset strands are written for headphones.

Suggested order:

1. `PUBLIC-CHORD.mp3`: the in-tune chord built from published frequencies.
2. `PUBLIC-FORWARD-INVERSE.mp3`: a crab canon (forward plus time-reversed) with a quieter interval inversion.
3. `PUBLIC-SYMPHONY.mp3`: the full arrangement, including published "cosmic voices", a percussion pulse and a schematic GW150914 chirp.
4. `PUBLIC-CHORD-FIBNEG.mp3`, `PUBLIC-FORWARD-INVERSE-FIBNEG.mp3`, `PUBLIC-SYMPHONY-FIBNEG.mp3`: later versions with Fibonacci pitches and negative (conjugate) arms.
5. `PUBLIC-COMPOSE-EQUATION.mp3` and `PUBLIC-COMPOSE-EQUATION-INVERSE.mp3`: a rendering of the written musical equation (`music/MUSICAL-EQUATION.md`, parameters in `MUSICAL-EQUATION-PARAMS.json`), forward and inverse. `SPECTROGRAM-COMPOSE-EQUATION.png` shows its spectrogram.
6. `PUBLIC-BAO-REWIND.mp3`, `PUBLIC-TRACK-MOON-SONG.mp3`, `PUBLIC-STEM-BAO-NOTE.mp3`: sonifications tied to the BAO-REWIND and MOON-SONG tests described in the science notes.
7. Short 12-second solos: `PUBLIC-STEM-BIG-SMALL-12s.mp3`, `PUBLIC-STEM-BUBBLES-12s.mp3`, `PUBLIC-STEM-ELEMENT-CHORD-12s.mp3`, `PUBLIC-STEM-HARMONICA-12s.mp3`, `PUBLIC-STEM-MIST-12s.mp3`.
8. The hold-lever tracks: `PUBLIC-BAO-HOLD-0-ARMS-UP.mp3` to `PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3` (five 22 s steps as the hold is raised) and `PUBLIC-BAO-HOLD-LEVER-FADER.mp3` (36 s, the hold slides like a fader and the arms see-saw).

Every input frequency and its published source is listed in `music/PUBLIC-VOICES.json`. These sonifications do not replace the official NASA, Chandra or LIGO renderings of the same data.

## File list

### music/
| File | What it is |
|---|---|
| `PUBLIC-CHORD.mp3`, `PUBLIC-FORWARD-INVERSE.mp3`, `PUBLIC-SYMPHONY.mp3` | first public tracks (60 s) |
| `PUBLIC-CHORD-FIBNEG.mp3`, `PUBLIC-FORWARD-INVERSE-FIBNEG.mp3`, `PUBLIC-SYMPHONY-FIBNEG.mp3` | later tracks with Fibonacci pitches (60 s) |
| `PUBLIC-COMPOSE-EQUATION.mp3`, `PUBLIC-COMPOSE-EQUATION-INVERSE.mp3` | musical-equation rendering, forward and inverse |
| `PUBLIC-BAO-REWIND.mp3`, `PUBLIC-TRACK-MOON-SONG.mp3`, `PUBLIC-STEM-BAO-NOTE.mp3` | test-linked sonifications |
| `PUBLIC-STEM-BIG-SMALL-12s.mp3`, `PUBLIC-STEM-BUBBLES-12s.mp3`, `PUBLIC-STEM-ELEMENT-CHORD-12s.mp3`, `PUBLIC-STEM-HARMONICA-12s.mp3`, `PUBLIC-STEM-MIST-12s.mp3` | 12 s solos |
| `PUBLIC-BAO-HOLD-0-ARMS-UP.mp3` ... `PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3`, `PUBLIC-BAO-HOLD-LEVER-FADER.mp3` | hold-lever steps (22 s each) and the lever/fader track (36 s) |
| `TRACKS.md` | index of every mp3: length, format, size, what it is, its figure |
| `SPECTROGRAM-COMPOSE-EQUATION.png` | spectrogram of the equation rendering |
| `MUSICAL-EQUATION.md`, `MUSICAL-EQUATION-PARAMS.json` | the written musical equation and its parameters |
| `PUBLIC-VOICES.json` | input frequencies with published sources and octave maps |
| `PUBLIC-AUDIO-MAP.json` | track metadata (the WAV masters it names are not included) |
| `README-COMPOSE-EQUATION.md` | listening notes for the equation tracks |
| `SONG-GUIDE.md` | per-track guide: why, how, tests, results, open ideas |

### science-notes/
| File | What it is |
|---|---|
| `SCIENCE-NOTES-DEC4-5.md` | hypotheses, tests with exact numbers, comparison with published limits, open questions for a reviewer |
| `WHEEL-PORTAL-SKETCH-NOTE.md` | sketch hypothesis (two sides, rings, "atom cross") with Addendums 1 to 9, each mapped to published precedents |
| `STORY-GUIDE.md` | guide to every item in this folder: big picture, side stories, dead ends, open hypotheses |
| `PUBLIC-WRITEUP.md`, `PUBLIC-METHOD.md`, `PUBLIC-METHOD-ADD-EQUATION.md` | plain-language write-up and the pre-registered test method |
| `RULED-OUT.md`, `LOOK-ELSEWHERE.md` | every no-hit result and every look-elsewhere trial count |
| `PING-MAP.md` | every ping and sound element measured from the mp3s, and the sky, distance and white-side (HYPOTHESIS) maps |
| `HOLD-LEVER-TEST-PREREG.md`, `HOLD-LEVER-TEST.md`, `hold-lever/` | the BAO-REWIND hold-lever test: pre-registration, results, render and measurement code, numbers |
| `FEEDING-TEST-PREREG.md`, `FEEDING-TEST-RESULTS.md` | the feeding test (per-split energy shortfall): pre-registration and sensitivity-twin results |
| `hidden-force-atlas/` | draft map of published hidden-force limits (write-up, figure, data tables, digitiser scripts) |

### figures/
| File | What it is |
|---|---|
| `spectrogram-*.png` | one spectrogram per track (22) |
| `everything-overlay-time-frequency.png`, `everything-stacked-time-frequency.png` | all tracks overlaid and stacked |
| `space-sky-our-side.png`, `space-distance-ladder.png`, `space-3d-log-distance.png` | real sky positions and distances of the sources behind the sounds |
| `space-white-side-mirror.png`, `space-overlay-our-plus-white.png`, `space-stacked-white-over-our.png`, `residuals-white-side-panel.png`, `illustration-interlocking-sides.png` | white-side layer and illustration (HYPOTHESIS; residuals are real computed values) |
| `ping-raster-12s-stems.png`, `speech-segments-markers.png`, `static-bass-buzz-diagnosis.png` | pings, speech-like windows, static and buzz diagnosis |
| `hold-lever-stacked-steps.png`, `feeding-test-sensitivity.png` | hold-lever steps; feeding-test twin sensitivity |
| `*.py`, `*.json` | the scripts that made the figures and the numbers they measured |

### posts/
| File | What it is |
|---|---|
| `X-POST-DRAFT.txt` | draft post text only; it has not been posted |

## Status

Draft, for review. Licence: the audio, figures and notes in this folder are CC BY 4.0 (`../LICENSE-MEDIA.md`); the scripts are MIT (`../LICENSE`). The ideas are the author's hypotheses, written with an AI assistant; the checks, numbers and citations are in the notes so a reviewer can verify or reject them.
