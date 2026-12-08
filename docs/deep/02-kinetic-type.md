# Deep dive — Kinetic typography

*Also called: type as caption, animated headline, word stagger. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

The headline itself is animated as the film's caption, narrator and rhythm section. Words arrive tinted and blurred, settle into ink, swap, split, shrink to a corner or grow to fill the frame. There is no subtitle bar and no voiceover dependency: if you mute the film and remove the UI, the type alone still tells the story.

## Narrative job

Kinetic type carries claims, questions and punchlines while UI carries proof. It sets reading order (colour sweep), emotional register (giant shout vs small whisper), and pacing (stagger is a metronome). In invisible-product films (voice, chat, API) type is the product made visible.

## Use it when

- Claim, question, or chapter beats between UI demos.
- Muted autoplay contexts (feeds) where captions must be designed, not appended.
- The product is invisible (voice/chat/automation) and dialogue must be typeset.
- A sentence can be built live and its words transformed to show the product acting on language.

## Avoid it when

- Legal/precise copy that must be read verbatim — hold it still, complete, long enough.
- More than ~7 words per beat; kinetic type punishes long sentences.
- Decorative type over busy UI: two reading tasks at once means neither is read.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| First word lands | 0 ms | 200 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 200 ms | 660 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pink. |
| Settle + read hold | 860 ms | 900 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 1760 ms | 350 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain fade alone. |
| **Total (typical)** |  | **2110 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Word stagger | 150–300 ms; 500–800 ms = dread/luxury | 220 ms | Stagger is tempo. Fast = energetic/startup; slow = premium/ominous. Keep one tempo per film, vary only at turns. |
| Entrance settle | 350–500 ms, blur 12→0, scale 1.15→1, y +40→0 | 450 ms power3.out | Arriving tinted→settled teaches reading order: the newest word glows, then joins the sentence. |
| Word swap | 400–500 ms, overlap −250 ms | 450 ms | Outgoing shrinks/blurs as incoming grows from blur. Ghost of rejected word may linger 200–400 ms at low opacity. |
| Hold after settle | 600–1400 ms | ~180 ms/word, min 600 | Reading time is not dead time; add 1–2% micro-drift or background life, not new information. |
| Exit | 200–350 ms blur+drift / tracking-out | 250 ms power2.in | Exits faster than entrances. Tracking-out (letter-spacing grows) reads as dissolving thought. |
| Keyword treatment | accent colour, weight +100, or underline draw | accent only | One keyword per line. Two accents = no accent. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `power3.in` | 0% | 0% | 0% | 1% | 3% | 6% | 13% | 24% | 41% | 66% | 100% | — | 84% | 97% | 4.00× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `back.out(1.2)` | -0% | 37% | 64% | 83% | 96% | 102% | 105% | 105% | 103% | 101% | 100% | 5.3% | 14% | 35% | 4.20× |

## GSAP implementation

