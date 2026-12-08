# Deep dive — Tunnel / dolly-through

*Also called: phone tunnel, dolly zoom-through, depth dive. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

The camera travels forward through a sequence of planes — phone frames, cards, rings, UI panels — arranged along the z-axis, while a centre-locked element (headline, protagonist, progress) stays readable. Depth becomes a timeline: passing each plane is passing a step, a feature, a stage of the journey.

## Narrative job

Tunnel converts sequence into space. Onboarding steps, pipeline stages, 'from X to Y' journeys and model/feature depth all become a single forward motion the viewer rides. It is also the most cinematic transition in the grammar: dive into a screen, emerge in the next world.

## Use it when

- Multi-step journeys: onboarding, pipeline, approval chain, learning path.
- Diving into a device/screen to enter the product world.
- Depth claims: layers, models, integrations stacked behind one surface.

## Avoid it when

- Information that must be read on passing planes — tunnel planes are texture/landmarks, centre element carries meaning.
- Long tunnels without landmarks; featureless forward motion induces nausea and boredom in equal measure.
- Vertical formats with wide planes: recompose planes as stacked cards, not a wide corridor.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before moving. |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not constant. |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers at 0.85/1/1.15. |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| **Total (typical)** |  | **4200 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Plane pass interval | 400–700 ms | 550 ms | Faster = thrill, slower = tour. Match interval to landmark importance; final approach longest. |
| Scale range per plane | 0.35 → 1.6+ (exit past camera) | 0.4→1.8 | Exiting past camera (scale >1.4 + blur + fade at edges) sells depth; planes shrinking to centre is the reverse move (pull-back reveal). |
| Perspective | 900–1600 px | 1200 px | Lower = stronger distortion. Keep UI text planes ≥1000 px or glyphs bend noticeably at edges. |
| Centre-lock element | headline / protagonist / progress | progress + word | Something must stay still for the eye to rest on; pure tunnel with no anchor is a screensaver. |
| Blur on passing planes | 0→10 px as plane exits | 8 px | Blur sells speed and hides low-res edges. Centre element stays crisp always. |
| Total tunnel | 2–5 s | 3.2 s | Beyond 5 s needs a narrative turn mid-tunnel (colour world flips, protagonist transforms). |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |

## GSAP implementation

