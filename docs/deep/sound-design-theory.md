# Sound design theory — deep reference

*Part of `docs/deep/`. Companion to `docs/10-sound-design.md` and
`tools/sfx-synthesis.md`. Premium SFX only, sparse, synchronised to meaningful motion.
No SFX spam, no random background music, no fire/ember anything.*

## Sound is punctuation, not wallpaper

A typical 25 s film carries ~15–20 cues, each justified by a visible event: morph
peaks, cursor clicks, UI landings, state changes, logo reveal. If a cue cannot name
the frame it belongs to, it is deleted. Silence and holds are sound design: the quiet
after a payoff word is what makes it feel expensive.

Music, when briefed, is a bed with a job (tempo for staggers, harmonic home for the
logo sting), never random background. Stagger tempos often lock to musical subdivisions:
220 ms word stagger ≈ eighth notes at 136 BPM. Design rhythm and music together or
keep the film SFX-only with confidence.

## Cue anatomy

Every cue has attack (how fast it speaks), body (pitch/timbre), decay (how it leaves).
Premium UI cues: attack 1–5 ms, body 60–250 ms, decay exponential, no reverb tail
longer than the beat it punctuates (except logo). Clicks are short filtered noise +
sine thump; pops are pitch-dropping sines; whooshes are band-passed noise following
the motion's velocity curve; ticks are 30–60 ms high sine blips; risers are noise/
sine glides ending exactly on the reveal frame.

## Sync law

Cue peak aligns with visual peak: click sound at dip bottom, landing pop at settle
frame, whoosh peak at whip midpoint, tick at tick-morph completion. ±1 frame sync is
the standard; audio leading picture by 1 frame feels intentional, lagging by 2+ feels
like lag — the same law as cursor consequence timing.

## Loudness

Integrated ≈−14 LUFS, true peak ≤−1 dBTP. Reference films ranged −9.5 to −17.6 LUFS
with several hot (TP > 0); do not copy hot masters. Check headphones and ordinary
speakers and a phone speaker: cues below ~200 Hz vanish on phones, so every important
cue needs a midrange component (800 Hz–4 kHz) to survive delivery.

## Frequency roles

Sub/thump 50–120 Hz = weight (logo land, collapse birth). Body 200–800 Hz = UI
material (pops, thocks). Presence 2–6 kHz = clicks, ticks, intelligibility. Air
8–14 kHz = sparkle, shimmer (use once). Stacking cues in the same band at the same
moment causes masking and harshness; stagger or separate bands.

## Note frequency table (A4 = 440 Hz)

