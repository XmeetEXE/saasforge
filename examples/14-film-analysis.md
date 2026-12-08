# 14-film analysis — patterns, timings, references
Frame-by-frame study: dense frame extraction + native-fps bursts around
transitions + per-frame motion-energy analysis. Timings ±1 frame. Videos are
linked as references only (not included; rights with owners). Learn patterns,
never copy assets, layouts, or copy.

| Film | Dur | World | Reference |
|---|---|---|---|
| Workly | 27.9s | white + blue | https://www.youtube.com/watch?v=YMWbH7xrTHk |
| LangEase | 33.1s | white + blue | https://www.youtube.com/watch?v=SgmuplXU2iY |
| iBanPay | 48.0s | violet void | https://www.youtube.com/watch?v=wwIt5ZvROrs |
| WasteProtection | 73.4s | violet | https://www.youtube.com/watch?v=J6A7JcbkWvM |
| Solair agency | 41.4s | black-purple | https://www.youtube.com/watch?v=luoDI5Bo0w0 |
| Elyxir | 88.4s 60fps | black + emerald glass | https://www.youtube.com/watch?v=h9SkN-0lOTI |
| Commas x HighLevel | 51.1s | white + azure | https://www.youtube.com/watch?v=jnxIPiUKL6s |
| IOMI | 67.1s | black-green | https://www.youtube.com/watch?v=_Ae9F7ajQ5Y |
| Peko | 56.0s 25fps | red gradient / white | https://www.youtube.com/watch?v=PBp7_1J2iH8 |
| Lyngo | 73.7s | violet glass | https://www.youtube.com/watch?v=DvvOLP174v8 |
| Arrow | 67.7s 25fps | mono → amber/red → mono | https://www.youtube.com/watch?v=U3gOhu1cwj8 |
| Creatools | 41.3s 60fps | orange, dark/light | https://www.youtube.com/watch?v=ZTLusLzfhQ0 |
| Creative Force | 61.1s | indigo neon | https://www.youtube.com/watch?v=L3l4ePO6-5g |
| Motion Artchive | 14.2s | navy + cyan ident | https://www.youtube.com/watch?v=E54dLXSqBMM |

## Per-film essence
- **Workly:** chat pills bury frame (stagger ~600ms readable chaos), "Can't
  keep up?" + 200ms blue flash, headline splits, folder walks into upload UI.
  Chaos saturated → calm white. 1.43s true hold.
- **LangEase:** pitch = one sentence assembled live, words blur-scale swap
  400-500ms, phone tunnel dolly centre-locked text, progress 75→100 ease-out
  1.6s, confetti once, sparkle writes tagline then becomes logo, 3.7s hold.
- **iBanPay:** typed pain question, invoice windows rain, whip-pan 270ms to
  logo, ONE invoice followed email→scan→draft→approval, pill→ring→check
  morph ~2.3s, zero cuts inside beats. Mint only for success.
- **WasteProtection:** 13s typography before UI, giant cropped word fly-past
  3.6s as chapter grammar, red once = alarm, question cliffhanger, long holds.
- **Solair:** insulting boring explainers (pink single warm colour), bento
  grid + darting cursor, tiles→dots→ring→sparkle→logo morph ~1.7s, one-word
  1.2s hold, process checklist.
- **Elyxir:** model overload = glass card deck camera travels along; progress
  bar→light beam→caption→stack (one element, four jobs); ghost-word roll;
  green wash 100-200ms masks change. 60fps.
- **Commas:** 3D cursor protagonist whole film, logo morphs into cursor,
  pain→fix micro-stories, routing fork fails twice succeeds third, revenue
  counter crash/recovery, button becomes frame-filling glossy capsule.
- **IOMI:** sparkle writes type, orbits, parks as i-dot; sentence built across
  film, each clause paid with UI proof; tagline typed inside product input.
- **Peko:** 15-platform logo-chip swarm collapses, cost bill scrolls, red dot
  bounces through ghost pill-grid, card conveyor, 5.04s logo hold.
- **Lyngo:** invisible voice product sold by typeset dialogue; 35s complete
  call proof before brand reveal; status-pill thread with checks; bloom wipe.
- **Arrow:** 25s brand theatre before UI, blueprint logo draw + click ignite,
  particle stream chaos→order, colour phases, giant counters, one claim held.
- **Creatools:** orange dot→logo bookend, dark=product/light=sentence every
  beat (12 world-flip cuts), icon chips inline in sentence, avatar wall
  counter, one handwritten human line.
- **Creative Force:** search query told twice — fails, tagging fixes data,
  same search succeeds; scan dots + leader lines; cursor clicks word "clicks".
- **Motion Artchive:** 14s ident, selection box + guides as set, cursor drags
  headline bars in 3D, scramble-decode all text 50-70ms/char, one product shot.

## Cross-film grammar
1. One accent = identity; semantic colour only; single-use warm = plot.
2. No cuts, only continuity (0-5 hard cuts, world-flip/final black).
   Outgoing blur/shrink, incoming 100-400ms early, one element continuous.
3. Protagonist object narrates (cursor/sparkle/dot/folder/pill/thread).
4. Kinetic type is the caption; sentence case; keyword accent.
5. Pain spatial, then physically removed. Chaos → order is master story.
6. Proof immediately after claim, as UI state. One story > feature list.
7. Cursor actor: bezier, dwell 200-500ms, click dip + ripple.
8. 3D-tilted UI planes correcting to front; exit past camera blur.
9. Spike-and-hold rhythm; constant medium motion = amateur.
10. Camera calm, objects energetic; exits faster than entrances.
11. Glow/glass/gradient depth system; background is an actor.
12. Structure pain 0-15% → product ~25% → demo 30-70% → payoff → lockup.
13. One motif, many jobs. 14. Counters as emotion, synced, last digits slow.

## Millisecond master table
See `docs/05-timing-easing-ms-specs.md` — every range there comes from these
films. Highlights: typing 40-90ms/char; word stagger 150-300ms; card stagger
100-200ms; entrance 350-800ms; exit 50-250ms; whip ~270ms; morph 300-1000ms;
claim hold 600-1400ms; logo hold 1500-5040ms; overlap 100-400ms.
Loudness ranged -9.5 to -17.6 LUFS, several hot TP>0 — do not copy; use -14.

## Honest limits
Timing ±1 frame; easing inferred; audio loudness only (VO/SFX sync
unverified); colours read from compressed frames; small UI text approximate;
3D hero assets need real 3D; original toolchain inferred, recipes are
equivalents (HyperFrames/GSAP).