```js
// Tunnel: planes scale past camera; centre word stays locked.
// Planes pre-positioned centre, z-order far->near in DOM order.
function tunnel(tl, planes, words, at, pass = 0.55) {
  planes.forEach((plane, i) => {
    const t = at + i * pass;
    tl.fromTo(plane,
      { scale: 0.35, opacity: 0, filter: "blur(6px)",
        rotationY: -18, rotationX: 10 },
      { scale: 1, opacity: 1, filter: "blur(0px)",
        rotationY: 0, rotationX: 0,
        duration: pass * 1.6, ease: "power2.inOut" }, t)
      .to(plane, { scale: 1.9, opacity: 0, filter: "blur(10px)",
                   duration: pass * 0.9, ease: "power2.in" },
          t + pass * 1.6);
    if (words[i]) tl.fromTo(words[i], { opacity: 0, y: 24 },
      { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, t + 0.2);
  });
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Phone tunnel | Device frames as planes; centre progress % counts up; final phone docks as hero UI. | See scenario library (Appendix B) for category fits |
| Card corridor | Glass cards line the corridor walls (offset x, rotationY ±30°); camera travels between them. | See scenario library (Appendix B) for category fits |
| Ring tunnel | Concentric rings/portal frames; protagonist dot flies centre. Abstract, brand-led. | See scenario library (Appendix B) for category fits |
| Reverse tunnel (pull-back) | Camera retreats, planes assemble into a system diagram. Reveal, not journey. | See scenario library (Appendix B) for category fits |
| Scale-through single plane | One UI scales past camera into next scene — tunnel reduced to a transition. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Constant speed | Linear dolly = conveyor belt; no acceleration, no arrival. | Slow-fast-slow: ease in, cruise, decelerate to dock. |
| No centre anchor | Eye has nowhere to rest; motion sickness, no message. | Centre-locked word/progress/protagonist, always crisp. |
| Readable text on passing planes | Viewer tries to read, fails, feels stupid. | Planes carry icons/shapes/big words only; detail waits at dock. |
| Planes pop at exit | Plane vanishes at scale 1.2 mid-frame. | Exit past camera: scale ≥1.6, blur up, fade only at frame edges. |
| Tunnel to nowhere | Travel ends on same UI it started; motion without meaning. | Dock on new state/proof; arrival changes something. |

## Fictional worked examples

- **Fernway (fictional):** Five onboarding phone planes pass at 550 ms; centre word updates 'Invite → Checklist → Approve → Done'; final phone docks, cursor clicks Done.
- **Nimbus (fictional):** Camera dives through a giant checkbox ring into the task list; ring becomes the progress circle in UI corner.
- **Atelier (fictional):** Glass template cards corridor; camera slows at one card, it rotates to front and becomes the editor canvas.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 3200 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Tunnel / dolly-through as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.90 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 1.36 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 1.74 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.96 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 3.41 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 3.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 1.50 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 1.96 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 2.34 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 3.56 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 4.01 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 4.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 2.70 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.16 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 3.54 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 4.76 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.21 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.32 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.78 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 5.16 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 6.38 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.83 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 7.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.80 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 5.26 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 5.64 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 6.86 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 7.31 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 7.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.30 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.76 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.14 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.36 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.81 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈3.20 s (53.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 5.52 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 5.98 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 6.36 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 7.58 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 8.03 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 8.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power2.inOut` t→90% | `power3.inOut` t→90% | `sine.inOut` t→90% | `power2.in` t→90% | `expo.out` t→90% |
| --- | --- | --- | --- | --- | --- |
| 400 ms | 283 ms | 266 ms | 318 ms | 386 ms | 133 ms |
| 700 ms | 496 ms | 466 ms | 557 ms | 676 ms | 233 ms |
| 1200 ms | 850 ms | 799 ms | 955 ms | 1159 ms | 399 ms |
| 2000 ms | 1416 ms | 1332 ms | 1591 ms | 1931 ms | 665 ms |
| 3200 ms | 2266 ms | 2131 ms | 2546 ms | 3090 ms | 1064 ms |
| 5000 ms | 3540 ms | 3330 ms | 3978 ms | 4828 ms | 1662 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `power3.inOut` | none | none | 3.99× | 50% | 67% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power2.inOut` (peak-velocity factor 3.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 400 ms | 700 ms | 1200 ms | 2000 ms | 3200 ms | 5000 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 200 px | 500 / 1,499 | 286 / 856 | 167 / 500 | 100 / 300 | 62 / 187 | 40 / 120 |
| 500 px | 1,250 / 3,746 | 714 / 2,141 | 417 / 1,249 | 250 / 749 | 156 / 468 | 100 / 300 |
| 900 px | 2,250 / 6,743 | 1,286 / 3,853 | 750 / 2,248 | 450 / 1,349 | 281 / 843 | 180 / 539 |
| 1400 px | 3,500 / 10,490 | 2,000 / 5,994 | 1,167 / 3,497 | 700 / 2,098 | 438 / 1,311 | 280 / 839 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 200 ms stagger | 400 ms stagger | 550 ms stagger | 700 ms stagger |
| --- | --- | --- | --- | --- |
| 2 | 200 ms | 400 ms | 550 ms | 700 ms |
| 3 | 400 ms | 800 ms | 1100 ms | 1400 ms |
| 4 | 600 ms | 1200 ms | 1650 ms | 2100 ms |
| 5 | 800 ms | 1600 ms | 2200 ms | 2800 ms |
| 6 | 1000 ms | 2000 ms | 2750 ms | 3500 ms |
| 7 | 1200 ms | 2400 ms | 3300 ms | 4200 ms |
| 8 | 1400 ms | 2800 ms | 3850 ms | 4900 ms |
| 9 | 1600 ms | 3200 ms | 4400 ms | 5600 ms |
| 10 | 1800 ms | 3600 ms | 4950 ms | 6300 ms |
| 11 | 2000 ms | 4000 ms | 5500 ms | 7000 ms |
| 12 | 2200 ms | 4400 ms | 6050 ms | 7700 ms |
| 13 | 2400 ms | 4800 ms | 6600 ms | 8400 ms |
| 14 | 2600 ms | 5200 ms | 7150 ms | 9100 ms |
| 15 | 2800 ms | 5600 ms | 7700 ms | 9800 ms |
| 16 | 3000 ms | 6000 ms | 8250 ms | 10500 ms |
| 17 | 3200 ms | 6400 ms | 8800 ms | 11200 ms |
| 18 | 3400 ms | 6800 ms | 9350 ms | 11900 ms |
| 19 | 3600 ms | 7200 ms | 9900 ms | 12600 ms |
| 20 | 3800 ms | 7600 ms | 10450 ms | 13300 ms |
| 21 | 4000 ms | 8000 ms | 11000 ms | 14000 ms |
| 22 | 4200 ms | 8400 ms | 11550 ms | 14700 ms |
| 23 | 4400 ms | 8800 ms | 12100 ms | 15400 ms |
| 24 | 4600 ms | 9200 ms | 12650 ms | 16100 ms |
| 25 | 4800 ms | 9600 ms | 13200 ms | 16800 ms |
| 26 | 5000 ms | 10000 ms | 13750 ms | 17500 ms |
| 27 | 5200 ms | 10400 ms | 14300 ms | 18200 ms |
| 28 | 5400 ms | 10800 ms | 14850 ms | 18900 ms |
| 29 | 5600 ms | 11200 ms | 15400 ms | 19600 ms |
| 30 | 5800 ms | 11600 ms | 15950 ms | 20300 ms |
| 31 | 6000 ms | 12000 ms | 16500 ms | 21000 ms |
| 32 | 6200 ms | 12400 ms | 17050 ms | 21700 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 400 ms | 9.6 (10) | 10.0 (10) | 12.0 (12) | 24.0 (24) |
| 500 ms | 12.0 (12) | 12.5 (12) | 15.0 (15) | 30.0 (30) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 700 ms | 16.8 (17) | 17.5 (18) | 21.0 (21) | 42.0 (42) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1200 ms | 28.8 (29) | 30.0 (30) | 36.0 (36) | 72.0 (72) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 1600 ms | 38.4 (38) | 40.0 (40) | 48.0 (48) | 96.0 (96) |
| 2000 ms | 48.0 (48) | 50.0 (50) | 60.0 (60) | 120.0 (120) |
| 3200 ms | 76.8 (77) | 80.0 (80) | 96.0 (96) | 192.0 (192) |
| 5000 ms | 120.0 (120) | 125.0 (125) | 150.0 (150) | 300.0 (300) |

### C6. Format scaling

Reference Tunnel / dolly-through: 3200 ms / 900 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 3200 ms | 900 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 2300 ms | 1062 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 2720 ms | 972 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 2560 ms | 1008 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 3680 ms | 846 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 3200 ms Tunnel / dolly-through beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 3200 ms | 53.3% of film | dominant beat — justify it | 2 such beats would fill the film |
| 10 s | 3200 ms | 32.0% of film | dominant beat — justify it | 3 such beats would fill the film |
| 15 s | 3200 ms | 21.3% of film | major beat | 5 such beats would fill the film |
| 24 s | 3200 ms | 13.3% of film | major beat | 8 such beats would fill the film |
| 30 s | 3200 ms | 10.7% of film | supporting beat | 9 such beats would fill the film |
| 45 s | 3200 ms | 7.1% of film | supporting beat | 14 such beats would fill the film |
| 60 s | 3200 ms | 5.3% of film | supporting beat | 19 such beats would fill the film |
| 90 s | 3200 ms | 3.6% of film | punctuation only | 28 such beats would fill the film |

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
| Establish depth | 0 ms | none or room tone | — |
| Accelerate | 600 ms | none or room tone | — |
| Cruise + landmarks | 1100 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Decelerate to target | 2700 ms | none or room tone | — |
| Dock hold | 3300 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Tunnel feels flat | Planes same size/blur, no parallax | Scale range 0.35→1.9, blur gradient, bg layer 0.85×. |
| Arrival feels like crash | Deceleration too short | Final plane approach ≥800 ms, rotation corrects early. |
| Viewer dizzy | Speed + rotation combined | Remove roll; keep horizon level; shorten cruise. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `04-chaos-to-order.md` · Next: `06-orbit-ring.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
