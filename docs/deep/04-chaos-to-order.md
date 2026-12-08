# Deep dive — Chaos → order

*Also called: pain made spatial, pile-up and resolution. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

The problem is made physical: notification pills bury the frame, invoice windows rain, chips swarm and collide, cards multiply into an unmanageable deck. Then the same elements are removed, organised, collapsed or transformed — visibly, by the product's mechanism. The master story of the SaaS film, shown not said.

## Narrative job

Chaos→order converts an abstract pain ('too many tools') into a spatial fact the body understands (too much stuff, no room), then converts the product promise into a physical relief (space, calm, one thing). It is hook, argument and payoff in one gesture.

## Use it when

- Opening hook (0–15% of film): readable chaos in 1.5–3 s.
- Any 'too many X' pain: tabs, tools, messages, invoices, models, platforms.
- Before/after proof: same elements, organised — the fairest comparison a film can make.

## Avoid it when

- Chaos so dense/fast it is unreadable texture; the viewer must recognise the items as their own pain.
- Resolution by unrelated magic (fade to dashboard) — the same elements must be dealt with.
- Chaos that mocks the user; pain is the situation, never the person.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| First item lands | 0 ms | 300 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 300 ms | 1400 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. Slight rotations ±4–14°, overlaps, saturation up. |
| Peak / burial | 1700 ms | 500 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hold the discomfort briefly — relief needs something to relieve. |
| Intervention | 2200 ms | 400 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from the saturated pile. |
| Resolution | 2600 ms | 900 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturation down, alignment grid, generous space. |
| Relief hold | 3500 ms | 1100 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| **Total (typical)** |  | **4600 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Hook stagger | 570–700 ms readable chaos | 600 ms, accelerating | Each item must be recognised before the next lands — early. Acceleration sells loss of control. |
| Pile rotation | ±4–14° | ±8° | Rotation = disorder. Resolution to 0° = order. The angle change alone tells the story muted. |
| Saturation arc | chaos saturated → order calm | −30–50% saturation | Colour is a state change. Keep accent constant so identity survives the arc. |
| Peak hold | 300–700 ms | 500 ms | Too short: no discomfort. Too long: viewer leaves. One headline read is the unit. |
| Resolution duration | 600–1200 ms | 900 ms | Faster than pile-up: order should feel effortless once the product acts. Exits 50–250 ms per element, staggered 30–80 ms. |
| Element count | 5–15 readable items | 7–9 | Below 5 is a list, not chaos. Above 15 items become texture; use multiply/conveyor grammar instead. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `back.out(1.4)` | 0% | 38% | 67% | 86% | 99% | 105% | 107% | 106% | 104% | 101% | 100% | 7.1% | 14% | 33% | 4.40× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |

## GSAP implementation

