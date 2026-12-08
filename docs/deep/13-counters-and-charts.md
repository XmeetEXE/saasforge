# Deep dive — Counters and charts

*Also called: count-up, chart drama, data as emotion. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

Numbers count, bars grow, lines draw and crash and recover — synchronised so the number and the shape tell one story. Data visualisation as narrative: shock fast, relief slow, last digits decelerating into a value the viewer is meant to feel.

## Narrative job

Counters/charts prove scale and change: growth, savings, time returned, revenue recovered. Synced to UI state (chart grows as counter climbs, bubble expands, bar fills) they turn a metric into an event. Unsynced, they are decoration with digits.

## Use it when

- Payoff metrics that are real or clearly labelled illustrative.
- Before/after change: crash fast (~200 ms), recovery slow (~2000 ms).
- Progress proof: 75→100%, records synced, tasks done.

## Avoid it when

- Invented metrics presented as results — label illustrative data, always.
- Counting to a number nobody cares about; counter needs a stake established earlier.
- Chart shapes implying data you do not have (fake granularity).

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same easing curve. |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| **Total (typical)** |  | **5400 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Count duration | 560–2000 ms ease-out | 1400 ms | Longer for larger emotional weight. Steps must shrink: ease-out means early jumps big, final increments single digits. |
| Number formatting | tabular figures, commas, fixed width | mandatory | Proportional digits jitter width; tabular nums + reserved width keep layout still. |
| Sync | counter, chart, bar share one progress value | single tween driver | One progress object drives all: number, line draw (strokeDashoffset), bar scaleY. Separate tweens drift apart. |
| Cliff / recovery | cliff ~200 ms, recovery ~2000 ms | 10:1 ratio | Shock fast, relief slow is emotional physics. Reverse ratio feels wrong even if viewer cannot say why. |
| Digit size | payoff number 120–320 px at 1080p | 180 px | Number is hero; label small. Unit (%, $, hrs) at 40–55% digit size, baseline aligned. |
| Colour | neutral counting, semantic at arrival | green/red only at truth | Counting in green pre-judges; colour arrives with final value. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

## GSAP implementation

