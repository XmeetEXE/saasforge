# Deep dive — Status thread / checklist

*Also called: status pills, progress thread, checklist dopamine. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

A vertical thread of status pills or checklist rows resolves one by one — pending → working → done, each with a tick morph, colour arrival and small tick sound. Progress becomes a visible, countable, satisfying sequence instead of a spinner or a claim.

## Narrative job

Status thread proves process: the product does steps, in order, completely. It is proof for automation, onboarding, approvals, sync, migration — anything whose value is 'it handles the sequence so you don't'. Each tick is a micro-payoff; the completed thread is the payoff.

## Use it when

- Automation/workflow proof: steps completing without human effort.
- Onboarding/migration/sync progress with named stages.
- Approval chains: requested → reviewed → approved.

## Avoid it when

- Steps that are not real product stages (invented process = UI inaccuracy).
- More than ~7 rows visible; thread becomes a wall. Window the thread (scroll) or summarise.
- All rows completing simultaneously — sequence is the meaning.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts: viewer knows the destination. |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless truly parallel). |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result may append. |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the completed state. |
| **Total (typical)** |  | **2600 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Row stagger (entry) | 120–200 ms | 160 ms | Rows are read as a list; slower than card pops, faster than headline words. |
| Per-step duration | 600–1400 ms | 900 ms | Vary by step weight: trivial steps fast, meaningful steps slower. Uniform timing = fake process. |
| Tick draw | 250–350 ms stroke | 300 ms | Check stroke draws short arm then long arm; scale pop 1.15→1 with back.out(1.6) on the circle. |
| Active indicator | pulse 1.2 s loop / progress fill | fill for known, pulse for unknown | Never show % you cannot justify; indeterminate pulse is honest. |
| Colour | pending grey → active accent → done success | semantic only | Green only at real completion of that row. Early green = lying UI. |
| Thread line | 1–2 px, fills as progress | fill synced to ticks | The connecting line filling downward is the thread metaphor made literal. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `back.out(1.6)` | 0% | 40% | 69% | 89% | 101% | 108% | 109% | 107% | 104% | 101% | 100% | 9.0% | 13% | 30% | 4.60× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

## GSAP implementation

