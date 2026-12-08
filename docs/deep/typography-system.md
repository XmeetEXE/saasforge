# Typography system — deep reference

*Part of `docs/deep/`. Companion to `docs/09-typography-captions.md`. Sizes at
1920×1080 reference unless stated; scale by frame height for other formats.*

## One family, hierarchy by size/weight/colour

A SaaS film uses one typeface family. Hierarchy comes from size (modular scale),
weight (400/500/600/700 steps), and colour (ink / muted / accent / semantic) — never
from a second display font per scene. Sentence case throughout; ALL CAPS reserved for
giant chapter words and tiny labels (eyebrows) with +8–12% tracking. One idea per
line, ≤7 words per kinetic beat, keyword in accent, pain word semantic.

Small type with generous negative space is confidence. The whisper/shout oscillation —
giant cropped word ↔ small centred line ↔ pill caption — is the rhythm section; a film
set at one size throughout is a document, not a film.

## Modular scale

Pick a ratio and obey it: 1.25 (major third, calm/product), 1.333 (perfect fourth,
editorial), 1.5 (perfect fifth, bold/launch), 1.618 (golden, dramatic — gaps get
awkward at UI sizes). Base size = body/UI text at delivery (28–32 px at 1080p for
film; UI screenshots keep their own scale and are never re-typeset to match).

## Line height and tracking by size

Display type: line-height 0.95–1.05, tracking −2 to −4%. Headlines: 1.05–1.15,
tracking −1 to −2%. Body/caption: 1.35–1.5, tracking 0 to +0.5%. Eyebrow labels:
1.2, tracking +8–12%, caps. Tightening as size grows is optical correction: large
letters carry more internal white, so they need less space around them.

## Measure and reading time

Kinetic lines: 3–7 words, 18–42 characters. Reading hold ≈180 ms/word after settle,
minimum 600 ms, one-word beats 1300–1700 ms. If a line needs more than 1400 ms hold,
it is two lines pretending to be one — split it into two beats.

## Tabular numbers

Counters, prices, timestamps, dimension labels: tabular figures (font-variant-numeric:
tabular-nums) and reserved width. Proportional digits jitter; jitter in a counter
reads as instability in the product.

## Type in UI vs type as caption

UI text belongs to the product (truth, legibility at delivery size, no decorative
controls). Caption type belongs to the film (kinetic, accent keyword, designed
territory). They must never compete at the same size/weight in the same moment: while
headline reads, UI dims/shrinks; while UI proves, headline shrinks to corner label or
exits.

## Modular scales computed

### Ratio 1.2 (minor third)

| Base | −2 | −1 | 0 body | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 giant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base 24 px | 17 | 20 | 24 | 29 | 35 | 41 | 50 | 60 | 72 | 86 | 103 |
| base 28 px | 19 | 23 | 28 | 34 | 40 | 48 | 58 | 70 | 84 | 100 | 120 |
| base 32 px | 22 | 27 | 32 | 38 | 46 | 55 | 66 | 80 | 96 | 115 | 138 |

### Ratio 1.25 (major third)

| Base | −2 | −1 | 0 body | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 giant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base 24 px | 15 | 19 | 24 | 30 | 38 | 47 | 59 | 73 | 92 | 114 | 143 |
| base 28 px | 18 | 22 | 28 | 35 | 44 | 55 | 68 | 85 | 107 | 134 | 167 |
| base 32 px | 20 | 26 | 32 | 40 | 50 | 62 | 78 | 98 | 122 | 153 | 191 |

### Ratio 1.333 (perfect fourth)

| Base | −2 | −1 | 0 body | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 giant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base 24 px | 14 | 18 | 24 | 32 | 43 | 57 | 76 | 101 | 135 | 179 | 239 |
| base 28 px | 16 | 21 | 28 | 37 | 50 | 66 | 88 | 118 | 157 | 209 | 279 |
| base 32 px | 18 | 24 | 32 | 43 | 57 | 76 | 101 | 135 | 180 | 239 | 319 |

### Ratio 1.5 (perfect fifth)

| Base | −2 | −1 | 0 body | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 giant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base 24 px | 11 | 16 | 24 | 36 | 54 | 81 | 122 | 182 | 273 | 410 | 615 |
| base 28 px | 12 | 19 | 28 | 42 | 63 | 94 | 142 | 213 | 319 | 478 | 718 |
| base 32 px | 14 | 21 | 32 | 48 | 72 | 108 | 162 | 243 | 364 | 547 | 820 |

### Ratio 1.618 (golden ratio)

| Base | −2 | −1 | 0 body | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 giant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base 24 px | 9 | 15 | 24 | 39 | 63 | 102 | 164 | 266 | 431 | 697 | 1127 |
| base 28 px | 11 | 17 | 28 | 45 | 73 | 119 | 192 | 310 | 502 | 813 | 1315 |
| base 32 px | 12 | 20 | 32 | 52 | 84 | 136 | 219 | 355 | 574 | 929 | 1503 |