| Note | MIDI | Frequency | Wavelength | Role |
| --- | --- | --- | --- | --- |
| C2 | 36 | 65.4 Hz | 5.24 m wavelength | sub |
| C#2 | 37 | 69.3 Hz | 4.95 m wavelength | sub |
| D2 | 38 | 73.4 Hz | 4.67 m wavelength | sub |
| D#2 | 39 | 77.8 Hz | 4.41 m wavelength | sub |
| E2 | 40 | 82.4 Hz | 4.16 m wavelength | sub |
| F2 | 41 | 87.3 Hz | 3.93 m wavelength | sub |
| F#2 | 42 | 92.5 Hz | 3.71 m wavelength | sub |
| G2 | 43 | 98.0 Hz | 3.50 m wavelength | sub |
| G#2 | 44 | 103.8 Hz | 3.30 m wavelength | sub |
| A2 | 45 | 110.0 Hz | 3.12 m wavelength | sub |
| A#2 | 46 | 116.5 Hz | 2.94 m wavelength | sub |
| B2 | 47 | 123.5 Hz | 2.78 m wavelength | body |
| C3 | 48 | 130.8 Hz | 2.62 m wavelength | body |
| C#3 | 49 | 138.6 Hz | 2.47 m wavelength | body |
| D3 | 50 | 146.8 Hz | 2.34 m wavelength | body |
| D#3 | 51 | 155.6 Hz | 2.20 m wavelength | body |
| E3 | 52 | 164.8 Hz | 2.08 m wavelength | body |
| F3 | 53 | 174.6 Hz | 1.96 m wavelength | body |
| F#3 | 54 | 185.0 Hz | 1.85 m wavelength | body |
| G3 | 55 | 196.0 Hz | 1.75 m wavelength | body |
| G#3 | 56 | 207.7 Hz | 1.65 m wavelength | body |
| A3 | 57 | 220.0 Hz | 1.56 m wavelength | body |
| A#3 | 58 | 233.1 Hz | 1.47 m wavelength | body |
| B3 | 59 | 246.9 Hz | 1.39 m wavelength | body |
| C4 | 60 | 261.6 Hz | 1.31 m wavelength | body |
| C#4 | 61 | 277.2 Hz | 1.24 m wavelength | body |
| D4 | 62 | 293.7 Hz | 1.17 m wavelength | body |
| D#4 | 63 | 311.1 Hz | 1.10 m wavelength | body |
| E4 | 64 | 329.6 Hz | 1.04 m wavelength | body |
| F4 | 65 | 349.2 Hz | 0.98 m wavelength | body |
| F#4 | 66 | 370.0 Hz | 0.93 m wavelength | body |
| G4 | 67 | 392.0 Hz | 0.88 m wavelength | body |
| G#4 | 68 | 415.3 Hz | 0.83 m wavelength | body |
| A4 | 69 | 440.0 Hz | 0.78 m wavelength | body |
| A#4 | 70 | 466.2 Hz | 0.74 m wavelength | body |
| B4 | 71 | 493.9 Hz | 0.69 m wavelength | body |
| C5 | 72 | 523.3 Hz | 0.66 m wavelength | body |
| C#5 | 73 | 554.4 Hz | 0.62 m wavelength | body |
| D5 | 74 | 587.3 Hz | 0.58 m wavelength | body |
| D#5 | 75 | 622.3 Hz | 0.55 m wavelength | body |
| E5 | 76 | 659.3 Hz | 0.52 m wavelength | body |
| F5 | 77 | 698.5 Hz | 0.49 m wavelength | body |
| F#5 | 78 | 740.0 Hz | 0.46 m wavelength | body |
| G5 | 79 | 784.0 Hz | 0.44 m wavelength | body |
| G#5 | 80 | 830.6 Hz | 0.41 m wavelength | presence |
| A5 | 81 | 880.0 Hz | 0.39 m wavelength | presence |
| A#5 | 82 | 932.3 Hz | 0.37 m wavelength | presence |
| B5 | 83 | 987.8 Hz | 0.35 m wavelength | presence |
| C6 | 84 | 1046.5 Hz | 0.33 m wavelength | presence |
| C#6 | 85 | 1108.7 Hz | 0.31 m wavelength | presence |
| D6 | 86 | 1174.7 Hz | 0.29 m wavelength | presence |
| D#6 | 87 | 1244.5 Hz | 0.28 m wavelength | presence |
| E6 | 88 | 1318.5 Hz | 0.26 m wavelength | presence |
| F6 | 89 | 1396.9 Hz | 0.25 m wavelength | presence |
| F#6 | 90 | 1480.0 Hz | 0.23 m wavelength | presence |
| G6 | 91 | 1568.0 Hz | 0.22 m wavelength | presence |
| G#6 | 92 | 1661.2 Hz | 0.21 m wavelength | presence |
| A6 | 93 | 1760.0 Hz | 0.19 m wavelength | presence |
| A#6 | 94 | 1864.7 Hz | 0.18 m wavelength | presence |
| B6 | 95 | 1975.5 Hz | 0.17 m wavelength | presence |
| C7 | 96 | 2093.0 Hz | 0.16 m wavelength | presence |

## Decibel arithmetic

| Level | Amplitude ratio | Power ratio | Note |
| --- | --- | --- | --- |
| -60 dB | 0.0010× amplitude | 0.000001× power |  |
| -40 dB | 0.0100× amplitude | 0.000100× power |  |
| -30 dB | 0.0316× amplitude | 0.001000× power |  |
| -24 dB | 0.0631× amplitude | 0.003981× power |  |
| -18 dB | 0.1259× amplitude | 0.015849× power |  |
| -14 dB | 0.1995× amplitude | 0.039811× power | integrated target (LUFS) |
| -12 dB | 0.2512× amplitude | 0.063096× power |  |
| -9 dB | 0.3548× amplitude | 0.125893× power |  |
| -6 dB | 0.5012× amplitude | 0.251189× power |  |
| -3 dB | 0.7079× amplitude | 0.501187× power |  |
| -1 dB | 0.8913× amplitude | 0.794328× power | true-peak ceiling |
| 0 dB | 1.0000× amplitude | 1.000000× power |  |

## Cue catalogue with synthesis parameters

