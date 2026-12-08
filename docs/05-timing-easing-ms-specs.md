# 05 — Timing, easing, millisecond specs
Measured across 14 professional films, ±1 frame. Starting specs; adjust to
fps, scale, readability. Review frame by frame.
| Parameter | Spec |
|---|---|
| First element on screen | 33-200ms |
| Typing | 40-90ms/char, caret stays |
| Character tint → settle | 150-200ms |
| Scramble decode | 50-70ms/char, left to right |
| Headline word stagger | 150-300ms (500-800 = dread/luxury) |
| Dialogue caption words | 150-250ms/word |
| Blur → sharp entrance | 150-350ms, scale 1.6→1, blur 12→0 |
| Word blur-scale swap | 400-500ms |
| Card pop stagger | 100-200ms; rows 150-300ms; slow story ~600ms |
| Chip/icon stagger | 100-500ms by readability |
| Hook chaos stagger | 570-700ms (readable chaos) |
| Entrance settle | 350-800ms ease-out; overshoot <=3-5% small only |
| Exit | 50-250ms ease-in, always faster than entrance |
| Whip-pan | ~270ms, blur peak mid-move |
| Flash/bloom/wash punctuation | 80-400ms |
| Morph transition | 300-1000ms; complex chain to ~2300ms |
| Giant type fly-past | 1700-3600ms, pop-in <100ms |
| Sentence camera pan | ~1600ms |
| Cursor hop / dwell / click dip | 250-900 / 200-500 / 70-150ms |
| Scan sweep / route draw | ~800 / ~1200ms |
| Count-up | 560-2000ms ease-out, steps shrink |
| Chart draw / cliff / recovery | 1500-2000 / ~200 / ~2000ms |
| Next-beat overlap | 100-400ms early; frame never empty |
| Hard cuts | 0-5 per film |
## Easing
Entrances expo.out / power3.out. Camera power2.inOut / power3.inOut. Exits
power2.in / power3.in. back.out(1.3-1.7) only pills, pins, ticks. Never
bounce typography or dashboards. Motion blur: fast type/camera only.
## Motion hierarchy and ramping
Primary (protagonist/main UI) first, secondary supports, ambient never
distracts. Ramping: fast entrance → long ease tail → hold → fast exit.
Tunnel/dolly: slow-fast-slow. Spike-and-hold, never constant medium motion.
Shock fast (chart cliff ~200ms), relief slow (recovery ~2000ms).