## Size roles at 1080p / 1920×1080 and vertical equivalents

| Role | 16:9 size | Weight | Line-height | Tracking | 9:16 size | 1:1 size |
| --- | --- | --- | --- | --- | --- | --- |
| Eyebrow label | 24 px | 600 | 1.2 | +10% caps | 28 px | 20 px |
| Pill caption | 30 px | 500 | 1.3 | 0 | 35 px | 26 px |
| UI body (reconstructed) | 30 px | 400 | 1.45 | 0 | 35 px | 26 px |
| Small centred line | 44 px | 500 | 1.25 | −1% | 52 px | 37 px |
| Headline | 72 px | 600 | 1.08 | −2% | 85 px | 61 px |
| Headline large | 96 px | 650 | 1.02 | −2.5% | 113 px | 82 px |
| Payoff number | 180 px | 700 | 1.0 | −2% tabular | 212 px | 153 px |
| Giant chapter word | 300 px | 700 | 0.95 | −3% | 354 px | 255 px |
| Logo wordmark | 64 px | 650 | 1.0 | −1% | 76 px | 54 px |

## Tracking and line-height sweep by size

| Font size | Tracking | Tracking px | Line-height | Line box | Approx measure |
| --- | --- | --- | --- | --- | --- |
| 20 px | 0% | 0.0 px | 1.45 | 29 px | 185 chars/line @1920 wide |
| 24 px | 0% | 0.0 px | 1.45 | 35 px | 154 chars/line @1920 wide |
| 30 px | 0% | 0.0 px | 1.45 | 44 px | 123 chars/line @1920 wide |
| 36 px | 0% | 0.0 px | 1.45 | 52 px | 103 chars/line @1920 wide |
| 44 px | -1% | -0.4 px | 1.25 | 55 px | 84 chars/line @1920 wide |
| 56 px | -1% | -0.6 px | 1.25 | 70 px | 66 chars/line @1920 wide |
| 72 px | -2% | -1.4 px | 1.08 | 78 px | 51 chars/line @1920 wide |
| 96 px | -2% | -1.9 px | 1.08 | 104 px | 38 chars/line @1920 wide |
| 128 px | -3% | -3.8 px | 1.02 | 131 px | 29 chars/line @1920 wide |
| 180 px | -3% | -5.4 px | 1.02 | 184 px | 21 chars/line @1920 wide |
| 240 px | -4% | -9.6 px | 0.95 | 228 px | 15 chars/line @1920 wide |
| 300 px | -4% | -12.0 px | 0.95 | 285 px | 12 chars/line @1920 wide |
| 380 px | -4% | -15.2 px | 0.95 | 361 px | 10 chars/line @1920 wide |

## Reading-time table (hold after settle)

| Words | Hold | Build | Total | Guidance |
| --- | --- | --- | --- | --- |
| 1 | 600 ms | 220 ms build @220 stagger | 820 ms total beat | ok |
| 2 | 600 ms | 440 ms build @220 stagger | 1040 ms total beat | ok |
| 3 | 600 ms | 660 ms build @220 stagger | 1260 ms total beat | ok |
| 4 | 720 ms | 880 ms build @220 stagger | 1600 ms total beat | ok |
| 5 | 900 ms | 1100 ms build @220 stagger | 2000 ms total beat | ok |
| 6 | 1080 ms | 1320 ms build @220 stagger | 2400 ms total beat | ok |
| 7 | 1260 ms | 1540 ms build @220 stagger | 2800 ms total beat | ok |
| 8 | 1440 ms | 1760 ms build @220 stagger | 3200 ms total beat | split into two beats |
| 9 | 1620 ms | 1980 ms build @220 stagger | 3600 ms total beat | split into two beats |
| 10 | 1800 ms | 2200 ms build @220 stagger | 4000 ms total beat | split into two beats |
| 11 | 1980 ms | 2420 ms build @220 stagger | 4400 ms total beat | split into two beats |
| 12 | 2160 ms | 2640 ms build @220 stagger | 4800 ms total beat | split into two beats |

## Weight contrast pairs

| Pair | Contrast | Use |
| --- | --- | --- |
| 400 body / 600 headline | moderate | Calm product films |
| 500 line / 700 keyword | strong | Keyword emphasis without colour |
| 400 muted / 650 ink | hierarchy by weight+colour | Captions over UI |
| 600 eyebrow caps / 400 body | label system | Chapter/section markers |
| 700 giant / 500 small line | shout/whisper | Size oscillation beats |