| Cue | Event | Recipe | Duration | Peak |
| --- | --- | --- | --- | --- |
| Click | Cursor dip bottom | Noise burst HP 2 kHz + sine 180 Hz thump | 60–90 ms | −16 dBFS |
| Pop | Pill/card landing | Sine pitch drop 600→240 Hz | 90–140 ms | −15 dBFS |
| Tick | Status row completes | Sine blip 1560 Hz, exp decay | 40–70 ms | −18 dBFS |
| Whoosh | Whip / collapse travel | Band-passed noise, centre follows velocity | 200–500 ms | −14 dBFS |
| Riser | Logo approach | Noise + sine glide up, ends on reveal frame | 600–1200 ms | −16→−10 dBFS |
| Land | Logo lockup | Sine 90 Hz + harmonic 180/270, soft attack | 400–800 ms | −11 dBFS |
| Sparkle | Motif punctuation (once) | High sine arpeggio 3 notes, air band | 300–500 ms | −20 dBFS |
| Error buzz | Fail beat (once) | Square 140 Hz, two pulses, lowpassed | 180 ms | −18 dBFS |
| Success chime | Proof completion | Two sine notes major third, e.g. E5→G#5 | 350 ms | −16 dBFS |
| Drag tick | Card lifts/drops | Filtered noise tap + body 300 Hz | 50 ms | −20 dBFS |

## Delay / echo timing by tempo

| BPM | Quarter | Eighth | Sixteenth | Dotted eighth |
| --- | --- | --- | --- | --- |
| 80 | 750 ms quarter | 375 ms eighth | 188 ms sixteenth | 562 ms dotted eighth |
| 90 | 667 ms quarter | 333 ms eighth | 167 ms sixteenth | 500 ms dotted eighth |
| 100 | 600 ms quarter | 300 ms eighth | 150 ms sixteenth | 450 ms dotted eighth |
| 110 | 545 ms quarter | 273 ms eighth | 136 ms sixteenth | 409 ms dotted eighth |
| 120 | 500 ms quarter | 250 ms eighth | 125 ms sixteenth | 375 ms dotted eighth |
| 128 | 469 ms quarter | 234 ms eighth | 117 ms sixteenth | 352 ms dotted eighth |
| 136 | 441 ms quarter | 221 ms eighth | 110 ms sixteenth | 331 ms dotted eighth |
| 140 | 429 ms quarter | 214 ms eighth | 107 ms sixteenth | 321 ms dotted eighth |
| 150 | 400 ms quarter | 200 ms eighth | 100 ms sixteenth | 300 ms dotted eighth |
| 160 | 375 ms quarter | 188 ms eighth | 94 ms sixteenth | 281 ms dotted eighth |

## Stagger-to-tempo alignment

| Stagger | Musical equivalent | Alternative |
| --- | --- | --- |
| 100 ms stagger | eighth notes @ 300 BPM | sixteenths @ 150 BPM |
| 120 ms stagger | eighth notes @ 250 BPM | sixteenths @ 125 BPM |
| 150 ms stagger | eighth notes @ 200 BPM | sixteenths @ 100 BPM |
| 180 ms stagger | eighth notes @ 167 BPM | sixteenths @ 83 BPM |
| 200 ms stagger | eighth notes @ 150 BPM | sixteenths @ 75 BPM |
| 220 ms stagger | eighth notes @ 136 BPM | sixteenths @ 68 BPM |
| 250 ms stagger | eighth notes @ 120 BPM | sixteenths @ 60 BPM |
| 300 ms stagger | eighth notes @ 100 BPM | sixteenths @ 50 BPM |
| 500 ms stagger | eighth notes @ 60 BPM | sixteenths @ 30 BPM |
| 600 ms stagger | eighth notes @ 50 BPM | sixteenths @ 25 BPM |

## EQ band roles

| Band | Range | Use | Danger |
| --- | --- | --- | --- |
| Sub | 20–60 Hz | Logo weight only | Vanishes on phones; headroom eater |
| Bass | 60–200 Hz | Thump, birth, land | Mud when stacked |
| Low-mid | 200–600 Hz | UI body, pops | Boxiness |
| Mid | 600 Hz–2 kHz | Material, voice clarity | Honky if boosted |
| Presence | 2–6 kHz | Clicks, ticks, sync perception | Harshness, fatigue |
| Air | 8–16 kHz | Sparkle, shimmer | Sibilance, cheap hiss |

## Loudness delivery table