```js
// Readable chaos: slow stagger first, accelerating pile-up.
// Resolution: same elements collapse into the protagonist.
function chaosOrder(tl, items, dot, at) {
  items.forEach((el, i) => {
    const gap = 0.65 - i * 0.06;              // 650ms -> ~200ms
    tl.fromTo(el,
      { y: -140, opacity: 0, rotation: gsap.utils.random(-14, 14) },
      { y: 0, opacity: 1, rotation: gsap.utils.random(-4, 4),
        duration: 0.55, ease: "back.out(1.4)" },
      at + i * Math.max(gap, 0.18));
  });
  const peak = at + 2.2;
  tl.to(items, { x: 0, y: 0, scale: 0, rotation: 0,
                 filter: "blur(6px) saturate(0.4)", opacity: 0,
                 duration: 0.7, ease: "power2.in", stagger: 0.04 }, peak)
    .fromTo(dot, { scale: 0 }, { scale: 1, duration: 0.5,
                 ease: "back.out(1.6)" }, peak + 0.55);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Pill burial | Chat/notification pills stack until frame is full; collapse into one summary pill. | See scenario library (Appendix B) for category fits |
| Invoice rain | Windows fall with slight rotation and depth blur; one invoice is followed through the workflow while others file away. | See scenario library (Appendix B) for category fits |
| Chip swarm collapse | Logo/tool chips orbit/swarm then collapse to a single point that becomes the protagonist (see chip-collapse deep dive). | See scenario library (Appendix B) for category fits |
| Deck multiplication | One card becomes a deck fanning beyond frame edges; deck resolves into one prioritised card (see deck-fan). | See scenario library (Appendix B) for category fits |
| Ghost clutter | Translucent ghost UI fragments clutter the background; product entry clears them like fog. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Unreadable chaos | Items too small/fast/dense; pain not recognised. | First 3 items slow (600 ms) and legible; accelerate after recognition. |
| Fade-to-dashboard resolution | Chaos vanishes, unrelated UI appears; no mechanism shown. | Same elements collapse/organise/transform on screen. |
| No peak hold | Pile resolves instantly; relief has nothing to relieve. | 300–700 ms peak with headline question. |
| Order still busy | Resolved frame keeps saturated colours and tight spacing. | Desaturate, align to grid, add negative space; small type. |
| Chaos returns identically | Second pile-up same as first = loop, not progress. | Each return is smaller/faster; product handles it sooner. |

## Fictional worked examples

- **Nimbus (fictional):** Seven notification pills bury frame at 600 ms stagger; 'Too many tabs open?'; pills collapse into blue dot; 'One list.' 1200 ms quiet hold.
- **Ledgerly (fictional):** Invoice windows rain for 2 s; cursor selects one; others file into a neat stack behind it as it is approved.
- **Fernway (fictional):** Onboarding checklists from five tools pile rotated; they align into one column, checks tick top to bottom, rotation settles to 0°.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 900 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Chaos → order as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 0.00 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 0.06 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 0.33 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 0.43 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 0.51 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 0.68 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chaos → order as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 0.90 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 0.96 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 1.23 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 1.33 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 1.41 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 1.58 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 1.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chaos → order as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 1.50 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 1.56 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 1.83 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 1.93 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 2.01 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 2.18 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chaos → order as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 2.70 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 2.76 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 3.03 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 3.13 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 3.21 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 3.38 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 3.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chaos → order as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 4.32 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 4.38 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 4.65 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 4.75 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 4.83 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 5.00 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 4.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chaos → order as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 4.80 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 4.86 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 5.13 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 5.23 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 5.31 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 5.48 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 5.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chaos → order as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 3.30 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 3.36 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 3.63 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 3.73 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 3.81 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 3.98 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 3.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chaos → order as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| First item lands | 5.52 s | 59 ms | One recognisable pain item (a pill, an invoice) lands readable. Recognition before overwhelm. |
| Pile-up | 5.58 s | 274 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm builds. S |
| Peak / burial | 5.85 s | 98 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctuation. Hol |
| Intervention | 5.95 s | 78 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands out from th |
| Resolution | 6.03 s | 176 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calmer: saturat |
| Relief hold | 6.20 s | 215 ms | Quiet frame, small type. The contrast with peak chaos is the emotion; do not rush it. |
| Next beat overlap | 6.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Chaos → order

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pile-up | 300 ms | 1400 ms | Items stagger in 570–700 ms apart for hook chaos (readable), accelerating to 100–200 ms as overwhelm |
| Peak / burial | 1700 ms | 500 ms | Frame is full; headline question lands ('Can't keep up?'); optional 80–400 ms colour flash as punctu |
| Intervention | 2200 ms | 400 ms | Protagonist/product enters: headline splits, dot/sparkle/cursor arrives, one accent element stands o |
| Resolution | 2600 ms | 900 ms | Same elements collapse, file themselves, check off, or morph into one ordered object. Order is calme |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Chaos → order

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Chaos → order

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Chaos → order

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Chaos → order

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Chaos → order

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Chaos → order

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Chaos → order

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `back.out(1.4)` t→90% | `power3.out` t→90% | `power2.in` t→90% | `expo.out` t→90% | `power3.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 250 ms | 81 ms | 110 ms | 241 ms | 83 ms | 166 ms |
| 500 ms | 163 ms | 219 ms | 483 ms | 166 ms | 333 ms |
| 900 ms | 293 ms | 394 ms | 869 ms | 299 ms | 599 ms |
| 1400 ms | 456 ms | 613 ms | 1352 ms | 466 ms | 932 ms |
| 2000 ms | 651 ms | 876 ms | 1931 ms | 665 ms | 1332 ms |
| 3000 ms | 976 ms | 1314 ms | 2896 ms | 998 ms | 1998 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `back.out(1.4)` | 7.06% | none | 4.40× | 14% | 33% | small elements only |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `power3.inOut` | none | none | 3.99× | 50% | 67% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `back.out(1.4)` (peak-velocity factor 4.40× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 250 ms | 500 ms | 900 ms | 1400 ms | 2000 ms | 3000 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 120 px | 480 / 2,111 | 240 / 1,055 | 133 / 586 | 86 / 377 | 60 / 264 | 40 / 176 |
| 300 px | 1,200 / 5,277 | 600 / 2,638 | 333 / 1,466 | 214 / 942 | 150 / 660 | 100 / 440 |
| 600 px | 2,400 / 10,553 | 1,200 / 5,277 | 667 / 2,931 | 429 / 1,884 | 300 / 1,319 | 200 / 879 |
| 900 px | 3,600 / 15,830 | 1,800 / 7,915 | 1,000 / 4,397 | 643 / 2,827 | 450 / 1,979 | 300 / 1,319 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 30 ms stagger | 80 ms stagger | 150 ms stagger | 300 ms stagger | 600 ms stagger | 700 ms stagger |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 30 ms | 80 ms | 150 ms | 300 ms | 600 ms | 700 ms |
| 3 | 60 ms | 160 ms | 300 ms | 600 ms | 1200 ms | 1400 ms |
| 4 | 90 ms | 240 ms | 450 ms | 900 ms | 1800 ms | 2100 ms |
| 5 | 120 ms | 320 ms | 600 ms | 1200 ms | 2400 ms | 2800 ms |
| 6 | 150 ms | 400 ms | 750 ms | 1500 ms | 3000 ms | 3500 ms |
| 7 | 180 ms | 480 ms | 900 ms | 1800 ms | 3600 ms | 4200 ms |
| 8 | 210 ms | 560 ms | 1050 ms | 2100 ms | 4200 ms | 4900 ms |
| 9 | 240 ms | 640 ms | 1200 ms | 2400 ms | 4800 ms | 5600 ms |
| 10 | 270 ms | 720 ms | 1350 ms | 2700 ms | 5400 ms | 6300 ms |
| 11 | 300 ms | 800 ms | 1500 ms | 3000 ms | 6000 ms | 7000 ms |
| 12 | 330 ms | 880 ms | 1650 ms | 3300 ms | 6600 ms | 7700 ms |
| 13 | 360 ms | 960 ms | 1800 ms | 3600 ms | 7200 ms | 8400 ms |
| 14 | 390 ms | 1040 ms | 1950 ms | 3900 ms | 7800 ms | 9100 ms |
| 15 | 420 ms | 1120 ms | 2100 ms | 4200 ms | 8400 ms | 9800 ms |
| 16 | 450 ms | 1200 ms | 2250 ms | 4500 ms | 9000 ms | 10500 ms |
| 17 | 480 ms | 1280 ms | 2400 ms | 4800 ms | 9600 ms | 11200 ms |
| 18 | 510 ms | 1360 ms | 2550 ms | 5100 ms | 10200 ms | 11900 ms |
| 19 | 540 ms | 1440 ms | 2700 ms | 5400 ms | 10800 ms | 12600 ms |
| 20 | 570 ms | 1520 ms | 2850 ms | 5700 ms | 11400 ms | 13300 ms |
| 21 | 600 ms | 1600 ms | 3000 ms | 6000 ms | 12000 ms | 14000 ms |
| 22 | 630 ms | 1680 ms | 3150 ms | 6300 ms | 12600 ms | 14700 ms |
| 23 | 660 ms | 1760 ms | 3300 ms | 6600 ms | 13200 ms | 15400 ms |
| 24 | 690 ms | 1840 ms | 3450 ms | 6900 ms | 13800 ms | 16100 ms |
| 25 | 720 ms | 1920 ms | 3600 ms | 7200 ms | 14400 ms | 16800 ms |
| 26 | 750 ms | 2000 ms | 3750 ms | 7500 ms | 15000 ms | 17500 ms |
| 27 | 780 ms | 2080 ms | 3900 ms | 7800 ms | 15600 ms | 18200 ms |
| 28 | 810 ms | 2160 ms | 4050 ms | 8100 ms | 16200 ms | 18900 ms |
| 29 | 840 ms | 2240 ms | 4200 ms | 8400 ms | 16800 ms | 19600 ms |
| 30 | 870 ms | 2320 ms | 4350 ms | 8700 ms | 17400 ms | 20300 ms |
| 31 | 900 ms | 2400 ms | 4500 ms | 9000 ms | 18000 ms | 21000 ms |
| 32 | 930 ms | 2480 ms | 4650 ms | 9300 ms | 18600 ms | 21700 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 300 ms | 7.2 (7) | 7.5 (8) | 9.0 (9) | 18.0 (18) |
| 400 ms | 9.6 (10) | 10.0 (10) | 12.0 (12) | 24.0 (24) |
| 500 ms | 12.0 (12) | 12.5 (12) | 15.0 (15) | 30.0 (30) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1100 ms | 26.4 (26) | 27.5 (28) | 33.0 (33) | 66.0 (66) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2000 ms | 48.0 (48) | 50.0 (50) | 60.0 (60) | 120.0 (120) |
| 3000 ms | 72.0 (72) | 75.0 (75) | 90.0 (90) | 180.0 (180) |

### C6. Format scaling

Reference Chaos → order: 900 ms / 300 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 900 ms | 300 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 650 ms | 354 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 760 ms | 324 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 720 ms | 336 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 1040 ms | 282 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 900 ms Chaos → order beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 900 ms | 15.0% of film | major beat | 7 such beats would fill the film |
| 10 s | 900 ms | 9.0% of film | supporting beat | 11 such beats would fill the film |
| 15 s | 900 ms | 6.0% of film | supporting beat | 17 such beats would fill the film |
| 24 s | 900 ms | 3.8% of film | punctuation only | 27 such beats would fill the film |
| 30 s | 900 ms | 3.0% of film | punctuation only | 33 such beats would fill the film |
| 45 s | 900 ms | 2.0% of film | punctuation only | 50 such beats would fill the film |
| 60 s | 900 ms | 1.5% of film | punctuation only | 67 such beats would fill the film |
| 90 s | 900 ms | 1.0% of film | punctuation only | 100 such beats would fill the film |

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
| First item lands | 0 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Pile-up | 300 ms | none or room tone | — |
| Peak / burial | 1700 ms | none or room tone | — |
| Intervention | 2200 ms | none or room tone | — |
| Resolution | 2600 ms | none or room tone | — |
| Relief hold | 3500 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Hook feels like a list | Stagger constant, items aligned | Accelerate stagger; add rotation/overlap/saturation. |
| Resolution feels like magic | Elements fade instead of transforming | Collapse toward protagonist point with travel + shrink. |
| Relief does not land | Cut away too fast | 1100 ms quiet hold, small type, background drift only. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `03-cursor-narration.md` · Next: `05-tunnel-dolly.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
