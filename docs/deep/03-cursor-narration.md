# Deep dive — Cursor narration

*Also called: cursor as actor, pointer protagonist. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

The mouse cursor is cast as the film's protagonist: it enters with intent, travels on curved paths, hesitates, clicks, drags, and triggers every proof. The viewer follows a character performing the workflow, not a screen recording with a pointer wandering over it.

## Narrative job

Cursor narration proves 'a human does this easily'. It supplies causality (click → state change), directs attention (the eye follows the cursor involuntarily), and bridges scenes (cursor drags the headline, pulls the next panel in, clicks the word 'clicks').

## Use it when

- Workflow demos where the sequence of actions is the story.
- Selection-box / design-tool set design.
- Any beat needing a cause for a UI state change.
- Comedy/personality: hesitation, double-take, confident swoop.

## Avoid it when

- Mobile-first products where touch is truth — use a touch dot/ripple grammar instead, honestly.
- Ambient/brand beats with no action; a cursor idling centre-frame looks like a screen recording accident.
- Clicks on controls that do not exist in the real product (UI accuracy law).

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Never pop centre-frame. |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop. |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highlight during dwell. |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of dip bottom. |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms early. |
| **Total (typical)** |  | **1960 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Hop duration | 250–900 ms by distance | ~1.1 ms/px, clamp 300–800 | Distance-proportional: a 900 ms hop across 80 px looks drunk; 250 ms across 1400 px teleports. |
| Path curvature | 1.0–1.8 (MotionPath curviness) | 1.4 | Straight lines = robot. Excess curve = joyride. Arc should bow toward the direction of reading (down-right). |
| Dwell | 200–500 ms | 350 ms | Below 200 ms the click feels accidental; above 500 ms needs a reason (reading, choosing between options). |
| Click dip | 70–150 ms total, scale 0.82–0.9 | 110 ms, 0.85 | Dip + ripple + state change must be frame-synced; a late UI response reads as lag, i.e. slow product. |
| Cursor size | 28–44 px at 1080p | 36 px | Larger than OS cursor (legibility), smaller than a mascot. 3D/glossy cursor only if brand grammar supports it. |
| Park position | lower-third, off UI text | — | Between beats the cursor waits somewhere neutral; never covering the proof it just triggered. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

## GSAP implementation