| Destination | Integrated | True peak | Note |
| --- | --- | --- | --- |
| Social/feed (general) | −14 LUFS | ≤−1 dBTP | Playbook standard |
| YouTube | −14 LUFS | ≤−1 dBTP | Normalised; hotter gains nothing |
| Broadcast-style | −23 LUFS (EBU R128) | ≤−1 dBTP | Only if briefed |
| Silent-autoplay design | n/a | n/a | Visual rhythm must work muted |

## Mistakes

| Mistake | Why | Fix |
| --- | --- | --- |
| Cue on every movement | Spam; meaning diluted | 15–20 justified cues per 25 s |
| Random background music | Fights rhythm, cheapens brand | Briefed bed locked to stagger tempo, or SFX-only |
| Audio lagging picture | Feels like product lag | Peak sync ±1 frame; lead 1 frame if unsure |
| Sub-only important cues | Invisible on phone speakers | Midrange component in every key cue |
| Hot master TP>0 | Clipping on transcode | −14 LUFS, TP ≤−1 dBTP |
| Reverb tails over holds | Quiet payoff polluted | Decay ends within its beat; logo excepted |


## Appendix — Cue sheets by runtime and density

### 6 s film, sparse density (~3 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 1.0 s | peak-sync ±1 frame | silence after |
| Chaos peak | 3.0 s | peak-sync ±1 frame | short decay |
| Product entry | 5.0 s | peak-sync ±1 frame | short decay |

### 6 s film, standard density (~4 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.8 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.2 s | peak-sync ±1 frame | short decay |
| Product entry | 3.8 s | peak-sync ±1 frame | short decay |
| First click | 5.2 s | peak-sync ±1 frame | short decay |

### 6 s film, rich density (~6 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |

### 10 s film, sparse density (~5 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 1.0 s | peak-sync ±1 frame | silence after |
| Chaos peak | 3.0 s | peak-sync ±1 frame | short decay |
| Product entry | 5.0 s | peak-sync ±1 frame | short decay |
| First click | 7.0 s | peak-sync ±1 frame | short decay |
| State change | 9.0 s | peak-sync ±1 frame | short decay |

### 10 s film, standard density (~8 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.6 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.9 s | peak-sync ±1 frame | short decay |
| Product entry | 3.1 s | peak-sync ±1 frame | short decay |
| First click | 4.4 s | peak-sync ±1 frame | short decay |
| State change | 5.6 s | peak-sync ±1 frame | short decay |
| Tick/proof | 6.9 s | peak-sync ±1 frame | short decay |
| Morph peak | 8.1 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 9.4 s | peak-sync ±1 frame | silence after |

### 10 s film, rich density (~10 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 6.5 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 7.5 s | peak-sync ±1 frame | silence after |
| Logo riser | 8.5 s | peak-sync ±1 frame | short decay |
| Logo land | 9.5 s | peak-sync ±1 frame | silence after |

### 15 s film, sparse density (~8 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.9 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.8 s | peak-sync ±1 frame | short decay |
| Product entry | 4.7 s | peak-sync ±1 frame | short decay |
| First click | 6.6 s | peak-sync ±1 frame | short decay |
| State change | 8.4 s | peak-sync ±1 frame | short decay |
| Tick/proof | 10.3 s | peak-sync ±1 frame | short decay |
| Morph peak | 12.2 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 14.1 s | peak-sync ±1 frame | silence after |

### 15 s film, standard density (~11 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.7 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.0 s | peak-sync ±1 frame | short decay |
| Product entry | 3.4 s | peak-sync ±1 frame | short decay |
| First click | 4.8 s | peak-sync ±1 frame | short decay |
| State change | 6.1 s | peak-sync ±1 frame | short decay |
| Tick/proof | 7.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 8.9 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 10.2 s | peak-sync ±1 frame | silence after |
| Logo riser | 11.6 s | peak-sync ±1 frame | short decay |
| Logo land | 13.0 s | peak-sync ±1 frame | silence after |

### 15 s film, rich density (~15 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 6.5 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 7.5 s | peak-sync ±1 frame | silence after |
| Logo riser | 8.5 s | peak-sync ±1 frame | short decay |
| Logo land | 9.5 s | peak-sync ±1 frame | silence after |

### 24 s film, sparse density (~12 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 1.0 s | peak-sync ±1 frame | silence after |
| Chaos peak | 3.0 s | peak-sync ±1 frame | short decay |
| Product entry | 5.0 s | peak-sync ±1 frame | short decay |
| First click | 7.0 s | peak-sync ±1 frame | short decay |
| State change | 9.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 11.0 s | peak-sync ±1 frame | short decay |
| Morph peak | 13.0 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 15.0 s | peak-sync ±1 frame | silence after |
| Logo riser | 17.0 s | peak-sync ±1 frame | short decay |
| Logo land | 19.0 s | peak-sync ±1 frame | silence after |