```js
// Words pre-split into .word spans; keyword span has .accent.
// Arriving tinted + blurred -> settled ink. Stagger = tempo.
function kineticLine(tl, sel, at, stagger = 0.22) {
  tl.fromTo(sel,
    { y: 40, opacity: 0, filter: "blur(12px)", scale: 1.15,
      color: "var(--accent)" },
    { y: 0, opacity: 1, filter: "blur(0px)", scale: 1,
      color: "var(--ink)", duration: 0.45,
      ease: "power3.out", stagger }, at);
}
// Swap one word for another (claim -> proof word), ghost lingers.
function wordSwap(tl, outSel, inSel, at) {
  tl.to(outSel, { scale: 0.6, filter: "blur(10px)", opacity: 0.25,
                  duration: 0.45, ease: "power3.in" }, at)
    .fromTo(inSel, { scale: 1.6, filter: "blur(12px)", opacity: 0 },
      { scale: 1, filter: "blur(0px)", opacity: 1,
        duration: 0.5, ease: "power3.out" }, at + 0.25)
    .to(outSel, { opacity: 0, duration: 0.3 }, at + 0.75);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Sentence built live | Words accumulate across the whole film, each clause paid with UI proof. The final sentence is the tagline. | See scenario library (Appendix B) for category fits |
| Headline splits | Line parts left/right; product walks into the gap. Type literally makes room for the product. | See scenario library (Appendix B) for category fits |
| Dialogue as cinema | Two speakers, two type treatments (weight/colour/alignment), lines typeset at speaking rhythm 150–250 ms/word. | See scenario library (Appendix B) for category fits |
| Pill caption | Small line inside a pill at frame bottom; the whisper register between giant shouts. | See scenario library (Appendix B) for category fits |
| Typing with caret | 40–90 ms/char, caret blinks, arriving chars tinted. Only when form = message/search/clarity. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Subtitle-bar thinking | Type appended under UI instead of designed into the frame; competes with UI text. | Type gets its own beat or its own territory; UI text shrinks/dims while headline reads. |
| Every word bounces | back.out on type = cartoon; premium dies. | power3/expo out; overshoot ≤3% on single-word beats only, if at all. |
| Hold too short | Line settles and exits before it is read; viewer feels rushed, remembers nothing. | 180 ms/word after settle, minimum 600 ms; test muted at full speed. |
| All words accent | No hierarchy; eye does not know where to land. | One keyword accent, pain word semantic red, rest ink. |
| Plain fade exits | Default, forgettable, breaks continuity. | Blur+drift, tracking-out, shrink-to-corner, or camera move. |
| Sentence case abandoned | ALL CAPS everywhere shouts constantly and reads slower. | Sentence case; caps reserved for giant-type chapter beats. |

## Fictional worked examples

- **Nimbus (fictional):** 'Too many tabs open?' builds at 220 ms/word, 'tabs' red; line splits, task card walks in; later 'One list.' small centred, 1200 ms hold.
- **Calloway (fictional voice agent):** Caller line typesets left in grey, agent reply right in accent, status pill checks beneath each line — dialogue is the demo.
- **Fernway (fictional):** Sentence built across 40 s: 'Onboarding' → '+ checklists' → '+ approvals' → '= done.' Each addition triggers its UI proof.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 450 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Kinetic typography as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 0.00 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 0.04 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 0.18 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 0.38 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 0.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Kinetic typography as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 0.90 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 0.94 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 1.08 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 1.28 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 1.10 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Kinetic typography as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 1.50 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 1.54 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 1.68 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 1.88 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 1.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Kinetic typography as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 2.70 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 2.74 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 2.88 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 3.08 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 2.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Kinetic typography as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 4.32 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 4.36 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 4.50 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 4.70 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 4.52 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Kinetic typography as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 4.80 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 4.84 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 4.98 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 5.18 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 5.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Kinetic typography as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 3.30 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 3.34 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 3.48 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 3.68 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 3.50 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Kinetic typography as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.45 s (7.5% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First word lands | 5.52 s | 43 ms | Hook word or question fragment on screen within 33–200 ms of the beat. Never open on empty frame. |
| Word stagger build | 5.56 s | 141 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain word red/pin |
| Settle + read hold | 5.70 s | 192 ms | Full line readable. Hold 600–1400 ms scaled by word count (~180 ms/word minimum after settle). |
| Transform or exit | 5.90 s | 75 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Never plain  |
| Next beat overlap | 5.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Kinetic typography

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Word stagger build | 200 ms | 660 ms | Words arrive 150–300 ms apart, tinted accent/blurred, settling to ink. Keyword stays accent; pain wo |
| Transform or exit | 1760 ms | 350 ms | Words swap (blur-scale), split for product entry, shrink to corner as a label, or blur-drift out. Ne |
| Hold / read | 2110 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Kinetic typography

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Kinetic typography

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Kinetic typography

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Kinetic typography

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Kinetic typography

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Kinetic typography

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 2110 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Kinetic typography

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power3.out` t→90% | `expo.out` t→90% | `power2.in` t→90% | `power3.in` t→90% | `power2.inOut` t→90% | `back.out(1.2)` t→90% |
| --- | --- | --- | --- | --- | --- | --- |
| 150 ms | 66 ms | 50 ms | 145 ms | 146 ms | 106 ms | 52 ms |
| 250 ms | 110 ms | 83 ms | 241 ms | 244 ms | 177 ms | 87 ms |
| 350 ms | 153 ms | 116 ms | 338 ms | 341 ms | 248 ms | 122 ms |
| 450 ms | 197 ms | 150 ms | 434 ms | 439 ms | 319 ms | 157 ms |
| 600 ms | 263 ms | 200 ms | 579 ms | 585 ms | 425 ms | 209 ms |
| 900 ms | 394 ms | 299 ms | 869 ms | 877 ms | 637 ms | 313 ms |
| 1400 ms | 613 ms | 466 ms | 1352 ms | 1364 ms | 991 ms | 487 ms |
| 2000 ms | 876 ms | 665 ms | 1931 ms | 1949 ms | 1416 ms | 696 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `power3.in` | none | none | 4.00× | 84% | 97% | general use |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `back.out(1.2)` | 5.29% | none | 4.20× | 14% | 35% | small elements only |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power3.out` (peak-velocity factor 4.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 150 ms | 250 ms | 350 ms | 450 ms | 600 ms | 900 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 24 px | 160 / 640 | 96 / 384 | 69 / 274 | 53 / 213 | 40 / 160 | 27 / 107 |
| 40 px | 267 / 1,066 | 160 / 640 | 114 / 457 | 89 / 355 | 67 / 266 | 44 / 178 |
| 80 px | 533 / 2,132 | 320 / 1,279 | 229 / 914 | 178 / 711 | 133 / 533 | 89 / 355 |
| 160 px | 1,067 / 4,263 | 640 / 2,558 | 457 / 1,827 | 356 / 1,421 | 267 / 1,066 | 178 / 711 |
| 320 px | 2,133 / 8,527 | 1,280 / 5,116 | 914 / 3,654 | 711 / 2,842 | 533 / 2,132 | 356 / 1,421 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 80 ms stagger | 120 ms stagger | 150 ms stagger | 220 ms stagger | 300 ms stagger | 500 ms stagger | 700 ms stagger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 80 ms | 120 ms | 150 ms | 220 ms | 300 ms | 500 ms | 700 ms |
| 3 | 160 ms | 240 ms | 300 ms | 440 ms | 600 ms | 1000 ms | 1400 ms |
| 4 | 240 ms | 360 ms | 450 ms | 660 ms | 900 ms | 1500 ms | 2100 ms |
| 5 | 320 ms | 480 ms | 600 ms | 880 ms | 1200 ms | 2000 ms | 2800 ms |
| 6 | 400 ms | 600 ms | 750 ms | 1100 ms | 1500 ms | 2500 ms | 3500 ms |
| 7 | 480 ms | 720 ms | 900 ms | 1320 ms | 1800 ms | 3000 ms | 4200 ms |
| 8 | 560 ms | 840 ms | 1050 ms | 1540 ms | 2100 ms | 3500 ms | 4900 ms |
| 9 | 640 ms | 960 ms | 1200 ms | 1760 ms | 2400 ms | 4000 ms | 5600 ms |
| 10 | 720 ms | 1080 ms | 1350 ms | 1980 ms | 2700 ms | 4500 ms | 6300 ms |
| 11 | 800 ms | 1200 ms | 1500 ms | 2200 ms | 3000 ms | 5000 ms | 7000 ms |
| 12 | 880 ms | 1320 ms | 1650 ms | 2420 ms | 3300 ms | 5500 ms | 7700 ms |
| 13 | 960 ms | 1440 ms | 1800 ms | 2640 ms | 3600 ms | 6000 ms | 8400 ms |
| 14 | 1040 ms | 1560 ms | 1950 ms | 2860 ms | 3900 ms | 6500 ms | 9100 ms |
| 15 | 1120 ms | 1680 ms | 2100 ms | 3080 ms | 4200 ms | 7000 ms | 9800 ms |
| 16 | 1200 ms | 1800 ms | 2250 ms | 3300 ms | 4500 ms | 7500 ms | 10500 ms |
| 17 | 1280 ms | 1920 ms | 2400 ms | 3520 ms | 4800 ms | 8000 ms | 11200 ms |
| 18 | 1360 ms | 2040 ms | 2550 ms | 3740 ms | 5100 ms | 8500 ms | 11900 ms |
| 19 | 1440 ms | 2160 ms | 2700 ms | 3960 ms | 5400 ms | 9000 ms | 12600 ms |
| 20 | 1520 ms | 2280 ms | 2850 ms | 4180 ms | 5700 ms | 9500 ms | 13300 ms |
| 21 | 1600 ms | 2400 ms | 3000 ms | 4400 ms | 6000 ms | 10000 ms | 14000 ms |
| 22 | 1680 ms | 2520 ms | 3150 ms | 4620 ms | 6300 ms | 10500 ms | 14700 ms |
| 23 | 1760 ms | 2640 ms | 3300 ms | 4840 ms | 6600 ms | 11000 ms | 15400 ms |
| 24 | 1840 ms | 2760 ms | 3450 ms | 5060 ms | 6900 ms | 11500 ms | 16100 ms |
| 25 | 1920 ms | 2880 ms | 3600 ms | 5280 ms | 7200 ms | 12000 ms | 16800 ms |
| 26 | 2000 ms | 3000 ms | 3750 ms | 5500 ms | 7500 ms | 12500 ms | 17500 ms |
| 27 | 2080 ms | 3120 ms | 3900 ms | 5720 ms | 7800 ms | 13000 ms | 18200 ms |
| 28 | 2160 ms | 3240 ms | 4050 ms | 5940 ms | 8100 ms | 13500 ms | 18900 ms |
| 29 | 2240 ms | 3360 ms | 4200 ms | 6160 ms | 8400 ms | 14000 ms | 19600 ms |
| 30 | 2320 ms | 3480 ms | 4350 ms | 6380 ms | 8700 ms | 14500 ms | 20300 ms |
| 31 | 2400 ms | 3600 ms | 4500 ms | 6600 ms | 9000 ms | 15000 ms | 21000 ms |
| 32 | 2480 ms | 3720 ms | 4650 ms | 6820 ms | 9300 ms | 15500 ms | 21700 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 150 ms | 3.6 (4) | 3.8 (4) | 4.5 (4) | 9.0 (9) |
| 200 ms | 4.8 (5) | 5.0 (5) | 6.0 (6) | 12.0 (12) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 350 ms | 8.4 (8) | 8.8 (9) | 10.5 (10) | 21.0 (21) |
| 450 ms | 10.8 (11) | 11.2 (11) | 13.5 (14) | 27.0 (27) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 660 ms | 15.8 (16) | 16.5 (16) | 19.8 (20) | 39.6 (40) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2000 ms | 48.0 (48) | 50.0 (50) | 60.0 (60) | 120.0 (120) |

### C6. Format scaling

Reference Kinetic typography: 450 ms / 48 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 450 ms | 48 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 320 ms | 57 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 380 ms | 52 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 360 ms | 54 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 520 ms | 45 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 450 ms Kinetic typography beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 450 ms | 7.5% of film | supporting beat | 13 such beats would fill the film |
| 10 s | 450 ms | 4.5% of film | punctuation only | 22 such beats would fill the film |
| 15 s | 450 ms | 3.0% of film | punctuation only | 33 such beats would fill the film |
| 24 s | 450 ms | 1.9% of film | punctuation only | 53 such beats would fill the film |
| 30 s | 450 ms | 1.5% of film | punctuation only | 67 such beats would fill the film |
| 45 s | 450 ms | 1.0% of film | punctuation only | 100 such beats would fill the film |
| 60 s | 450 ms | 0.8% of film | punctuation only | 133 such beats would fill the film |
| 90 s | 450 ms | 0.5% of film | punctuation only | 200 such beats would fill the film |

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
| First word lands | 0 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Word stagger build | 200 ms | none or room tone | — |
| Settle + read hold | 860 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Transform or exit | 1760 ms | none or room tone | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Type feels frantic | Stagger <150 ms with long lines | Raise stagger or shorten line; one idea per line. |
| Type feels sleepy | Stagger >400 ms without intent | Reserve slow stagger for dread/luxury beats only. |
| Keyword not noticed | Accent too close to ink / arrives first | Keyword arrives last or stays tinted after others settle. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `01-morph.md` · Next: `03-cursor-narration.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
