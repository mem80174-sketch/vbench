# A universal song (public write-up)

Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)

This is a public sonification and an open test protocol. It is not a claim of a new scientific discovery.

## The idea

The idea is to take published frequencies from nature and the laboratory -- Earth resonances, pulsar spins, the hydrogen line, solar oscillations, and others -- and play them as a piece of music. Each tone is moved into the hearing range only by whole octaves, so every ratio stays exact. A second, inverse voice plays the same material backwards (a crab canon) and, in places, with the intervals mirrored.

Joseph also asked that the Fibonacci numbers themselves be used as frequencies, and that a negative copy of that voice be sent as well: polarity inverted, a descending ladder, and a conjugate spacing tied to the golden ratio. The public tracks include those voices.

A pre-registered test then asks whether a carefully tuned, time-reversed drive focuses at a chosen point more than shuffled, detuned, or phase-scrambled controls, and whether the region around that point stays put or moves outward. Look-elsewhere correction is applied. The current result, after that correction, is zero survivors. That is reported plainly. It is not a breakthrough.

## The instruments and their sourced frequencies

A full table with sources and the octave steps is in `PUBLIC-VOICES.json`. In short:

- Schumann resonances, long-term measured averages near 7.83, 14.3, 20.8, 27.3 and 33.8 Hz (Balser and Wagner, 1960, and later compilations).
- The Crab Pulsar, PSR B0531+21, catalogue spin 29.947 Hz at ATNF v2.9.0 epoch MJD 48442.5 (P0 = 33.3924123 ms). The popular rounding "about 29.6 Hz" is only approximate. The pulsar is spinning down; a live value comes from the Jodrell Bank monthly ephemeris (Lyne, Pritchard and Graham-Smith, 1993).
- Other well-timed pulsars: PSR J1748-2446ad at 716.35556(3) Hz (Hessels et al., Science, 2006); PSR B1937+21 at about 642 Hz (Backer et al., Nature, 1982); the Vela pulsar at about 11.2 Hz (Large, Vaughan and Mills, 1968).
- Solar p-mode envelope peak near 3.10 mHz (Leighton, Noyes and Simon, 1962; GONG / BiSON / VIRGO compilations).
- Earth's hum, a published band about 2-7 mHz (Nawa et al., 1998; Nishida, 2013), and the normal modes 0S0 near 0.815 mHz and 0S2 near 0.309 mHz.
- The Perseus cluster pressure wave, described in the Chandra 9 September 2003 release and Chronicle as a B-flat 57 octaves below B-flat above middle C, about one cycle per 300 million million seconds (Fabian and colleagues). This is a wave in cluster gas, not airborne sound at Earth.
- The LIGO event GW150914, a published chirp from about 35 Hz to about 150 Hz in about 0.2 s (Abbott et al., Phys. Rev. Lett. 116, 061102, 2016). Already audible; used here as a short schematic of those bounds, not as a replacement for the official LIGO audio.
- Planck 2018 CMB TT acoustic-peak multipoles 220.6, 538.1 and 809.8 (Planck Collaboration, A&A 641, Table 5). These are not hertz. They are used only as published ratios, assigned to frequency ratios by convention, then folded by whole octaves.
- The HI 21 cm line at 1 420 405 751.768 Hz (Hellwig et al., 1970).
- Kepler-223 adjacent period ratios close to 4:3, 3:2 and 4:3 (Mills et al., Nature, 2016), used as musical intervals, not as recordings of the planets.
- Saturn ring / kronoseismology modes (Hedman and Nicholson, 2013 and later) are cited as a research area. No single invented "Saturn note" is synthesized.
- NASA and LIGO sonification projects are precedents for the method.

A 5.82 Hz tone is used as a musical tonic in the arrangement. It is a musical choice, not a claim of a new physical constant. A 528 Hz colour tone is also used musically.

## Fibonacci pitches and the golden ratio

Joseph asked that "those numbers" -- the Fibonacci sequence and the convergents 3/2, 5/3, 8/5, 13/8, ... -- be used as actual frequencies for the song.

The later public tracks therefore play the integer pitches 55, 89, 144, 233, 377, 610, 987 and 1597 hertz. Those are Fibonacci numbers, already in the hearing range, so they are not octave-shifted. (55 Hz is also A1 in standard equal temperament if A4 is 440 Hz. That is a public coincidence, not a detection.) Chord and melody intervals use the convergents, which approach the golden ratio phi = (1 + sqrt(5))/2 = 1.6180339887...

Phi has no finite fraction. Each convergent leaves a signed remainder that shrinks but is never exactly zero. A tuner can lock exactly to a convergent; it cannot hold phi as a finite fraction. That leftover is the honest residual, the same kind of remainder as in the rounding trick.

Public precedents, not results of this test: Coldea et al., Science 327, 177-180 (2010), found in CoNb2O6, under a transverse magnetic field, a bound-state mass ratio m2/m1 equal to the E8 value 2*cos(pi/5) = phi. Shechtman, Blech, Gratias and Cahn, Phys. Rev. Lett. 53, 1951 (1984), described icosahedral quasicrystals (Nobel Prize in Chemistry, 2011), whose geometry is tied to phi.