```js
// Status thread: pending -> active -> tick, one row at a time.
// Each row: .dot (circle+check svg), .label, optional .meta.
function statusThread(tl, rows, at, step = 0.9) {
  rows.forEach((row, i) => {
    const t = at + i * step;
    tl.to(row, { opacity: 1, y: 0, duration: 0.4,
                 ease: "power3.out" }, at + i * 0.16)
      .to(row.querySelector(".dot"),
          { backgroundColor: "var(--accent)", scale: 1.15,
            duration: 0.25, ease: "power2.out" }, t)
      .to(row.querySelector(".check path"),
          { strokeDashoffset: 0, duration: 0.3,
            ease: "power2.inOut" }, t + 0.2)
      .to(row.querySelector(".dot"),
          { backgroundColor: "var(--success)", scale: 1,
            duration: 0.3, ease: "back.out(1.6)" }, t + 0.45)
      .to(".thread-fill", { scaleY: (i + 1) / rows.length,
            duration: 0.4, ease: "power2.inOut" }, t + 0.45);
  });
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Approval thread | Avatars + names + timestamps; each approval is a person, not a step. Trust story. | See scenario library (Appendix B) for category fits |
| Sync thread | Sources tick as they connect; counts append per row ('1,240 records'). | See scenario library (Appendix B) for category fits |
| Checklist dopamine | User tasks tick rapidly (300–500 ms/step) after product action: effortless completion. | See scenario library (Appendix B) for category fits |
| Fail → retry → succeed | One row fails red, retries, succeeds third time. Honesty + resilience story; use once. | See scenario library (Appendix B) for category fits |
| Thread collapse | Completed thread folds into summary pill that morphs to logo/protagonist. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| All ticks at once | No sequence, no process proof, no dopamine rhythm. | One active row; 150–300 ms breath between ticks. |
| Green before done | Semantic colour lying; trust leak. | Accent while working, success only on completion. |
| Invented steps | Process the product does not have. | Steps from real workflow; label illustrative timing. |
| Spinner instead of stages | Unknown wait feels longer and proves nothing. | Named stages with active state; honest indeterminate pulse. |
| Thread never completes | Film ends mid-process; payoff missing. | Complete the thread or collapse to summary before lockup. |

## Fictional worked examples

- **Fernway (fictional):** Invite sent → Docs signed → Accounts created → First task done. Each tick 900 ms apart; thread collapses to 'Onboarded in a day' pill.
- **Ledgerly (fictional):** Received → Scanned → Matched → Approved → Paid, amounts appending per row; final Paid pill morphs to check.
- **Nimbus (fictional):** Five tasks tick at 400 ms after one cursor click: 'sorted' scramble-word lands as last tick fires.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 900 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Status thread / checklist as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.90 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 1.11 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 1.28 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 1.40 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1.49 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 1.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 1.50 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 1.71 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 1.88 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 2.00 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 2.09 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 2.70 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 2.91 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.08 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 3.20 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 3.29 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 3.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.32 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.53 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.70 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.82 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.91 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.80 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 5.01 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 5.18 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 5.30 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 5.39 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 5.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.30 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.51 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.68 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 3.80 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 3.89 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 3.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 5.52 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 5.73 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 5.90 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 6.02 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 6.11 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 6.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power3.out` t→90% | `back.out(1.6)` t→90% | `power2.inOut` t→90% | `expo.out` t→90% | `sine.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 250 ms | 110 ms | 76 ms | 177 ms | 83 ms | 199 ms |
| 500 ms | 219 ms | 152 ms | 354 ms | 166 ms | 398 ms |
| 900 ms | 394 ms | 274 ms | 637 ms | 299 ms | 716 ms |
| 1400 ms | 613 ms | 427 ms | 991 ms | 466 ms | 1114 ms |
| 2500 ms | 1095 ms | 762 ms | 1770 ms | 831 ms | 1989 ms |
| 5000 ms | 2190 ms | 1525 ms | 3540 ms | 1662 ms | 3978 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `back.out(1.6)` | 8.98% | none | 4.60× | 13% | 30% | small elements only |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power3.out` (peak-velocity factor 4.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 250 ms | 500 ms | 900 ms | 1400 ms | 2500 ms | 5000 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 24 px | 96 / 384 | 48 / 192 | 27 / 107 | 17 / 69 | 10 / 38 | 5 / 19 |
| 48 px | 192 / 767 | 96 / 384 | 53 / 213 | 34 / 137 | 19 / 77 | 10 / 38 |
| 96 px | 384 / 1,535 | 192 / 767 | 107 / 426 | 69 / 274 | 38 / 153 | 19 / 77 |
| 200 px | 800 / 3,198 | 400 / 1,599 | 222 / 888 | 143 / 571 | 80 / 320 | 40 / 160 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 120 ms stagger | 160 ms stagger | 200 ms stagger | 300 ms stagger |
| --- | --- | --- | --- | --- |
| 2 | 120 ms | 160 ms | 200 ms | 300 ms |
| 3 | 240 ms | 320 ms | 400 ms | 600 ms |
| 4 | 360 ms | 480 ms | 600 ms | 900 ms |
| 5 | 480 ms | 640 ms | 800 ms | 1200 ms |
| 6 | 600 ms | 800 ms | 1000 ms | 1500 ms |
| 7 | 720 ms | 960 ms | 1200 ms | 1800 ms |
| 8 | 840 ms | 1120 ms | 1400 ms | 2100 ms |
| 9 | 960 ms | 1280 ms | 1600 ms | 2400 ms |
| 10 | 1080 ms | 1440 ms | 1800 ms | 2700 ms |
| 11 | 1200 ms | 1600 ms | 2000 ms | 3000 ms |
| 12 | 1320 ms | 1760 ms | 2200 ms | 3300 ms |
| 13 | 1440 ms | 1920 ms | 2400 ms | 3600 ms |
| 14 | 1560 ms | 2080 ms | 2600 ms | 3900 ms |
| 15 | 1680 ms | 2240 ms | 2800 ms | 4200 ms |
| 16 | 1800 ms | 2400 ms | 3000 ms | 4500 ms |
| 17 | 1920 ms | 2560 ms | 3200 ms | 4800 ms |
| 18 | 2040 ms | 2720 ms | 3400 ms | 5100 ms |
| 19 | 2160 ms | 2880 ms | 3600 ms | 5400 ms |
| 20 | 2280 ms | 3040 ms | 3800 ms | 5700 ms |
| 21 | 2400 ms | 3200 ms | 4000 ms | 6000 ms |
| 22 | 2520 ms | 3360 ms | 4200 ms | 6300 ms |
| 23 | 2640 ms | 3520 ms | 4400 ms | 6600 ms |
| 24 | 2760 ms | 3680 ms | 4600 ms | 6900 ms |
| 25 | 2880 ms | 3840 ms | 4800 ms | 7200 ms |
| 26 | 3000 ms | 4000 ms | 5000 ms | 7500 ms |
| 27 | 3120 ms | 4160 ms | 5200 ms | 7800 ms |
| 28 | 3240 ms | 4320 ms | 5400 ms | 8100 ms |
| 29 | 3360 ms | 4480 ms | 5600 ms | 8400 ms |
| 30 | 3480 ms | 4640 ms | 5800 ms | 8700 ms |
| 31 | 3600 ms | 4800 ms | 6000 ms | 9000 ms |
| 32 | 3720 ms | 4960 ms | 6200 ms | 9300 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 350 ms | 8.4 (8) | 8.8 (9) | 10.5 (10) | 21.0 (21) |
| 500 ms | 12.0 (12) | 12.5 (12) | 15.0 (15) | 30.0 (30) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2500 ms | 60.0 (60) | 62.5 (62) | 75.0 (75) | 150.0 (150) |
| 5000 ms | 120.0 (120) | 125.0 (125) | 150.0 (150) | 300.0 (300) |

### C6. Format scaling

Reference Status thread / checklist: 900 ms / 48 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 900 ms | 48 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 650 ms | 57 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 760 ms | 52 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 720 ms | 54 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 1040 ms | 45 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 900 ms Status thread / checklist beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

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
| Thread establishes | 0 ms | none or room tone | — |
| Active state | 600 ms | none or room tone | — |
| Tick morph | 1100 ms | precise click / tick | −18 to −12 dBFS peak, short decay |
| Advance | 1450 ms | none or room tone | — |
| Completion | 1700 ms | none or room tone | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Thread feels slow | Uniform long steps, no variation | Vary step durations by weight; trivial steps 400 ms. |
| Ticks feel cheap | Scale pop too big / bounce | back.out(1.6) max, circle only, label still. |
| Rows unreadable | Too many/small | ≤7 rows, label ≥28 px at 1080p, window if longer. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `07-scramble-decode.md` · Next: `09-deck-fan.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
