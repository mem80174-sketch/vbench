# PING-MAP: what the sounds in the universal-song tracks are made of

Status: PARTIAL (first pass). Sections 1-3 are measured from the published mp3 files with the scripts in `../figures/` (`stems.py`, `stems_fig.py`, `make_ping_map.py`). Labels: **[measured]** = computed from the mp3; **[code]** = from `MUSICAL-EQUATION.md` / `MUSICAL-EQUATION-PARAMS.json`; **HYPOTHESIS** = Joseph's sketch ideas, not tested. Nothing here is a detection.

## 1. The five 12-second stems: rain or waterfall with radar beeping

Joseph hears rain or a waterfall with radar-like beeping, "as if locating something". Every ping was detected from the mp3 (band envelope peaks) and compared with the schedule in the equation. Figure: `../figures/ping-raster-12s-stems.png` (all five stacked on one 12 s axis, each ping labeled with its source). Data: `../figures/stems_ping_data.json`.

| Stem | Pings in 12 s | Interval mean, sd, CV | Ping pitch | Noise bed | Ping is... |
|---|---|---|---|---|---|
| MIST | 20 scheduled, 19 detected (the 0.01 s one sits at the file edge) | 0.6000 s, 0.00005 s, CV 0.00009 (steady) **[measured]** | 3,500 Hz click carrier (lines 3,478-3,521 Hz) | Broadband, strongest 29-500 Hz (within about 6 dB), falling to about -14 dB by 8-16 kHz; this is the "rain/waterfall" hiss **[measured]** | Production clock with a data-scaled rate: the sea-level muon flux (about 1 per cm^2 per minute) x a stated 100 cm^2 = 100/min = 1.6667 Hz, used as a rhythm only **[code]**. Times are a fixed grid, not measured events |
| BUBBLES | 14 | 0.73 s, 0.82 s, CV 1.14 (irregular, Poisson-like) **[measured vs schedule; every one rises 2.7x to 10x in its note band]** | 55, 89, 144, 220, 233, 377, 528 Hz notes (loudest long-term line 141 Hz) | None (no hiss layer) | Production: seeded random onset times (numpy default_rng 4460+11); pitches come from the pool tones (Fibonacci 55/89/144/233/377 plus 220 and 528 Hz); the Minnaert law f = 3.26/R sets the bubble size, not the timing |
| BIG-SMALL | 11 per line, all four lines together | 1.000 s, 0.000 s, CV 0.00 (steady) | 5,418.4 Hz (HI 21 cm), 4,383.4 Hz (Cs-133), 251.4 Hz (H-alpha), 339.4 Hz (H-beta) | None (sines only) | Production clock on data pitches: every voice is multiplied by the 1 s gate (open 0.5 s of each 1.0 s, exponential tail), so each line re-attacks once a second. This is the closest thing to "radar beeping": a 5.4 kHz and a 4.4 kHz beep every second |
| ELEMENT-CHORD | 0 | n/a | 251.4, 339.4, 280.8, 422.5, 2,246.0, 406.6 Hz (steady) | None | No pings: six steady lines, no gate (loudness varies 3.9 dB peak-to-peak across the body) |
| HARMONICA | 5 blow/draw switches | 2.003 s, 0.040 s, CV 0.020 (steady) | Chord changes on 93.12 Hz x just-intonation ratios (139.9-558.8 Hz) | None | Production: blow/draw alternation at 0.25 Hz (a rhythm value only, per the equation). Soft switches, not clicks |

Reading it honestly: the "locating" feeling is the MIST click grid (a metronome at 1.67 Hz) plus the BIG-SMALL 1 s beeps, both perfectly regular, so they feel like a radar sweep. The BUBBLES pings are irregular because they are random numbers. No ping in the five stems is a measured astronomical event; only the pitches (and the muon rate scale for MIST) come from data.

## 2. Speech-like features (Joseph hears talking)

Method: 25 ms frames, cepstral-envelope peaks in 300-3000 Hz (2-4 peaks, F1 300-1000 Hz, F2/F1 1.2-3.5) on frames that are periodic at 70-300 Hz; the envelope modulation spectrum 0.5-30 Hz (syllable share = 3-8 Hz); score = formant fraction x syllable share, over 2 s windows. Controls: synthetic vowels (score 0.446), white noise (0.000). Figures: `../figures/spectrogram-*.png`.

Mean score by track **[measured]**: BAO-REWIND 0.019 (max 0.171 in the window starting 18 s, the residual scan), MIST stem 0.006 (max 0.016 at 10 s), BUBBLES stem 0.001, COMPOSE-EQUATION (and inverse) 0.001, every other track 0.000, MOON-SONG 0.000 (max 0.006).

Verdict: no track is speech-like on these measures (the best is 0.171 against 0.446 for real vowel-like synthetic speech, and only in short windows). BAO-REWIND's 18-22 s scan is the nearest: gated bursts at 4-16 Hz with stepped pitch, which the ear can group like syllables. Likely cause: auditory pareidolia (hearing voices in noise and rhythmic tones is common and well documented). Context: real stellar sonifications exist (asteroseismology of solar-like stars, and NASA Chandra sonifications of the Perseus cluster and other objects), and they are made by mapping data to sound, as here.

## 3. Low-end buzz, clipping, glides (measured; Moon Song and BAO Rewind first)

| Track | Peak dBFS | Samples >= 0.999 | Share of power below 150 Hz | Kurtosis (>1 kHz) | Notes |
|---|---|---|---|---|---|
| BAO-REWIND | -3.56 | 0.0% | 19.9% | 28.7 | Impulsive scan (18-22 s); glide share of strong ridge pixels only 0.4% (steps, not smooth glides) |
| MOON-SONG (22.05 kHz mono, 128 kb/s mp3) | -2.42 | 0.0% | 16.3% | 351.8 | Crest factor 30.2 dB. Raw seismic data: 110 of 35,775 samples (0.31%) sit at the 10-bit floor; 60 of them at 17.33-17.36 s of the track. 4.8% of power lies above the real Nyquist (894 Hz) of the source data: spectral images from the 12.3x upsampling, plus mp3 coding |
| CHORD / FORWARD-INVERSE / SYMPHONY | -3.0 | 0.0% | 84-87% | 2.9-5.5 | Strong 32 Hz envelope beating between equal-loudness low tones: the "buzzy bass" |
| MIST stem | -2.97 | 0.0% | 18.2% | 26.4 | Click grid: impulsive, 57.5% of power at 2-8 kHz (clicks) |

Verdict on "broken bass speaker": no mp3 clips (0.0% of samples at or above 0.999; peaks -2.4 to -3.6 dBFS in the long tracks). The five 12 s stems decode to 0.0 to +0.1 dBFS in the SONG-GUIDE (mp3 overshoot), and that can clip on some players. A buzz therefore comes from beating (32 Hz) and impulsive content (Moon crackle, BAO scan), or from the player, not from clipping stored in the files.

Reading of the figures for the other requested items (sky maps, white-side layer, everything overlay, static diagnosis, yin-yang illustration) is in the PNG titles under `../figures/`.

## 4. Not yet written in this pass

- Sound-elements table with every track (sections above cover the stems, speech, and the low-end/clipping numbers only).
- Addendum 7 (white side; rounding residuals, negatives, inverse nucleosynthesis, white-side breakdown table with limits), STORY-GUIDE section, DOI verification, PDF rebuild.