```js
// Cursor beat: hop -> dwell -> click -> consequence.
// Requires MotionPathPlugin. Points are absolute stage coords.
function cursorBeat(tl, cursor, ripple, pts, at, hop = 0.7, dwell = 0.35) {
  tl.to(cursor, { motionPath: { path: pts, curviness: 1.4 },
                  duration: hop, ease: "power2.inOut" }, at)
    // dwell: target pre-highlights while cursor aims
    .to(".target", { boxShadow: "0 0 0 3px var(--accent-soft)",
                     duration: 0.2 }, at + hop)
    .to(cursor, { scale: 0.85, duration: 0.09, ease: "power2.in" },
        at + hop + dwell)
    .to(cursor, { scale: 1, duration: 0.12, ease: "power2.out" },
        at + hop + dwell + 0.09)
    .fromTo(ripple, { scale: 0, opacity: 0.7 },
      { scale: 2.4, opacity: 0, duration: 0.45, ease: "power2.out" },
      at + hop + dwell + 0.05);
  // UI consequence starts <=60ms after dip bottom (at+hop+dwell+0.09).
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Drag narration | Cursor grabs a card (card lifts, shadow grows, scale 1.03), drags on a path, drop zone glows, card shrinks into slot. Drag proves spatial workflows. | See scenario library (Appendix B) for category fits |
| Selection drag | Cursor drags a selection box; box lags cursor ~80 ms, guides follow box. Design-tool grammar. | See scenario library (Appendix B) for category fits |
| Cursor as transition origin | Click ignites a bloom/wipe from the click point; next scene grows from where the cursor acted. | See scenario library (Appendix B) for category fits |
| Hesitation comedy | Cursor approaches wrong option, pauses 600 ms, retreats to right one. Humanises; use once. | See scenario library (Appendix B) for category fits |
| Multi-cursor collaboration | Two/three coloured cursors with name flags converge on one document. Proves multiplayer; stagger entrances 200–300 ms. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Straight-line hops | Ruler-straight constant-speed motion = screen recording. | Curved path, power2.inOut, distance-proportional duration. |
| Click without dwell | State changes before viewer registers target; causality lost. | 200–500 ms dwell + target pre-highlight. |
| UI responds late | Click, pause, then change = product feels laggy. | Consequence within 30–60 ms of dip bottom. |
| Cursor covers proof | Pointer parks on the number/check it triggered. | Park lower-third or retreat 120–200 px after click. |
| Cursor teleports between scenes | Continuity breaks; protagonist vanishes. | Cursor travels, morphs, or is carried by camera between beats. |
| Ripple on every click | Effect spam; clicks stop meaning anything. | Ripple on narrative clicks only; micro-clicks get dip alone. |

## Fictional worked examples

- **Nimbus (fictional):** Cursor drags 'Renew passport' card into Today column; card shrinks 0.35 into slot, streak pill checks. Drag is the proof.
- **Atelier (fictional design tool):** Cursor drags headline bars inside selection boxes, resizing type in 3D; set design and demo are one gesture.
- **Ledgerly (fictional):** Cursor hovers 'Approve' 450 ms (amount reads), clicks, pill morphs to Paid. Dwell sells care with money.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 700 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Cursor narration as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.90 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.99 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.19 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.31 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.35 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 1.50 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 1.59 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.79 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.91 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.95 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 2.70 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 2.79 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 2.99 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.11 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.15 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.32 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.41 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.61 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.73 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.77 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.80 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.89 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 5.09 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.21 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.25 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 5.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.30 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.39 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.59 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.71 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.75 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 5.52 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 5.61 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 5.81 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.93 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.97 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 5.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power2.inOut` t→90% | `power3.inOut` t→90% | `power2.out` t→90% | `power2.in` t→90% | `sine.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 110 ms | 78 ms | 73 ms | 59 ms | 106 ms | 88 ms |
| 250 ms | 177 ms | 166 ms | 134 ms | 241 ms | 199 ms |
| 350 ms | 248 ms | 233 ms | 188 ms | 338 ms | 278 ms |
| 550 ms | 389 ms | 366 ms | 295 ms | 531 ms | 438 ms |
| 700 ms | 496 ms | 466 ms | 375 ms | 676 ms | 557 ms |
| 900 ms | 637 ms | 599 ms | 482 ms | 869 ms | 716 ms |
| 1200 ms | 850 ms | 799 ms | 643 ms | 1159 ms | 955 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `power3.inOut` | none | none | 3.99× | 50% | 67% | general use |
| `power2.out` | none | none | 3.00× | 21% | 54% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power2.inOut` (peak-velocity factor 3.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 110 ms | 250 ms | 350 ms | 550 ms | 700 ms | 900 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 80 px | 727 / 2,180 | 320 / 959 | 229 / 685 | 145 / 436 | 114 / 343 | 89 / 266 |
| 200 px | 1,818 / 5,449 | 800 / 2,398 | 571 / 1,713 | 364 / 1,090 | 286 / 856 | 222 / 666 |
| 420 px | 3,818 / 11,443 | 1,680 / 5,035 | 1,200 / 3,596 | 764 / 2,289 | 600 / 1,798 | 467 / 1,399 |
| 760 px | 6,909 / 20,707 | 3,040 / 9,111 | 2,171 / 6,508 | 1,382 / 4,141 | 1,086 / 3,254 | 844 / 2,531 |
| 1200 px | 10,909 / 32,695 | 4,800 / 14,386 | 3,429 / 10,275 | 2,182 / 6,539 | 1,714 / 5,138 | 1,333 / 3,996 |
| 1500 px | 13,636 / 40,868 | 6,000 / 17,982 | 4,286 / 12,844 | 2,727 / 8,174 | 2,143 / 6,422 | 1,667 / 4,995 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 60 ms stagger | 120 ms stagger | 200 ms stagger |
| --- | --- | --- | --- |
| 2 | 60 ms | 120 ms | 200 ms |
| 3 | 120 ms | 240 ms | 400 ms |
| 4 | 180 ms | 360 ms | 600 ms |
| 5 | 240 ms | 480 ms | 800 ms |
| 6 | 300 ms | 600 ms | 1000 ms |
| 7 | 360 ms | 720 ms | 1200 ms |
| 8 | 420 ms | 840 ms | 1400 ms |
| 9 | 480 ms | 960 ms | 1600 ms |
| 10 | 540 ms | 1080 ms | 1800 ms |
| 11 | 600 ms | 1200 ms | 2000 ms |
| 12 | 660 ms | 1320 ms | 2200 ms |
| 13 | 720 ms | 1440 ms | 2400 ms |
| 14 | 780 ms | 1560 ms | 2600 ms |
| 15 | 840 ms | 1680 ms | 2800 ms |
| 16 | 900 ms | 1800 ms | 3000 ms |
| 17 | 960 ms | 1920 ms | 3200 ms |
| 18 | 1020 ms | 2040 ms | 3400 ms |
| 19 | 1080 ms | 2160 ms | 3600 ms |
| 20 | 1140 ms | 2280 ms | 3800 ms |
| 21 | 1200 ms | 2400 ms | 4000 ms |
| 22 | 1260 ms | 2520 ms | 4200 ms |
| 23 | 1320 ms | 2640 ms | 4400 ms |
| 24 | 1380 ms | 2760 ms | 4600 ms |
| 25 | 1440 ms | 2880 ms | 4800 ms |
| 26 | 1500 ms | 3000 ms | 5000 ms |
| 27 | 1560 ms | 3120 ms | 5200 ms |
| 28 | 1620 ms | 3240 ms | 5400 ms |
| 29 | 1680 ms | 3360 ms | 5600 ms |
| 30 | 1740 ms | 3480 ms | 5800 ms |
| 31 | 1800 ms | 3600 ms | 6000 ms |
| 32 | 1860 ms | 3720 ms | 6200 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 110 ms | 2.6 (3) | 2.8 (3) | 3.3 (3) | 6.6 (7) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 350 ms | 8.4 (8) | 8.8 (9) | 10.5 (10) | 21.0 (21) |
| 550 ms | 13.2 (13) | 13.8 (14) | 16.5 (16) | 33.0 (33) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 700 ms | 16.8 (17) | 17.5 (18) | 21.0 (21) | 42.0 (42) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1200 ms | 28.8 (29) | 30.0 (30) | 36.0 (36) | 72.0 (72) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |

### C6. Format scaling

Reference Cursor narration: 700 ms / 420 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 700 ms | 420 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 500 ms | 496 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 600 ms | 454 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 560 ms | 470 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 800 ms | 395 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 700 ms Cursor narration beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 700 ms | 11.7% of film | supporting beat | 9 such beats would fill the film |
| 10 s | 700 ms | 7.0% of film | supporting beat | 14 such beats would fill the film |
| 15 s | 700 ms | 4.7% of film | punctuation only | 21 such beats would fill the film |
| 24 s | 700 ms | 2.9% of film | punctuation only | 34 such beats would fill the film |
| 30 s | 700 ms | 2.3% of film | punctuation only | 43 such beats would fill the film |
| 45 s | 700 ms | 1.6% of film | punctuation only | 64 such beats would fill the film |
| 60 s | 700 ms | 1.2% of film | punctuation only | 86 such beats would fill the film |
| 90 s | 700 ms | 0.8% of film | punctuation only | 129 such beats would fill the film |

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
| Enter / wake | 0 ms | none or room tone | — |
| Hop (travel) | 250 ms | soft whoosh, peak-aligned | −18 to −12 dBFS peak, short decay |
| Dwell (aim) | 800 ms | none or room tone | — |
| Click dip | 1150 ms | precise click / tick | −18 to −12 dBFS peak, short decay |
| Consequence hold | 1260 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Cursor feels robotic | Linear path/easing | Curvature 1.4, power2.inOut, vary dwell. |
| Clicks feel fake | No dip/ripple/sync | Dip 110 ms + consequence ≤60 ms after bottom. |
| Viewer loses cursor | Too small / same colour as UI | 36 px, white with dark outline + soft shadow; accent trail only if brand allows. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `02-kinetic-type.md` · Next: `04-chaos-to-order.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
