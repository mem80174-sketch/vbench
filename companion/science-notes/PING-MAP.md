# PING-MAP: what the sounds in the universal-song tracks are made of, and how they map

Labels used throughout: **[measured]** = computed from the published mp3 files with the scripts in `../figures/`; **[code]** = taken from `../music/MUSICAL-EQUATION.md`, `MUSICAL-EQUATION-PARAMS.json`, `PUBLIC-VOICES.json` or the mock-array twin numbers in `../figures/ping_map_data.json`; **HYPOTHESIS** = Joseph's sketch ideas, not tested. Nothing here is a detection. The generator scripts for the tracks are not in this repository, so where a cause is read from the equation file and the audio but not from the generator, the text says so.

Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot).

## 1. What you hear, in Joseph's words, and what it is

Joseph hears (1) sonar or radar sweeps, echo and pings, (2) static like a nearly broken bass speaker, (3) musical notes and tones, (4) a radio-knob tuning sound in one song, (5) something like talking, (6) wind and breathing with a static hum, and (7) rain or a waterfall with radar beeping in the 12-second solos. Each one was traced to a layer of the code or to the data. Short answers:

- **Pings and clicks** are clocks: a fixed grid or a seeded random schedule. Only the rate or the pitch comes from data.
- **The tuning-dial sound** is `PUBLIC-BAO-REWIND.mp3` (section 3).
- **The broken-bass buzz** has three separate causes in three places (section 4). None is clipping stored in the files.
- **Talking** is not found by the measurement (section 6). Auditory pareidolia is the likely reason.
- **Wind and breathing-like swell** are a noise layer (the MIST bed) and 10-second and 1-second level cycles (section 7). No modulation rate is a stand-in for the breathing-nucleus idea of Addendum 5.

## 2. Sound-elements table (all 16 original tracks; the six hold-lever renders are measured in `HOLD-LEVER-TEST.md`)

Columns: element, tracks, measured Hz or band, source in the code, data or production. "Data" means the number comes from a published measurement (octave-folded to audible range where stated). "Production" means a choice made in building the track (a clock, a seed, an envelope).

