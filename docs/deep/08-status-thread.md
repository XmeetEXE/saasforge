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

### Status thread / checklist as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 0.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 0.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 0.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 0.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Status thread / checklist as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.90 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 1.01 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 1.10 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 1.16 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1.21 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 1.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 0.90 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 1.05 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 1.18 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 1.26 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1.33 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 1.30 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 2.25 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 2.46 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 2.63 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 2.75 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 2.84 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 2.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 2.25 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 2.36 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 2.45 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 2.51 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 2.56 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 2.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 2.25 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 2.40 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 2.53 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 2.61 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 2.68 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 2.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.60 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.81 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.98 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.10 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.19 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.60 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.71 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.80 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 3.86 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 3.91 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 3.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.60 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.75 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.88 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 3.96 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.03 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.50 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.71 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.88 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 5.00 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 5.09 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 5.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.50 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.61 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.70 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.76 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.81 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.50 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.65 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.78 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.86 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.93 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 9.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 9.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 9.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 9.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 9.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 9.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 9.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 9.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 9.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 9.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 9.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 9.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 9.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 9.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 9.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 9.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 9.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 9.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Status thread / checklist as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 1.50 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 1.61 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 1.70 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 1.76 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1.81 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 1.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 1.50 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 1.65 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 1.78 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 1.86 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1.93 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 1.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.75 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.96 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.13 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.25 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.34 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.75 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.86 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.95 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.01 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.06 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 3.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.75 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.90 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.03 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.11 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.18 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 6.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 6.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 6.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 6.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 6.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 6.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 6.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 6.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 6.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 6.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 6.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 6.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 6.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 6.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 6.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 6.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 6.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 6.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 7.50 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 7.71 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 7.88 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 8.00 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 8.09 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 8.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 7.50 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 7.61 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 7.70 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 7.76 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 7.81 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 7.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 7.50 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 7.65 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 7.78 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 7.86 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 7.93 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 7.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 15.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 15.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 15.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 15.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 15.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 15.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 15.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 15.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 15.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 15.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 15.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 15.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 15.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 15.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 15.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 15.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 15.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 15.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Status thread / checklist as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 2.70 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 2.81 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 2.90 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 2.96 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 3.01 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 2.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 2.70 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 2.85 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 2.98 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 3.06 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 3.13 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 3.10 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 6.75 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 6.96 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 7.13 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 7.25 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 7.34 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 7.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 6.75 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 6.86 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 6.95 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 7.01 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 7.06 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 6.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 6.75 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 6.90 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 7.03 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 7.11 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 7.18 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 7.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 10.80 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 11.01 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 11.18 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 11.30 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 11.39 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 11.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 10.80 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 10.91 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 11.00 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 11.06 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 11.11 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 11.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 10.80 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 10.95 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 11.08 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 11.16 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 11.23 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 11.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.50 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.71 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 13.88 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 14.00 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 14.09 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 14.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.50 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.61 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 13.70 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 13.76 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 13.81 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 13.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.50 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.65 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 13.78 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 13.86 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 13.93 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 13.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 27.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 27.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 27.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 27.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 27.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 27.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 27.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 27.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 27.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 27.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 27.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 27.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 27.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 27.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 27.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 27.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 27.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 27.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Status thread / checklist as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.32 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.43 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.52 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.58 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.63 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.54 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.32 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.47 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 4.60 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 4.68 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 4.75 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 4.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 10.80 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 11.01 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 11.18 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 11.30 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 11.39 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 11.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 10.80 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 10.91 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 11.00 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 11.06 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 11.11 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 11.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 10.80 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 10.95 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 11.08 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 11.16 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 11.23 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 11.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 17.28 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 17.49 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 17.66 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 17.78 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 17.87 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 17.93 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 17.28 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 17.39 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 17.48 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 17.54 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 17.59 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 17.50 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 17.28 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 17.43 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 17.56 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 17.64 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 17.71 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 17.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 21.60 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 21.81 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 21.98 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 22.10 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 22.19 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 22.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 21.60 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 21.71 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 21.80 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 21.86 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 21.91 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 21.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 21.60 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 21.75 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 21.88 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 21.96 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 22.03 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 22.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 43.20 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 43.41 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 43.58 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 43.70 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 43.79 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 43.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 43.20 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 43.31 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 43.40 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 43.46 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 43.51 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 43.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 43.20 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 43.35 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 43.48 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 43.56 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 43.63 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 43.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Status thread / checklist as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.80 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.91 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 5.00 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 5.06 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 5.11 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 5.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 4.80 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 4.95 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 5.08 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 5.16 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 5.23 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 5.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 12.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 12.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 12.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 12.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 12.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 12.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 12.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 12.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 12.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 12.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 12.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 12.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 12.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 12.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 12.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 12.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 12.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 12.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 19.20 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 19.41 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 19.58 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 19.70 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 19.79 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 19.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 19.20 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 19.31 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 19.40 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 19.46 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 19.51 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 19.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 19.20 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 19.35 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 19.48 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 19.56 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 19.63 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 19.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 24.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 24.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 24.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 24.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 24.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 24.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 24.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 24.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 24.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 24.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 24.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 24.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 24.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 24.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 24.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 24.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 24.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 24.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 48.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 48.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 48.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 48.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 48.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 48.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 48.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 48.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 48.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 48.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 48.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 48.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 48.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 48.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 48.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 48.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 48.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 48.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Status thread / checklist as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.30 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.41 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.50 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 3.56 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 3.61 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 3.52 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 3.30 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 3.45 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 3.58 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 3.66 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 3.73 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 3.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 8.25 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 8.46 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 8.63 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 8.75 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 8.84 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 8.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 8.25 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 8.36 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 8.45 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 8.51 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 8.56 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 8.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 8.25 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 8.40 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 8.53 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 8.61 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 8.68 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 8.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.20 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.41 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 13.58 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 13.70 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 13.79 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 13.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.20 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.31 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 13.40 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 13.46 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 13.51 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 13.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.20 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.35 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 13.48 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 13.56 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 13.63 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 13.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 16.50 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 16.71 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 16.88 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 17.00 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 17.09 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 17.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 16.50 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 16.61 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 16.70 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 16.76 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 16.81 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 16.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 16.50 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 16.65 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 16.78 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 16.86 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 16.93 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 16.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 33.00 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 33.21 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 33.38 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 33.50 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 33.59 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 33.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 33.00 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 33.11 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 33.20 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 33.26 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 33.31 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 33.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 33.00 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 33.15 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 33.28 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 33.36 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 33.43 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 33.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Status thread / checklist as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 5.52 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 5.63 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 5.72 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 5.78 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 5.83 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 5.74 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 5.52 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 5.67 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 5.80 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 5.88 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 5.95 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 5.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.80 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 14.01 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 14.18 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 14.30 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 14.39 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 14.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.80 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.91 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 14.00 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 14.06 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 14.11 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 14.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 13.80 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 13.95 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 14.08 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 14.16 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 14.23 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 14.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 22.08 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 22.29 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 22.46 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 22.58 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 22.67 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 22.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 22.08 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 22.19 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 22.28 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 22.34 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 22.39 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 22.30 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 22.08 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 22.23 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 22.36 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 22.44 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 22.51 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 22.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 27.60 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 27.81 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 27.98 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 28.10 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 28.19 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 28.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 27.60 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 27.71 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 27.80 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 27.86 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 27.91 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 27.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 27.60 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 27.75 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 27.88 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 27.96 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 28.03 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 28.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 55.20 s | 208 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 55.41 s | 173 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 55.58 s | 121 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 55.70 s | 87 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 55.79 s | 312 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 55.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 55.20 s | 108 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 55.31 s | 90 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 55.40 s | 63 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 55.46 s | 45 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 55.51 s | 162 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 55.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Status thread / checklist as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Thread establishes | 55.20 s | 150 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before it starts:  |
| Active state | 55.35 s | 125 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (unless trul |
| Tick morph | 55.48 s | 88 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestamp/result m |
| Advance | 55.56 s | 63 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 55.63 s | 225 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. Hold the co |
| Next beat overlap | 55.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Status thread / checklist

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Status thread / checklist

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Status thread / checklist

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Status thread / checklist

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Status thread / checklist

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Status thread / checklist

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Status thread / checklist

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Status thread / checklist

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Status thread / checklist

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Status thread / checklist

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Status thread / checklist

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Status thread / checklist

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Status thread / checklist

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Status thread / checklist

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Status thread / checklist

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Status thread / checklist

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Status thread / checklist

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Status thread / checklist

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Status thread / checklist

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Status thread / checklist

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Status thread / checklist

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Status thread / checklist

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Status thread / checklist

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Status thread / checklist

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Status thread / checklist

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Status thread / checklist

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Status thread / checklist

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Status thread / checklist

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Status thread / checklist

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Status thread / checklist

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Status thread / checklist

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Status thread / checklist

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Status thread / checklist

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Status thread / checklist

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Status thread / checklist

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Status thread / checklist

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Status thread / checklist

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Status thread / checklist

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Status thread / checklist

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Status thread / checklist

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Status thread / checklist

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Status thread / checklist

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Status thread / checklist

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Status thread / checklist

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Status thread / checklist

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Status thread / checklist

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Status thread / checklist

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Status thread / checklist

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Status thread / checklist

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Status thread / checklist

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Status thread / checklist

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Status thread / checklist

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Status thread / checklist

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Status thread / checklist

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Status thread / checklist

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Status thread / checklist

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Status thread / checklist

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Status thread / checklist

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Status thread / checklist

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Status thread / checklist

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Status thread / checklist

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Status thread / checklist

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Thread establishes | 0 ms | 600 ms | Rows enter stagger 120–200 ms in pending state (grey, hollow circle). Whole journey visible before i |
| Active state | 600 ms | 500 ms | Current row highlights: spinner/pulse/progress fill, label darkens. Only one active row at a time (u |
| Tick morph | 1100 ms | 350 ms | Hollow circle → filled accent/success → check draws (stroke 250–350 ms). Row label settles; timestam |
| Advance | 1450 ms | 250 ms | Next row activates 150–300 ms after tick lands. Rhythm: work, tick, breathe, work, tick. |
| Completion | 1700 ms | 900 ms | Final row ticks; thread may collapse into a summary pill ('All done · 2m 14s') or protagonist dot. H |
| Hold / read | 2600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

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

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `back.out(1.6)` | 0% | 40% | 69% | 89% | 101% | 108% | 109% | 107% | 104% | 101% | 100% | 9.0% | 13% | 30% | 4.60× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

### C9. Element count, blur and frame-cost budget

Filter blur and large-area compositing dominate frame cost in browser-based renders (HyperFrames/GSAP). Cost index is a relative planning heuristic (elements × blur radius × area factor), not a benchmark: keep simultaneous blurred area low, prefer transform/opacity, and pre-render static glow. At 60 fps the frame budget is 16.7 ms; at 24 fps 41.7 ms — the same scene can be safe at 24 and drop frames at 60.

| Simultaneous elements | Blur radius | Relative cost index | Budget | Guidance |
| --- | --- | --- | --- | --- |
| 1 | 0 px | 1 | safe | transform+opacity only |
| 1 | 4 px | 3 | safe | limit blurred area; will-change sparingly |
| 1 | 8 px | 5 | safe | limit blurred area; will-change sparingly |
| 1 | 12 px | 8 | safe | limit blurred area; will-change sparingly |
| 1 | 20 px | 12 | safe | limit blurred area; will-change sparingly |
| 3 | 0 px | 3 | safe | transform+opacity only |
| 3 | 4 px | 10 | safe | limit blurred area; will-change sparingly |
| 3 | 8 px | 16 | safe | limit blurred area; will-change sparingly |
| 3 | 12 px | 23 | safe | limit blurred area; will-change sparingly |
| 3 | 20 px | 36 | watch | limit blurred area; will-change sparingly |
| 5 | 0 px | 5 | safe | transform+opacity only |
| 5 | 4 px | 16 | safe | limit blurred area; will-change sparingly |
| 5 | 8 px | 27 | watch | limit blurred area; will-change sparingly |
| 5 | 12 px | 38 | watch | limit blurred area; will-change sparingly |
| 5 | 20 px | 60 | pre-render / reduce | limit blurred area; will-change sparingly |
| 9 | 0 px | 9 | safe | transform+opacity only |
| 9 | 4 px | 29 | watch | limit blurred area; will-change sparingly |
| 9 | 8 px | 49 | watch | limit blurred area; will-change sparingly |
| 9 | 12 px | 68 | pre-render / reduce | limit blurred area; will-change sparingly |
| 9 | 20 px | 108 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 0 px | 15 | safe | transform+opacity only |
| 15 | 4 px | 48 | watch | limit blurred area; will-change sparingly |
| 15 | 8 px | 81 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 12 px | 114 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 20 px | 180 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 0 px | 24 | safe | transform+opacity only |
| 24 | 4 px | 77 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 8 px | 130 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 12 px | 182 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 20 px | 288 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 0 px | 40 | watch | transform+opacity only |
| 40 | 4 px | 128 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 8 px | 216 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 12 px | 304 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 20 px | 480 | pre-render / reduce | limit blurred area; will-change sparingly |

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