### 24 s film, standard density (~18 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.7 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.0 s | peak-sync ±1 frame | short decay |
| Product entry | 3.3 s | peak-sync ±1 frame | short decay |
| First click | 4.7 s | peak-sync ±1 frame | short decay |
| State change | 6.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 7.3 s | peak-sync ±1 frame | short decay |
| Morph peak | 8.7 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 10.0 s | peak-sync ±1 frame | silence after |
| Logo riser | 11.3 s | peak-sync ±1 frame | short decay |
| Logo land | 12.7 s | peak-sync ±1 frame | silence after |

### 24 s film, rich density (~24 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 6.5 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 7.5 s | peak-sync ±1 frame | silence after |
| Logo riser | 8.5 s | peak-sync ±1 frame | short decay |
| Logo land | 9.5 s | peak-sync ±1 frame | silence after |

### 30 s film, sparse density (~15 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 1.0 s | peak-sync ±1 frame | silence after |
| Chaos peak | 3.0 s | peak-sync ±1 frame | short decay |
| Product entry | 5.0 s | peak-sync ±1 frame | short decay |
| First click | 7.0 s | peak-sync ±1 frame | short decay |
| State change | 9.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 11.0 s | peak-sync ±1 frame | short decay |
| Morph peak | 13.0 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 15.0 s | peak-sync ±1 frame | silence after |
| Logo riser | 17.0 s | peak-sync ±1 frame | short decay |
| Logo land | 19.0 s | peak-sync ±1 frame | silence after |

### 30 s film, standard density (~22 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.7 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.0 s | peak-sync ±1 frame | short decay |
| Product entry | 3.4 s | peak-sync ±1 frame | short decay |
| First click | 4.8 s | peak-sync ±1 frame | short decay |
| State change | 6.1 s | peak-sync ±1 frame | short decay |
| Tick/proof | 7.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 8.9 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 10.2 s | peak-sync ±1 frame | silence after |
| Logo riser | 11.6 s | peak-sync ±1 frame | short decay |
| Logo land | 13.0 s | peak-sync ±1 frame | silence after |

### 30 s film, rich density (~30 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 6.5 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 7.5 s | peak-sync ±1 frame | silence after |
| Logo riser | 8.5 s | peak-sync ±1 frame | short decay |
| Logo land | 9.5 s | peak-sync ±1 frame | silence after |

### 45 s film, sparse density (~22 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 1.0 s | peak-sync ±1 frame | silence after |
| Chaos peak | 3.1 s | peak-sync ±1 frame | short decay |
| Product entry | 5.1 s | peak-sync ±1 frame | short decay |
| First click | 7.2 s | peak-sync ±1 frame | short decay |
| State change | 9.2 s | peak-sync ±1 frame | short decay |
| Tick/proof | 11.2 s | peak-sync ±1 frame | short decay |
| Morph peak | 13.3 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 15.3 s | peak-sync ±1 frame | silence after |
| Logo riser | 17.4 s | peak-sync ±1 frame | short decay |
| Logo land | 19.4 s | peak-sync ±1 frame | silence after |

### 45 s film, standard density (~34 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.7 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.0 s | peak-sync ±1 frame | short decay |
| Product entry | 3.3 s | peak-sync ±1 frame | short decay |
| First click | 4.6 s | peak-sync ±1 frame | short decay |
| State change | 6.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 7.3 s | peak-sync ±1 frame | short decay |
| Morph peak | 8.6 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 9.9 s | peak-sync ±1 frame | silence after |
| Logo riser | 11.2 s | peak-sync ±1 frame | short decay |
| Logo land | 12.6 s | peak-sync ±1 frame | silence after |

### 45 s film, rich density (~45 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 6.5 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 7.5 s | peak-sync ±1 frame | silence after |
| Logo riser | 8.5 s | peak-sync ±1 frame | short decay |
| Logo land | 9.5 s | peak-sync ±1 frame | silence after |