| Element | Tracks | Measured Hz or band | Source in the code | Data or production |
|---|---|---|---|---|
| Percussive pings (sonar-like clicks) | COMPOSE-EQUATION, COMPOSE-EQUATION-INVERSE | 2,000 Hz click, every 0.632 s (1.58208 Hz); band-envelope peak 7.4 times the median at scheduled times against 1.4 at random times; 76% of scheduled clicks above the random 95th percentile | Ping train of the equation: 0.00309 Hz x 2^9 = 1.58208 Hz, with accents on a set of indices | Production clock; its rate is an octave-scaled published value |
| Cloud-chamber clicks (radar-like beeps) | COMPOSE-EQUATION (-INVERSE), MIST stem | 3,500 Hz carrier (lines 3,478-3,521 Hz), every 0.6000 s, CV 0.00009 **[measured]**; 9.8 times median vs 2.2 random, 69% hit | Muon flux 1 per cm^2 per minute x a stated 100 cm^2 = 100/min = 1.6667 Hz | Production clock with a data-scaled rate |
| Decay clicks | COMPOSE-EQUATION (-INVERSE) | 1,200 Hz; in 60 s: U-238 1, U-235 5, K-40 5, Th-232 0 clicks; 2.8-3.0 times median vs 1.25 random | Seeded random (seed 4460), rates scaled from half-lives | Production random numbers with data-scaled rates |
| Bubble onsets | BUBBLES stem, COMPOSE-EQUATION | notes 55, 89, 144, 220, 233, 377, 528 (and 610 in the 60 s track) Hz; 14 onsets in 12 s, CV 1.14 | Minnaert law f = 3.26/R sets the bubble size; onset times seeded random (4460+11) | Production random times, pitches from the pool tones |
| One-second beeps | BIG-SMALL stem | 5,418.4 (HI 21 cm), 4,383.4 (Cs-133), 251.4 (H-alpha), 339.4 (H-beta) Hz, every 1.000 s | 1 s gate, open 0.5 s of each 1.0 s, exponential tail | Production clock on data pitches |
| Blow/draw switches | HARMONICA stem | chord changes every 2.00 s on 93.12 Hz ratios (139.9-558.8 Hz) | 0.25 Hz alternation, "a rhythm value only" | Production clock |
| Glide down an octave and back (the "rewind") | BAO-REWIND | spectral centroid 509 to 263 Hz over 0-8 s, back to 517 Hz at 17.8 s; lowest partial 142.7 Hz (0.5 s), 121 (4 s), 91.5 (6 s), 75.4 (7.8 s) | 66 partials (110-880 Hz) from mock-array k-modes; glide factor 1.0 to 0.5 over 0-8 s, hold 8-10 s, replay 0.5 to 1.0 over 10-18 s | Production sweep over mock-array (not real) data |
| Stepped hops, like turning between stations | BAO-REWIND scan, 18-22 s | 16 pulses every 0.25 s (modulation peak 4.0 Hz), pitches 261.8, 339.6, 315.6, 517.0, 311.9, 429.4, 415.5, 503.4, 473.2, 476.8, 302.1, 594.6, 399.4, 466.3, 484.8, 403.6 Hz; level -33.8 dBFS rms | Pitch from the absolute value of a mock-array residual slice (52.9% of its pixels are negative and are folded to positive) | Data-derived (mock) pitches, clocked at 4 Hz |
| Schematic chirp | SYMPHONY | 35 to 150 Hz sweep, labeled schematic | GW150914 published chirp range as a sweep | Production, schematic of published numbers |
| Beating low tones ("buzz") | CHORD, FORWARD-INVERSE, SYMPHONY (and the Fibonacci versions) | 60-150 Hz holds 84-87% of the power; envelope peak 32.2 Hz = 125.28 Hz - 93.12 Hz | Schumann 7.83 Hz and the 5.82 Hz tonic folded to 125.28 and 93.12 Hz, at equal loudness | Data (published frequencies, octave-folded); the beat is a consequence |
| Hard joins (pops) | BAO-REWIND at 8.0 s and 10.0 s | click bursts above 1 kHz; kurtosis 6,722 in 8-10 s, peak -3.6 dBFS | Glide stops and restarts with no fade at the hold edges | Production artefact |
| Impulsive crackle | MOON-SONG | kurtosis 351.8, crest factor 30.2 dB; 94.7% of power at 54-894 Hz; 4.8% above 894 Hz (upsampling images) | Apollo 12 seismic record, time-compressed and upsampled 12.3 times | Data (real seismometer record), compressed in time |
| Floor of the raw data at its limit | MOON-SONG | 110 of 35,775 raw samples (0.31%) at the 10-bit floor; 60 of them at 17.33-17.36 s of the track | The 10-bit seismic record clips at zero counts | Data limit, in the source, not in the mp3 |
| Broadband noise ("wind", "rain") | MIST stem; COMPOSE-EQUATION layer; MOON-SONG | MIST: strongest 29-500 Hz (within about 6 dB), -14 dB by 8-16 kHz; floor 46 dB below peak. MOON: floor 41 dB below peak. Every other track: floor 58 to 137 dB below peak (tonal) | Mist bed of the equation (FLOW and mist section) for MIST; seismic noise for MOON | Production noise (MIST); data noise (MOON) |
| Sub-20 Hz line | COMPOSE-EQUATION (-INVERSE) | 15.0 Hz line at the same level as the strongest line (0 dB); 9.1% of the power is below 20 Hz | Equation voice "15 Hz" (the 15/16 Hz constant) | Chosen tone. Small speakers cannot reproduce it cleanly and may rattle or distort |
| Slow swell, 10 s cycle (0.10 Hz) | CHORD, FORWARD-INVERSE, SYMPHONY (depth about 100%, level -39 to -12 dB); CHORD-FIBNEG 0.099 Hz (100%) | measured on the mono sum | Not documented in the repository files (generator not included) | Production envelope |
| Slow modulation, other | FORWARD-INVERSE-FIBNEG 0.128 Hz (32%), SYMPHONY-FIBNEG 0.130 Hz (42%), BUBBLES 0.128 Hz (32%, only 1.5 cycles in 12 s), HARMONICA 0.25 Hz (10%), MIST 0.54 Hz (2%), ELEMENT-CHORD 0.128 Hz (1.3%, none) | rate and depth of the strongest slow component, 0.05-1 Hz | HARMONICA: the blow/draw alternation. BUBBLES: clusters of bubbles. | Production |
| One-second level cycle | COMPOSE-EQUATION, BIG-SMALL | 0.998 Hz (depth 18%) and 0.995 Hz (34%) | The 1 s gate (open 0.5 s of each 1.0 s) | Production |
| Single event, not periodic | MOON-SONG, BAO-REWIND | 0.079 Hz (the impact and its decay over 20 s) and 0.07 Hz (one glide-and-return over 22 s): the whole-track shape, not a repeating rate | Apollo impact record; the BAO glide | Data (Moon) and production (BAO); not a periodic rate |
| Steady low tones ("hum"), in Hz | CHORD 125.3, 93.1, 114.4, 83.2, 135.2; CHORD-FIBNEG 55.0, 89.0, 144.0; SYMPHONY 93.1, 125.3, 119.8; SYMPHONY-FIBNEG 89.0, 55.0, 144.0; FORWARD-INVERSE 125.3, 93.1; COMPOSE-EQUATION 15.0, 143.9, 88.9, 52.1, 55.9, 41.1; BAO-REWIND 140.8, 72.9, 147.6; MOON-SONG 121.9, 108.6, 142.0; BUBBLES 141.0, 55.2; HARMONICA 139.9, 104.8, 116.4 | strongest lines below 150 Hz, by level | `PUBLIC-VOICES.json` (octave-folded Schumann, tonic, Crab, Vela), the Fibonacci voices (55, 89, 144 Hz), the equation voices | Mostly data (folded published frequencies) |
| Pure steady chord, no pings | ELEMENT-CHORD stem | 251.4, 339.4, 280.8, 422.5, 2,246.0, 406.6 Hz, level within 3.9 dB | H, O, Si, He and Au lines mapped by exact ratios | Data pitches, no clock |
| Single note | BAO-NOTE stem | 6 s, 150-500 Hz holds 82.7% of the power | One mode of the BAO twin | Data pitch |