```js
// One progress driver: counter + chart + bar stay synced.
// Illustrative data must be labelled as such in the film.
function counterChart(tl, els, target, at) {
  const state = { p: 0 };
  const line = els.line, len = line.getTotalLength();
  line.style.strokeDasharray = len;
  tl.to(state, { p: 1, duration: 1.6, ease: "expo.out", at,
    onUpdate() {
      const v = Math.round(target * state.p);
      els.number.textContent = v.toLocaleString("en-US");
      line.style.strokeDashoffset = len * (1 - state.p);
      els.bar.style.transform = `scaleY(${state.p})`;
      els.dot.style.offsetDistance = `${state.p * 100}%`;
    } }, at)
    .to(els.number, { color: "var(--success)", scale: 1.04,
        duration: 0.25, ease: "power2.out" }, at + 1.6)
    .to(els.number, { scale: 1, duration: 0.3 }, at + 1.85);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Crash/recovery | Line cliffs 200 ms red, recovers 2000 ms to above start; counter follows both ways. | See scenario library (Appendix B) for category fits |
| Avatar wall counter | Avatars populate wall as counter climbs: number becomes people. | See scenario library (Appendix B) for category fits |
| Bubble growth | Circle area (not radius) proportional to value; counter inside bubble. | See scenario library (Appendix B) for category fits |
| Bar race | Bars grow stagger 150 ms, winner bar accent, others grey; values append at bar ends. | See scenario library (Appendix B) for category fits |
| Progress ring | Ring fills to 100%, centre % counts, tick morph at completion (status-thread cousin). | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Linear counting | Constant increments = slot machine / loading. | Ease-out; last digits slow visibly. |
| Unsynced chart and number | Two tweens, two easings; eye catches drift. | Single progress driver for all elements. |
| Jittering digits | Proportional figures change width. | Tabular nums, fixed-width container. |
| Fake precision | Counting to 1,284,392 implies measurement you do not have. | Round illustrative values; label them. |
| No hold on final value | Number arrives and exits; payoff unregistered. | ≥1000 ms hold with label. |

## Fictional worked examples

- **Ledgerly (fictional):** Revenue line cliffs in 200 ms (missed invoices), recovers over 2000 ms past start as approvals tick; counter synced, labelled illustrative.
- **Nimbus (fictional):** 0→12 tasks counter ease-out 1200 ms as cards check into Today column; final '12 done' pill holds.
- **Fernway (fictional):** Progress 75→100% over 1600 ms expo.out, ring fills, tick morph, confetti once — completion as event.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 1400 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Counters and charts as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.90 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.11 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 1.47 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 1.52 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 2.04 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 2.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 1.50 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.71 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 2.07 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2.12 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 2.64 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 2.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 2.70 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 2.91 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.27 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.32 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 3.84 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 3.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.32 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.53 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.89 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.94 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.46 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.80 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 5.01 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 5.37 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 5.42 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.94 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.30 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.51 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.87 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.92 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.44 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 5.52 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 5.73 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 6.09 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 6.14 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 6.66 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 6.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `expo.out` t→90% | `power3.out` t→90% | `power2.out` t→90% | `power2.in` t→90% | `sine.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 200 ms | 66 ms | 88 ms | 107 ms | 193 ms | 159 ms |
| 560 ms | 186 ms | 245 ms | 300 ms | 541 ms | 445 ms |
| 1000 ms | 332 ms | 438 ms | 536 ms | 966 ms | 796 ms |
| 1400 ms | 466 ms | 613 ms | 750 ms | 1352 ms | 1114 ms |
| 2000 ms | 665 ms | 876 ms | 1072 ms | 1931 ms | 1591 ms |
| 3000 ms | 998 ms | 1314 ms | 1608 ms | 2896 ms | 2386 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `power2.out` | none | none | 3.00× | 21% | 54% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `expo.out` (peak-velocity factor 6.92× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 200 ms | 560 ms | 1000 ms | 1400 ms | 2000 ms | 3000 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 100 px | 500 / 3,460 | 179 / 1,236 | 100 / 692 | 71 / 494 | 50 / 346 | 33 / 231 |
| 240 px | 1,200 / 8,303 | 429 / 2,965 | 240 / 1,661 | 171 / 1,186 | 120 / 830 | 80 / 554 |
| 480 px | 2,400 / 16,607 | 857 / 5,931 | 480 / 3,321 | 343 / 2,372 | 240 / 1,661 | 160 / 1,107 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 100 ms stagger | 200 ms stagger | 300 ms stagger |
| --- | --- | --- | --- |
| 2 | 100 ms | 200 ms | 300 ms |
| 3 | 200 ms | 400 ms | 600 ms |
| 4 | 300 ms | 600 ms | 900 ms |
| 5 | 400 ms | 800 ms | 1200 ms |
| 6 | 500 ms | 1000 ms | 1500 ms |
| 7 | 600 ms | 1200 ms | 1800 ms |
| 8 | 700 ms | 1400 ms | 2100 ms |
| 9 | 800 ms | 1600 ms | 2400 ms |
| 10 | 900 ms | 1800 ms | 2700 ms |
| 11 | 1000 ms | 2000 ms | 3000 ms |
| 12 | 1100 ms | 2200 ms | 3300 ms |
| 13 | 1200 ms | 2400 ms | 3600 ms |
| 14 | 1300 ms | 2600 ms | 3900 ms |
| 15 | 1400 ms | 2800 ms | 4200 ms |
| 16 | 1500 ms | 3000 ms | 4500 ms |
| 17 | 1600 ms | 3200 ms | 4800 ms |
| 18 | 1700 ms | 3400 ms | 5100 ms |
| 19 | 1800 ms | 3600 ms | 5400 ms |
| 20 | 1900 ms | 3800 ms | 5700 ms |
| 21 | 2000 ms | 4000 ms | 6000 ms |
| 22 | 2100 ms | 4200 ms | 6300 ms |
| 23 | 2200 ms | 4400 ms | 6600 ms |
| 24 | 2300 ms | 4600 ms | 6900 ms |
| 25 | 2400 ms | 4800 ms | 7200 ms |
| 26 | 2500 ms | 5000 ms | 7500 ms |
| 27 | 2600 ms | 5200 ms | 7800 ms |
| 28 | 2700 ms | 5400 ms | 8100 ms |
| 29 | 2800 ms | 5600 ms | 8400 ms |
| 30 | 2900 ms | 5800 ms | 8700 ms |
| 31 | 3000 ms | 6000 ms | 9000 ms |
| 32 | 3100 ms | 6200 ms | 9300 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 200 ms | 4.8 (5) | 5.0 (5) | 6.0 (6) | 12.0 (12) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 560 ms | 13.4 (13) | 14.0 (14) | 16.8 (17) | 33.6 (34) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 800 ms | 19.2 (19) | 20.0 (20) | 24.0 (24) | 48.0 (48) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2000 ms | 48.0 (48) | 50.0 (50) | 60.0 (60) | 120.0 (120) |
| 3000 ms | 72.0 (72) | 75.0 (75) | 90.0 (90) | 180.0 (180) |

### C6. Format scaling

Reference Counters and charts: 1400 ms / 240 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 1400 ms | 240 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 1010 ms | 283 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 1190 ms | 259 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 1120 ms | 269 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 1610 ms | 226 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 1400 ms Counters and charts beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 1400 ms | 23.3% of film | dominant beat — justify it | 4 such beats would fill the film |
| 10 s | 1400 ms | 14.0% of film | major beat | 7 such beats would fill the film |
| 15 s | 1400 ms | 9.3% of film | supporting beat | 11 such beats would fill the film |
| 24 s | 1400 ms | 5.8% of film | supporting beat | 17 such beats would fill the film |
| 30 s | 1400 ms | 4.7% of film | punctuation only | 21 such beats would fill the film |
| 45 s | 1400 ms | 3.1% of film | punctuation only | 32 such beats would fill the film |
| 60 s | 1400 ms | 2.3% of film | punctuation only | 43 such beats would fill the film |
| 90 s | 1400 ms | 1.6% of film | punctuation only | 64 such beats would fill the film |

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
| Stake established | 0 ms | none or room tone | — |
| Count / draw | 800 ms | none or room tone | — |
| Shock or arrival | 2200 ms | none or room tone | — |
| Recovery / settle | 2400 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Meaning hold | 4400 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Counter feels like loading | Linear, no stake, no arrival colour | Ease-out + stake beat + semantic arrival. |
| Chart reads as decoration | Shape unrelated to counter/story | Sync driver; shape must change meaning. |
| Final value missed | Hold too short / label competing | 1000 ms hold, label small, number hero. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `12-giant-type.md` · Next: `easing-curve-library.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