## Kinetic-type timing recap

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 60 ms | 1.4 (1) | 1.5 (2) | 1.8 (2) | 3.6 (4) |
| 150 ms | 3.6 (4) | 3.8 (4) | 4.5 (4) | 9.0 (9) |
| 220 ms | 5.3 (5) | 5.5 (6) | 6.6 (7) | 13.2 (13) |
| 300 ms | 7.2 (7) | 7.5 (8) | 9.0 (9) | 18.0 (18) |
| 450 ms | 10.8 (11) | 11.2 (11) | 13.5 (14) | 27.0 (27) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1700 ms | 40.8 (41) | 42.5 (42) | 51.0 (51) | 102.0 (102) |

## Mistakes

| Mistake | Why | Fix |
| --- | --- | --- |
| Second font per scene | Amateur collage | One family; size/weight/colour hierarchy |
| ALL CAPS headlines | Shouts constantly, reads slower | Sentence case; caps for giant/eyebrow only |
| Default tracking at giant size | Gappy, unstyled | −2 to −4% tracking |
| Proportional counter digits | Width jitter | Tabular nums + reserved width |
| Headline + UI text same weight | Two reading tasks collide | Dim/shrink one while other reads |
| Line >7 words kinetic | Hold balloons, rhythm dies | Split beats; one idea per line |


## Appendix — Hierarchy systems by ratio, base and format

### Ratio 1.25, 16:9 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 24 px | 600 | 12 px avg char | 154 chars/line |
| Pill caption | 30 px | 500 | 16 px avg char | 123 chars/line |
| Small line | 38 px | 500 | 20 px avg char | 97 chars/line |
| Headline | 59 px | 600 | 31 px avg char | 63 chars/line |
| Headline large | 73 px | 650 | 38 px avg char | 51 chars/line |
| Payoff number | 114 px | 700 | 59 px avg char | 32 chars/line |
| Giant word | 179 px | 700 | 93 px avg char | 21 chars/line |

### Ratio 1.25, 9:16 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 28 px | 600 | 15 px avg char | 74 chars/line |
| Pill caption | 35 px | 500 | 18 px avg char | 59 chars/line |
| Small line | 44 px | 500 | 23 px avg char | 47 chars/line |
| Headline | 69 px | 600 | 36 px avg char | 30 chars/line |
| Headline large | 86 px | 650 | 45 px avg char | 24 chars/line |
| Payoff number | 135 px | 700 | 70 px avg char | 15 chars/line |
| Giant word | 211 px | 700 | 110 px avg char | 10 chars/line |

### Ratio 1.25, 1:1 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 20 px | 600 | 10 px avg char | 104 chars/line |
| Pill caption | 26 px | 500 | 14 px avg char | 80 chars/line |
| Small line | 32 px | 500 | 17 px avg char | 65 chars/line |
| Headline | 50 px | 600 | 26 px avg char | 42 chars/line |
| Headline large | 62 px | 650 | 32 px avg char | 33 chars/line |
| Payoff number | 97 px | 700 | 50 px avg char | 21 chars/line |
| Giant word | 152 px | 700 | 79 px avg char | 14 chars/line |

### Ratio 1.25, 4:5 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 25 px | 600 | 13 px avg char | 83 chars/line |
| Pill caption | 32 px | 500 | 17 px avg char | 65 chars/line |
| Small line | 39 px | 500 | 20 px avg char | 53 chars/line |
| Headline | 62 px | 600 | 32 px avg char | 33 chars/line |
| Headline large | 77 px | 650 | 40 px avg char | 27 chars/line |
| Payoff number | 120 px | 700 | 62 px avg char | 17 chars/line |
| Giant word | 188 px | 700 | 98 px avg char | 11 chars/line |

### Ratio 1.333, 16:9 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 23 px | 600 | 12 px avg char | 161 chars/line |
| Pill caption | 30 px | 500 | 16 px avg char | 123 chars/line |
| Small line | 40 px | 500 | 21 px avg char | 92 chars/line |
| Headline | 71 px | 600 | 37 px avg char | 52 chars/line |
| Headline large | 95 px | 650 | 49 px avg char | 39 chars/line |
| Payoff number | 168 px | 700 | 87 px avg char | 22 chars/line |
| Giant word | 299 px | 700 | 155 px avg char | 12 chars/line |

### Ratio 1.333, 9:16 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 27 px | 600 | 14 px avg char | 77 chars/line |
| Pill caption | 35 px | 500 | 18 px avg char | 59 chars/line |
| Small line | 47 px | 500 | 24 px avg char | 44 chars/line |
| Headline | 84 px | 600 | 44 px avg char | 25 chars/line |
| Headline large | 112 px | 650 | 58 px avg char | 19 chars/line |
| Payoff number | 199 px | 700 | 103 px avg char | 10 chars/line |
| Giant word | 353 px | 700 | 184 px avg char | 6 chars/line |