Note on the breathing idea: Addendum 5 (the breathing nucleus) gives no rate and says no number is assumed, so none of the measured slow rates above (0.07-0.25 Hz, or 1 Hz) can be a stand-in for it. They are the song's own envelopes. A match to any of them would be coincidence. Rates are reported in Hz only.

## 3. BAO-REWIND: the radio-knob tuning, the buzz and the clipping (first and in depth)

Figure: `../figures/spectrogram-BAO-REWIND.png` (annotated) and the first panel pair of `../figures/speech-segments-markers.png`. Numbers: `../figures/bao_deep.json`.

**Plain summary.** The track is a comb of 66 partials (110-880 Hz) that slides down by an octave over 8 seconds ("rewind"), holds for 2 seconds, slides back up over 8 seconds ("replay"), and then plays 16 stepped pulses at four per second ("scan"). The sliding comb is the tuning-dial sound. The same comb, packed with partials a few hertz apart, is the buzz: adjacent partials beat. Two hard joins at 8.0 s and 10.0 s add clicks. There is no clipping.

- **The glide [measured].** The strongest partial moves 142.7 Hz (0.5 s), 121.1 (4 s), 91.5 (6 s), 75.4 (7.8 s): a drop by a factor of 0.53, matching the code's glide factor 1.0 to 0.5. The replay (10-18 s) mirrors it, 78.1 Hz at 10.5 s back to 158.8 at 17.8 s. During the hold (8-10 s) the lines stay at 72.7, 80.7 and 140.0 Hz. Because every partial slides by the same factor, the whole spectrum moves like a tuning dial. In a structure-tensor test only 0.38% of strong ridge pixels were oblique, because the partials are many thin parallel lines, not one bright sweep.
- **The scan [measured].** 16 pulses, one every 0.25 s, jump between 261.8 and 594.6 Hz with no order: the sound of stepping between stations. Level -33.8 dBFS rms, 11 dB under the rest.
- **The buzz [measured].** (1) Beating: neighbouring measured lines at 355-441 Hz are spaced by 5.3 to 5.4 Hz or by multiples of it (10.8, 16.1), and 140.0 and 148.0 Hz differ by 8.0 Hz. The envelope-modulation peaks of the whole track are 5.6, 6.0, 6.4, 8.0, 10.1 and 16.1 Hz, in that same range. In the hold the strongest low lines are 72.7 and 80.7 Hz (8.0 Hz apart) and 29.4% of the power is below 150 Hz, against 12.8% during the glides. (2) The joins at 8.0 s and 10.0 s are hard cuts, and the kurtosis above 1 kHz in 8-10 s is 6,722 (the whole track: 28.7).
- **One cause or two.** The tuning sound and the buzz share one cause, the sliding partial comb. The joins and the 4 Hz scan gating are separate production steps and add the clicks.
- **Clipping [measured].** Peak -3.56 dBFS (true peak -3.56 dBFS at 4 times oversampling), 0.0% of samples at or above 0.999, DC offset 4.7e-05, crest factor 20.0 dB, rms -23.5 dBFS. The hold edges peak at -3.6 dBFS. Nothing is clipped in the file. A phone speaker may distort the 55-150 Hz partials, which is a playback effect.
- **Data or production.** The 66 partials and the scan pitches come from a mock-array twin (not real BOSS data: the real reconstruction was not run), so the pattern is a deterministic mapping, not a measurement. The glide, hold, replay, scan and 4 Hz rate are production choices.

