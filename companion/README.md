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
  music/            listening copies (mp3), the musical-equation text, input-frequency table
  science-notes/    hypothesis notes, method and write-up, ruled-out list, hidden-force atlas
  posts/            draft social-post text (a draft only; nothing was posted)
```

## Guides

Two guides explain what each item is, why it was made, how, which tests it went through, the exact results, side stories, dead ends and open hypotheses:

- `music/SONG-GUIDE.md`: every track, the "dent" and how the songs were used in the tests.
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
| `WHEEL-PORTAL-SKETCH-NOTE.md` | sketch hypothesis (two sides, rings, "atom cross") with Addendums 1 to 5, each mapped to published precedents |
| `STORY-GUIDE.md` | guide to every item in this folder: big picture, side stories, dead ends, open hypotheses |
| `PUBLIC-WRITEUP.md`, `PUBLIC-METHOD.md`, `PUBLIC-METHOD-ADD-EQUATION.md` | plain-language write-up and the pre-registered test method |
| `RULED-OUT.md`, `LOOK-ELSEWHERE.md` | every no-hit result and every look-elsewhere trial count |
| `hidden-force-atlas/` | draft map of published hidden-force limits (write-up, figure, data tables, digitiser scripts) |

### posts/
| File | What it is |
|---|---|
| `X-POST-DRAFT.txt` | draft post text only; it has not been posted |

## Status

Draft, for review. The ideas are the author's hypotheses, written with an AI assistant; the checks, numbers and citations are in the notes so a reviewer can verify or reject them.