### 60 s film, sparse density (~30 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 1.0 s | peak-sync ±1 frame | silence after |
| Chaos peak | 3.0 s | peak-sync ±1 frame | short decay |
| Product entry | 5.0 s | peak-sync ±1 frame | short decay |
| First click | 7.0 s | peak-sync ±1 frame | short decay |
| State change | 9.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 11.0 s | peak-sync ±1 frame | short decay |
| Morph peak | 13.0 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 15.0 s | peak-sync ±1 frame | silence after |
| Logo riser | 17.0 s | peak-sync ±1 frame | short decay |
| Logo land | 19.0 s | peak-sync ±1 frame | silence after |

### 60 s film, standard density (~45 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.7 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.0 s | peak-sync ±1 frame | short decay |
| Product entry | 3.3 s | peak-sync ±1 frame | short decay |
| First click | 4.7 s | peak-sync ±1 frame | short decay |
| State change | 6.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 7.3 s | peak-sync ±1 frame | short decay |
| Morph peak | 8.7 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 10.0 s | peak-sync ±1 frame | silence after |
| Logo riser | 11.3 s | peak-sync ±1 frame | short decay |
| Logo land | 12.7 s | peak-sync ±1 frame | silence after |

### 60 s film, rich density (~60 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 6.5 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 7.5 s | peak-sync ±1 frame | silence after |
| Logo riser | 8.5 s | peak-sync ±1 frame | short decay |
| Logo land | 9.5 s | peak-sync ±1 frame | silence after |

### 90 s film, sparse density (~45 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 1.0 s | peak-sync ±1 frame | silence after |
| Chaos peak | 3.0 s | peak-sync ±1 frame | short decay |
| Product entry | 5.0 s | peak-sync ±1 frame | short decay |
| First click | 7.0 s | peak-sync ±1 frame | short decay |
| State change | 9.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 11.0 s | peak-sync ±1 frame | short decay |
| Morph peak | 13.0 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 15.0 s | peak-sync ±1 frame | silence after |
| Logo riser | 17.0 s | peak-sync ±1 frame | short decay |
| Logo land | 19.0 s | peak-sync ±1 frame | silence after |

### 90 s film, standard density (~68 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.7 s | peak-sync ±1 frame | silence after |
| Chaos peak | 2.0 s | peak-sync ±1 frame | short decay |
| Product entry | 3.3 s | peak-sync ±1 frame | short decay |
| First click | 4.6 s | peak-sync ±1 frame | short decay |
| State change | 6.0 s | peak-sync ±1 frame | short decay |
| Tick/proof | 7.3 s | peak-sync ±1 frame | short decay |
| Morph peak | 8.6 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 9.9 s | peak-sync ±1 frame | silence after |
| Logo riser | 11.2 s | peak-sync ±1 frame | short decay |
| Logo land | 12.6 s | peak-sync ±1 frame | silence after |

### 90 s film, rich density (~90 cues)

| Event | Approx position | Sync | Decay |
| --- | --- | --- | --- |
| Hook landing | 0.5 s | peak-sync ±1 frame | silence after |
| Chaos peak | 1.5 s | peak-sync ±1 frame | short decay |
| Product entry | 2.5 s | peak-sync ±1 frame | short decay |
| First click | 3.5 s | peak-sync ±1 frame | short decay |
| State change | 4.5 s | peak-sync ±1 frame | short decay |
| Tick/proof | 5.5 s | peak-sync ±1 frame | short decay |
| Morph peak | 6.5 s | peak-sync ±1 frame | short decay |
| Payoff arrival | 7.5 s | peak-sync ±1 frame | silence after |
| Logo riser | 8.5 s | peak-sync ±1 frame | short decay |
| Logo land | 9.5 s | peak-sync ±1 frame | silence after |

## Sync offset in frames

| Offset | 24 fps | 30 fps | 60 fps | Perception |
| --- | --- | --- | --- | --- |
| -66 ms | -1.6 frames | -2.0 frames | -4.0 frames | audio leads — intentional |
| -33 ms | -0.8 frames | -1.0 frames | -2.0 frames | audio leads — intentional |
| -17 ms | -0.4 frames | -0.5 frames | -1.0 frames | audio leads — intentional |
| +0 ms | +0.0 frames | +0.0 frames | +0.0 frames | frame sync |
| +17 ms | +0.4 frames | +0.5 frames | +1.0 frames | acceptable |
| +33 ms | +0.8 frames | +1.0 frames | +2.0 frames | acceptable |
| +66 ms | +1.6 frames | +2.0 frames | +4.0 frames | audio lags — feels like product lag |
| +100 ms | +2.4 frames | +3.0 frames | +6.0 frames | audio lags — feels like product lag |