## 4. MOON-SONG, the static, and whether it is one cause or three

Figure: `../figures/spectrogram-TRACK-MOON-SONG.png`, `../figures/static-bass-buzz-diagnosis.png`. Numbers: `moon_deep.json`, `moon_rail.json` (in `../figures/`).

The file Joseph's player showed (`TRACK-...OON-SONG`) is `PUBLIC-TRACK-MOON-SONG.mp3`: 22,050 Hz mono, 128 kb/s CBR, 20.06 s (checked with ffprobe), played right after BAO-REWIND.

- **Bitrate and aliasing [measured].** The real seismic record has a sampling rate of 6.625 Hz, which in the track is 1,788.75 Hz (real Nyquist 894.4 Hz). The upsampling factor is 12.3. Content above 894 Hz is 4.8% of the power: spectral images (peaks at 895.7, 897.9, 915.2 Hz, about -10 dB) plus mp3 coding. The mp3 matches the regenerated wav with correlation 0.99999, so the mp3 itself adds almost nothing.
- **Clipping [measured].** Peak -2.42 dBFS, 0.0% of samples at or above 0.999. The raw data hits the 10-bit floor in 110 of 35,775 samples (0.31%), 60 of them at 17.33-17.36 s of the track (the second impact). That is a limit of the instrument, copied through.
- **The impulsive crackle [measured].** Kurtosis above 1 kHz is 351.8 and the crest factor 30.2 dB: sparse, strong pulses. They come from real impacts (3.7-7.4 s, 17.3 s, 18.9 s) in the Apollo 12 record, not from a sweep.
- **Radio-knob tuning in the Moon song:** no. The oblique-ridge share is 0.83%, and no designed sweep exists.

Verdict on the broken-bass static, by track (one cause does not fit all):
1. **CHORD, FORWARD-INVERSE, SYMPHONY.** 32.2 Hz beating between 125.28 and 93.12 Hz at equal level; 84-87% of power below 150 Hz; no clipping. The strongest, steadiest "buzz" in the set.
2. **BAO-REWIND.** The partial comb's beating plus the two joins (section 3). Has the tuning sound too.
3. **MOON-SONG.** Crackle from real seismic impulses and instrument floor, plus mp3 and upsampling images.

The only track with both a tuning-dial sound and a buzz is BAO-REWIND. Joseph's description of the tuning and the static in the same song fits it. The Moon song has crackle and no tuning, and the three-chord tracks have the buzz and no tuning. The figure `../figures/static-bass-buzz-diagnosis.png` shows the waveform, modulation spectrum, band power and the clipping check.

## 5. The plots: what each one means

- `../figures/spectrogram-<TRACK>.png`: one per track (log frequency against time) with pings, scans, impacts, gates and pulses marked and labeled with their source from the code.
- `../figures/space-sky-our-side.png`: sources with real sky positions (RA and Dec, Mollweide) from the ATNF pulsar catalogue and NASA and NED records: Crab, Vela, PSR B1937+21, PSR J1748-2446ad, Kepler-223, M42, GW150914 (as a schematic marker), NGC 1275. Nine sources have no sky position (Sun, Earth, Schumann, Moon, CMB, the HI and Cs lines, constants and tones, the mock BAO scale) and are listed, not invented.
- `../figures/space-distance-ladder.png` and `space-3d-log-distance.png`: the same sources against distance (log scale, from parallax, dispersion measure or redshift, with ranges). Distances are catalogue values, or computed from redshift in a flat LCDM model for NGC 1275.
- `../figures/space-white-side-mirror.png`, `space-overlay-our-plus-white.png` and `space-stacked-white-over-our.png`: **HYPOTHESIS.** The white-side layer mirrors the points through the sketch note's geometry (our side below, white side above) and carries the real rounding residuals (cents between a source frequency and its note) and negative values. Overlaid, and stacked on a shared distance axis.
- `../figures/residuals-white-side-panel.png`: the residuals in their own panel (equal-temperament cents, Fibonacci conjugate arm, voice polarity, mp3 against wav, BAO slice). Real computed values only.
- `../figures/everything-overlay-time-frequency.png` and `everything-stacked-time-frequency.png`: spectral ridges and pings of all tracks on one time-frequency plot, and stacked.
- `../figures/ping-raster-12s-stems.png`: pings in the five 12-second solos (section 6).
- `../figures/speech-segments-markers.png`: speech-like windows (section 7).
- `../figures/illustration-interlocking-sides.png`: illustration, HYPOTHESIS: interlocking halves with the gravity nucleus and entanglement links (Addendum 7).