Two arms were tested:

- Tuner-lock: lock targets step along 3/2, 5/3, 8/5, 13/8, 21/13, ... toward phi. Residuals are reported in cents and ppm.
- Anti-lock: phi is the most irrational common ratio, and is used to space voices and boxcar gate release times so they do not sit on a short periodic beat (the same arithmetic that appears in phyllotaxis). Compared with rational spacings such as 3/2.

## The negative arms

Joseph also said: "Also send it negative."

The later tracks include:

- A polarity-inverted copy of the Fibonacci voice. For a pure sine, that is the same as a pi phase flip, so the flip is applied once (doing both would cancel the negative and send the voice back to positive).
- A descending mirror ladder: the same pitches in reverse (1597, 987, 610, ...), which is the inverted-ratio series 2/3, 3/5, 5/8, 8/13, ...
- A conjugate arm using psi = -1/phi ≈ -0.618. The identities are phi*psi = -1 and phi+psi = 1. Pitches are spaced by |psi| and the phase is sign-flipped.

Positive alone, negative alone, and positive+negative together were tested. A positive sine plus its exact invert cancels to numerical silence (about 275 dB down in the audio buffer, and a numerical zero on the focus grid). That is ordinary linearity, not a new effect. The together mix demonstrates that short near-silence, then brings in the descending and conjugate arms, which produce beats between each pitch f and f*|psi|.

## Octave mapping

For published tones outside the hearing range, the rule is only this: audible frequency = published frequency times 2^k, with k a positive or negative integer, chosen so the result sits between 80 and 8000 Hz, except where a Fibonacci pitch such as 55 Hz was requested as an exact hertz value and is already audible. Because the factor is a power of two, every ratio is unchanged. The steps k are listed in the voices table.

## The forward / inverse structure

One voice plays forward. A second voice is the exact time-reverse of the first (a crab canon; the public precedent is Bach's Musical Offering, Canon 1 a 2, 1747). A quieter third voice inverts intervals around the geometric mean of the mapped 5.82 and 7.83 Hz tones. The later tracks also carry the descending Fibonacci ladder as the inverse of the ascending one, and the polarity-inverted and conjugate arms.

## The test method and the honest current result

The protocol is written so that someone else can run it. It is in `PUBLIC-METHOD.md`.

In short: a linear, low-amplitude time-reversal model is focused at a chosen point (a "dent" in the cavity frame). The field is then measured not only at that point but on a 3D grid around it -- radial rings and height layers, starting at the focal-spot size and stepping outward until the field has fallen back to background. The test looks for off-center peaks, ring-like (annular) maxima, and drift of the peak over time, including forward, inverse, boxcar gate, golden, and positive/negative phases.

Those maps are compared with shuffled, detuned, and phase-scrambled controls. A look-elsewhere correction is applied over all grid points and times (and over the primary conditions). A previous one-dimensional "shuffle" was defective, because it still focused; the three-dimensional shuffle used here permutes the wave-vector directions and does destroy the focus law.

Current result, after look-elsewhere correction:

- Focal-surround (tuned, inverse, detune, boxcar gate): 0 survivors. (Threshold z ≈ 7.05, 324,000 trials.)
- Golden tuner-lock and anti-lock, including the same surround: 0 survivors. (Threshold z ≈ 7.03, 270,000 trials.)
- Fibonacci / negative arms, including the same surround: 0 survivors. (Threshold z ≈ 6.95.) Exact positive+negative inversion cancels the field, as expected.

Tuned time-reversal still peaks at the intended point within a fraction of the focal spot, and a strong detune can move energy; that is the public time-reversal result (Fink, 1997; Draeger and Fink, 1997), not a new detection. No breakthrough is claimed.

## How others can replicate it

1. Start from the published frequencies and sources in `PUBLIC-VOICES.json`. Do not invent replacements.
2. Map each tone into the hearing range by whole octaves only, or use the Fibonacci integers as hertz where that is the point of the arrangement.
3. Render sine tones (or your own instrument samples at those exact frequencies), including a time-reversed copy and, if you are repeating the negative arm, a polarity invert, a descending ladder, and a |psi|-spaced conjugate.
4. Run the focus-and-surround protocol in `PUBLIC-METHOD.md` against shuffled, detuned, and phase-scrambled controls, with look-elsewhere correction over all grid points and times.
5. Report survivors honestly, including zero when there are zero.

The audio files in this folder are 60-second listening copies, mono, 44 100 Hz, peak about -3 dBFS, with short fades. They are the tuner-on, locked arrangements, now including the Fibonacci and negative voices in the files whose names contain FIBNEG.

Older public tracks without those voices are kept and were not overwritten.

NASA and LIGO official sonifications remain the official renderings of those data sets. This pack does not replace them.
