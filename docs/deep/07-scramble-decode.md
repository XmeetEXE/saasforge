# Deep dive — Scramble / decode

*Also called: text scramble, glitch decode, hacker type. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

Characters cycle through random glyphs and resolve left-to-right into the real word, 50–70 ms per character. Text appears to be decrypted, computed, or tuned in — language arriving from noise, which is chaos→order at character scale.

## Narrative job

Scramble brands a film as technical/precise and dramatises 'raw data becomes meaning': search results resolving, AI output forming, codes/labels locking in. Used as a system (every label scrambles) it is an identity; used once it is punctuation.

## Use it when

- Technical/security/AI brand grammar, consistently applied.
- Data→meaning beats: query resolves, record identified, status computed.
- Chapter labels, coordinates, timestamps, blueprint annotations.

## Avoid it when

- Emotional/human copy — scrambling 'We care' reads as a robot pretending.
- Long sentences: scramble is for words/labels (≤24 chars per line ideally).
- Brands whose grammar is warm/organic; scramble fights the identity.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so layout never reflows. |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle accent→ink. |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| **Total (typical)** |  | **1670 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Resolve rate | 50–70 ms/char | 60 ms/char | Total = chars × rate. 12 chars ≈ 720 ms. Above 80 ms/char feels like loading; below 40 ms is a flicker. |
| Glyph set | 8–16 chars, brand-flavoured | !<>-_\/[]{}=+*^?# | Glyphs should share the typeface's weight; random emoji/letters read as spam. Digits for data, symbols for code. |
| Cycle interval | 30–50 ms | 40 ms | Faster cycling = higher energy/noise; slower = deliberate computation. |
| Layout stability | fixed slots / monospace | mandatory | Reflowing text during scramble is the #1 amateur tell. Reserve final width. |
| Colour | noise grey/accent → ink | accent tail | Unresolved tail in accent, locked chars ink: reading order is visible. |
| Simultaneous scrambles | ≤3 lines, staggered 150 ms | 1–2 | Everything scrambling at once = slot machine. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `none` | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | — | 50% | 90% | 1.00× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |

## GSAP implementation