Why this is useful: the table and plots show which sounds are data, which are clocks and which are artefacts, so a listener can tell what a sound means before hearing a pattern in it. The white-side layer is a labeled place to keep the leftovers of the mappings, and nothing in it is tested.

## 6. The five 12-second stems: rain or a waterfall with radar beeping

Every ping was detected from the mp3 (band-envelope peaks) and compared with the schedule in the equation. Figure: `../figures/ping-raster-12s-stems.png`. Data: `../figures/stems_ping_data.json`.

| Stem | Pings in 12 s | Interval mean, sd, CV | Ping pitch | Noise bed | Ping is... |
|---|---|---|---|---|---|
| MIST | 20 scheduled, 19 detected (the one at 0.01 s sits at the file edge) | 0.6000 s, 0.00005 s, 0.00009 (steady) | 3,500 Hz click carrier | Broadband, strongest 29-500 Hz, -14 dB by 8-16 kHz: the rain or waterfall hiss | Production clock with a data-scaled rate (muon flux x 100 cm^2 = 1.6667 Hz) |
| BUBBLES | 14 | 0.73 s, 0.82 s, 1.14 (irregular) | 55, 89, 144, 220, 233, 377, 528 Hz | None | Production: seeded random onsets (4460+11); pitches from the pool tones |
| BIG-SMALL | 11 per line | 1.000 s, 0.000 s, 0.00 (steady) | 5,418.4, 4,383.4, 251.4, 339.4 Hz | None | Production clock on data pitches: the 1 s gate |
| ELEMENT-CHORD | 0 | n/a | six steady lines | None | No pings |
| HARMONICA | 5 switches | 2.003 s, 0.040 s, 0.020 (steady) | chord changes on 93.12 Hz ratios | None | Production: 0.25 Hz alternation |

The "locating" feeling is the MIST click grid and the BIG-SMALL one-second beeps, both perfectly regular, so they feel like a radar sweep. No ping in the five stems is a measured astronomical event: only the pitches, and the muon rate scale for MIST, come from data.

## 7. Speech-like features (Joseph hears talking, maybe stars or a nebula)

Method: 25 ms frames, cepstral-envelope peaks in 300-3000 Hz (2-4 peaks, F1 300-1000 Hz, F2/F1 1.2-3.5) on frames that are periodic at 70-300 Hz; the envelope-modulation spectrum 0.5-30 Hz, with the syllable share taken over 3-8 Hz; score = formant fraction x syllable share, over 2 s windows (hop 1 s). Controls: synthetic vowel-like speech (mean score 0.446) and white noise (0.000). Figure: `../figures/speech-segments-markers.png` (green = windows with score of at least 0.02; dashed box = best window when no window reaches it). Data: `../figures/speech.json`, code `speech.py`.

Ranking by mean score **[measured]**: BAO-REWIND 0.019 (best window 18-20 s = 0.171); MIST stem 0.006 (best 10-12 s = 0.016); BUBBLES stem 0.001; COMPOSE-EQUATION and its inverse 0.001; SYMPHONY-FIBNEG 0.000 (best 15-17 s = 0.009); MOON-SONG 0.000 (best 12-14 s = 0.006); every other track 0.000.

Verdict: no track is speech-like on these measures. The best (BAO-REWIND, 18-22 s, the scan) reaches 0.171 against 0.446 for synthetic speech, only in short windows. The scan makes gated bursts at 4 Hz with stepped pitch, which the ear can group like syllables; this track's code and data are the mock-array residual slice (section 3). The likely reason Joseph hears talking is auditory pareidolia: people routinely hear voices in noise and in rhythmic tones. That is a normal feature of hearing, not a flaw. Context: real stellar sonifications exist and are made by mapping data to sound, as here: asteroseismology of solar-like stars (oscillations of a star turned into audible sound) and the NASA Chandra sonification of the Perseus cluster, among others.

## 8. Limits of this note

- The three track generators are not in the repository; causes are read from the equation file, the parameter files and the audio.
- Slow-modulation rates were measured on the mono sum; for stereo tracks the panning rates (0.05-0.11 Hz in the equation) can show up as level change in that sum.
- The BAO-REWIND analysis uses a mock-array twin. It says nothing about the real universe.
- Hypothesis labels: sections 5 and Addendum 7 carry the white-side layer; none of that is tested.