### Ratio 1.333, 1:1 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 19 px | 600 | 10 px avg char | 109 chars/line |
| Pill caption | 26 px | 500 | 14 px avg char | 80 chars/line |
| Small line | 34 px | 500 | 18 px avg char | 61 chars/line |
| Headline | 60 px | 600 | 31 px avg char | 35 chars/line |
| Headline large | 81 px | 650 | 42 px avg char | 26 chars/line |
| Payoff number | 143 px | 700 | 74 px avg char | 15 chars/line |
| Giant word | 254 px | 700 | 132 px avg char | 8 chars/line |

### Ratio 1.333, 4:5 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 24 px | 600 | 12 px avg char | 87 chars/line |
| Pill caption | 32 px | 500 | 17 px avg char | 65 chars/line |
| Small line | 42 px | 500 | 22 px avg char | 49 chars/line |
| Headline | 75 px | 600 | 39 px avg char | 28 chars/line |
| Headline large | 99 px | 650 | 51 px avg char | 21 chars/line |
| Payoff number | 177 px | 700 | 92 px avg char | 12 chars/line |
| Giant word | 314 px | 700 | 163 px avg char | 7 chars/line |

### Ratio 1.5, 16:9 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 20 px | 600 | 10 px avg char | 185 chars/line |
| Pill caption | 30 px | 500 | 16 px avg char | 123 chars/line |
| Small line | 45 px | 500 | 23 px avg char | 82 chars/line |
| Headline | 101 px | 600 | 53 px avg char | 37 chars/line |
| Headline large | 152 px | 650 | 79 px avg char | 24 chars/line |
| Payoff number | 342 px | 700 | 178 px avg char | 11 chars/line |
| Giant word | 769 px | 700 | 400 px avg char | 5 chars/line |

### Ratio 1.5, 9:16 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 24 px | 600 | 12 px avg char | 87 chars/line |
| Pill caption | 35 px | 500 | 18 px avg char | 59 chars/line |
| Small line | 53 px | 500 | 28 px avg char | 39 chars/line |
| Headline | 119 px | 600 | 62 px avg char | 17 chars/line |
| Headline large | 179 px | 650 | 93 px avg char | 12 chars/line |
| Payoff number | 403 px | 700 | 210 px avg char | 5 chars/line |
| Giant word | 907 px | 700 | 472 px avg char | 2 chars/line |

### Ratio 1.5, 1:1 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 17 px | 600 | 9 px avg char | 122 chars/line |
| Pill caption | 26 px | 500 | 14 px avg char | 80 chars/line |
| Small line | 38 px | 500 | 20 px avg char | 55 chars/line |
| Headline | 86 px | 600 | 45 px avg char | 24 chars/line |
| Headline large | 129 px | 650 | 67 px avg char | 16 chars/line |
| Payoff number | 290 px | 700 | 151 px avg char | 7 chars/line |
| Giant word | 654 px | 700 | 340 px avg char | 3 chars/line |

### Ratio 1.5, 4:5 (base 30 px)

| Role | Size | Weight | Avg char width | Measure |
| --- | --- | --- | --- | --- |
| Eyebrow | 21 px | 600 | 11 px avg char | 99 chars/line |
| Pill caption | 32 px | 500 | 17 px avg char | 65 chars/line |
| Small line | 47 px | 500 | 24 px avg char | 44 chars/line |
| Headline | 106 px | 600 | 55 px avg char | 20 chars/line |
| Headline large | 159 px | 650 | 83 px avg char | 13 chars/line |
| Payoff number | 359 px | 700 | 187 px avg char | 6 chars/line |
| Giant word | 807 px | 700 | 420 px avg char | 3 chars/line |

## Word-count × stagger build-time matrix

| Words | 120 ms stagger | 180 ms | 220 ms | 300 ms | 500 ms (dread/luxury) |
| --- | --- | --- | --- | --- | --- |
| 1 | 120 ms | 180 ms | 220 ms | 300 ms | 500 ms |
| 2 | 240 ms | 360 ms | 440 ms | 600 ms | 1000 ms |
| 3 | 360 ms | 540 ms | 660 ms | 900 ms | 1500 ms |
| 4 | 480 ms | 720 ms | 880 ms | 1200 ms | 2000 ms |
| 5 | 600 ms | 900 ms | 1100 ms | 1500 ms | 2500 ms |
| 6 | 720 ms | 1080 ms | 1320 ms | 1800 ms | 3000 ms |
| 7 | 840 ms | 1260 ms | 1540 ms | 2100 ms | 3500 ms |
| 8 | 960 ms | 1440 ms | 1760 ms | 2400 ms | 4000 ms |
| 9 | 1080 ms | 1620 ms | 1980 ms | 2700 ms | 4500 ms |
| 10 | 1200 ms | 1800 ms | 2200 ms | 3000 ms | 5000 ms |