```js
// Scramble decode: resolve L->R, fixed layout, accent tail.
// Element must be monospace or width-reserved to avoid reflow.
function scramble(tl, el, text, at, msPerChar = 60) {
  const glyphs = "!<>-_\\/[]{}=+*^?#";
  const state = { p: 0 };
  tl.to(state, { p: 1, ease: "none",
    duration: (text.length * msPerChar) / 1000 + 0.3,
    onUpdate() {
      const done = Math.floor(state.p * text.length);
      el.textContent = text.split("").map((c, i) =>
        c === " " ? " " :
        i < done ? c :
        glyphs[Math.floor(Math.random() * glyphs.length)]).join("");
    },
    onComplete: () => { el.textContent = text; } }, at);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Full-system scramble | Every label/headline decodes; set design is blueprint/selection-box. Identity-level commitment. | See scenario library (Appendix B) for category fits |
| Data resolve | Numbers/codes scramble into a verified value; counter then takes over. | See scenario library (Appendix B) for category fits |
| Reverse scramble (redact) | Resolved text scrambles back to noise: privacy/redaction story. Powerful for security products. | See scenario library (Appendix B) for category fits |
| Scramble swap | Word A scrambles into word B same length; transformation at character level. | See scenario library (Appendix B) for category fits |
| Partial scramble | Only keyword scrambles; rest of line kinetic-types normally. Restraint version. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Layout reflow | Proportional font + changing glyphs = jittering line. | Monospace/fixed slots; reserve final width. |
| Scramble on warm copy | Tone clash; robot voice. | Reserve for technical/data language. |
| Too slow | Loading-screen energy; viewer waits instead of watching. | 50–70 ms/char; cap line length. |
| Random letters as glyphs | Reads as typo storm, not computation. | Symbol/digit glyph set matched to brand. |
| No hold after decode | Resolved word exits before reading. | ≥800 ms hold; lock flash punctuation. |

## Fictional worked examples

- **Atelier (fictional design tool):** All labels decode inside selection boxes; headline 'Precision, by default.' resolves char by char as cursor drags guides.
- **Vaultline (fictional security):** Customer record scrambles to redacted blocks, then only authorised fields decode back. Privacy shown, not claimed.
- **Nimbus (fictional, restraint version):** Only the word 'sorted' scrambles in; rest of film stays warm kinetic type. One technical punctuation mark.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 720 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Scramble / decode as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.90 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.95 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.21 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.28 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 1.50 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 1.55 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.81 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.88 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 2.70 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 2.75 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.01 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.08 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.32 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.37 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.63 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.70 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.80 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.85 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 5.11 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 5.18 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 5.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.30 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.35 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.61 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.68 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 5.52 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 5.57 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 5.83 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 5.90 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 5.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `none` t→90% | `power2.out` t→90% | `power3.out` t→90% |
| --- | --- | --- | --- |
| 200 ms | 180 ms | 107 ms | 88 ms |
| 400 ms | 360 ms | 214 ms | 175 ms |
| 720 ms | 648 ms | 386 ms | 315 ms |
| 1000 ms | 900 ms | 536 ms | 438 ms |
| 1500 ms | 1350 ms | 804 ms | 657 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `none` | none | none | 1.00× | 50% | 90% | general use |
| `power2.out` | none | none | 3.00× | 21% | 54% | general use |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `none` (peak-velocity factor 1.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 200 ms | 400 ms | 720 ms | 1000 ms | 1500 ms |
| --- | --- | --- | --- | --- | --- |
| 0 px | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 24 px | 120 / 120 | 60 / 60 | 33 / 33 | 24 / 24 | 16 / 16 |
| 60 px | 300 / 300 | 150 / 150 | 83 / 83 | 60 / 60 | 40 / 40 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 60 ms stagger | 120 ms stagger | 150 ms stagger | 250 ms stagger |
| --- | --- | --- | --- | --- |
| 2 | 60 ms | 120 ms | 150 ms | 250 ms |
| 3 | 120 ms | 240 ms | 300 ms | 500 ms |
| 4 | 180 ms | 360 ms | 450 ms | 750 ms |
| 5 | 240 ms | 480 ms | 600 ms | 1000 ms |
| 6 | 300 ms | 600 ms | 750 ms | 1250 ms |
| 7 | 360 ms | 720 ms | 900 ms | 1500 ms |
| 8 | 420 ms | 840 ms | 1050 ms | 1750 ms |
| 9 | 480 ms | 960 ms | 1200 ms | 2000 ms |
| 10 | 540 ms | 1080 ms | 1350 ms | 2250 ms |
| 11 | 600 ms | 1200 ms | 1500 ms | 2500 ms |
| 12 | 660 ms | 1320 ms | 1650 ms | 2750 ms |
| 13 | 720 ms | 1440 ms | 1800 ms | 3000 ms |
| 14 | 780 ms | 1560 ms | 1950 ms | 3250 ms |
| 15 | 840 ms | 1680 ms | 2100 ms | 3500 ms |
| 16 | 900 ms | 1800 ms | 2250 ms | 3750 ms |
| 17 | 960 ms | 1920 ms | 2400 ms | 4000 ms |
| 18 | 1020 ms | 2040 ms | 2550 ms | 4250 ms |
| 19 | 1080 ms | 2160 ms | 2700 ms | 4500 ms |
| 20 | 1140 ms | 2280 ms | 2850 ms | 4750 ms |
| 21 | 1200 ms | 2400 ms | 3000 ms | 5000 ms |
| 22 | 1260 ms | 2520 ms | 3150 ms | 5250 ms |
| 23 | 1320 ms | 2640 ms | 3300 ms | 5500 ms |
| 24 | 1380 ms | 2760 ms | 3450 ms | 5750 ms |
| 25 | 1440 ms | 2880 ms | 3600 ms | 6000 ms |
| 26 | 1500 ms | 3000 ms | 3750 ms | 6250 ms |
| 27 | 1560 ms | 3120 ms | 3900 ms | 6500 ms |
| 28 | 1620 ms | 3240 ms | 4050 ms | 6750 ms |
| 29 | 1680 ms | 3360 ms | 4200 ms | 7000 ms |
| 30 | 1740 ms | 3480 ms | 4350 ms | 7250 ms |
| 31 | 1800 ms | 3600 ms | 4500 ms | 7500 ms |
| 32 | 1860 ms | 3720 ms | 4650 ms | 7750 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 120 ms | 2.9 (3) | 3.0 (3) | 3.6 (4) | 7.2 (7) |
| 150 ms | 3.6 (4) | 3.8 (4) | 4.5 (4) | 9.0 (9) |
| 200 ms | 4.8 (5) | 5.0 (5) | 6.0 (6) | 12.0 (12) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 400 ms | 9.6 (10) | 10.0 (10) | 12.0 (12) | 24.0 (24) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 720 ms | 17.3 (17) | 18.0 (18) | 21.6 (22) | 43.2 (43) |
| 800 ms | 19.2 (19) | 20.0 (20) | 24.0 (24) | 48.0 (48) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |

### C6. Format scaling

Reference Scramble / decode: 720 ms / 24 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 720 ms | 24 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 520 ms | 28 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 610 ms | 26 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 580 ms | 27 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 830 ms | 23 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 720 ms Scramble / decode beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 720 ms | 12.0% of film | supporting beat | 8 such beats would fill the film |
| 10 s | 720 ms | 7.2% of film | supporting beat | 14 such beats would fill the film |
| 15 s | 720 ms | 4.8% of film | punctuation only | 21 such beats would fill the film |
| 24 s | 720 ms | 3.0% of film | punctuation only | 33 such beats would fill the film |
| 30 s | 720 ms | 2.4% of film | punctuation only | 42 such beats would fill the film |
| 45 s | 720 ms | 1.6% of film | punctuation only | 62 such beats would fill the film |
| 60 s | 720 ms | 1.2% of film | punctuation only | 83 such beats would fill the film |
| 90 s | 720 ms | 0.8% of film | punctuation only | 125 such beats would fill the film |

### C8. Easing progress samples



## Appendix D — QC, accessibility, sound sync and failure diagnostics

### D1. Frame-by-frame QC checklist

| # | Check | Review at | Method |
| --- | --- | --- | --- |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 3 | One accent colour; semantic colour only at true state change. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 3 | One accent colour; semantic colour only at true state change. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 3 | One accent colour; semantic colour only at true state change. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |

### D2. Accessibility and reduced-motion equivalents

| Need | Equivalent design | Principle |
| --- | --- | --- |
| Vestibular / reduced motion | Replace travel with crossfade + scale ≤1.03; keep state change and hold identical | Meaning preserved, motion removed |
| Muted autoplay | Type carries claim; proof is a UI state, not a voiceover line | Story readable silent |
| Captions (VO films) | Caption line never overlaps technique's focal area; kinetic type and captions do not duplicate | One reading task at a time |
| Colour-vision deficiency | Semantic states also differ by icon/label/position, never colour alone | Tick + label, not just green |
| Photosensitivity | No flash >3 per second; bloom/wash punctuation ≤400 ms and ≤1 per beat | Stay within broadcast flash guidance |
| Low vision | Focal text ≥28 px at 1080p equivalent; contrast ≥4.5:1 for essential text | Check at delivery size |
| Cognitive load | One idea per beat; hold scales with word count (~180 ms/word) | Reading time protected |

### D3. Sound-sync map

| Phase | Cue offset | Cue | Level guidance |
| --- | --- | --- | --- |
| Noise onset | 0 ms | none or room tone | — |
| Resolve sweep | 120 ms | none or room tone | — |
| Lock flash | 720 ms | precise click / tick | −18 to −12 dBFS peak, short decay |
| Hold | 870 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Scramble looks like glitch art | Glyphs too varied, RGB split added | One colour, symbol set, no chromatic aberration unless brand. |
| Decode feels endless | Line too long / rate too slow | Shorten line; 60 ms/char; stagger lines. |
| Final char never locks visually | No lock punctuation | Accent flash / underline draw on completion. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `06-orbit-ring.md` · Next: `08-status-thread.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
