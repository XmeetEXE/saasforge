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

### Tunnel / dolly-through as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 1.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 1.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 1.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 1.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 1.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 0.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 0.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 1.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Tunnel / dolly-through as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.90 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 1.14 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 1.33 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 1.97 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.20 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 0.90 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 1.23 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 1.51 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.39 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.72 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.96 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 2.25 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 2.71 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 3.09 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 4.31 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 4.76 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 2.25 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 2.49 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 2.68 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 3.32 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 3.55 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 3.66 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 2.25 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 2.58 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 2.86 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 3.74 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 4.07 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 4.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.60 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.06 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.44 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.66 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.11 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.60 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.84 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.03 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 4.67 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 4.90 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.60 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.93 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.21 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.09 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.42 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.66 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.50 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.96 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 5.34 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 6.56 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 7.01 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 7.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.50 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.74 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.93 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.57 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.80 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.50 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.83 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 5.11 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.99 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.32 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 9.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 9.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 9.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 11.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 11.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 11.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 9.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 9.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 9.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 10.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 10.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 10.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 9.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 9.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 9.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 10.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 10.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 11.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Tunnel / dolly-through as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 1.50 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 1.74 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 1.93 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.57 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 2.80 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 2.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 1.50 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 1.83 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 2.11 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 2.99 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 3.32 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 3.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.75 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.21 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.59 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.81 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.26 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.75 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.99 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.18 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 4.82 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.05 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.16 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.75 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.08 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.36 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.24 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.57 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 6.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 6.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 6.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 8.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 8.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 8.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 6.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 6.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 6.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 7.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 7.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 7.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 6.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 6.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 6.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 7.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 7.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 8.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 7.50 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 7.96 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 8.34 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 9.56 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 10.01 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 10.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 7.50 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 7.74 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 7.93 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 8.57 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 8.80 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 8.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 7.50 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 7.83 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 8.11 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 8.99 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 9.32 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 9.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 15.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 15.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 15.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 17.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 17.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 17.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 15.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 15.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 15.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 16.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 16.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 16.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 15.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 15.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 15.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 16.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 16.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 17.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Tunnel / dolly-through as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 2.70 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 2.94 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 3.13 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 3.77 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 4.00 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 4.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 2.70 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.03 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 3.31 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 4.19 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 4.52 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 4.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 6.75 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 7.21 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 7.59 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 8.81 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 9.26 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 9.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 6.75 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 6.99 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 7.18 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 7.82 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 8.05 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 8.16 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 6.75 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 7.08 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 7.36 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 8.24 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 8.57 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 8.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 10.80 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 11.26 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 11.64 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 12.86 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 13.31 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 13.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 10.80 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 11.04 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 11.23 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 11.87 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 12.10 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 12.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 10.80 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 11.13 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 11.41 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 12.29 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 12.62 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 12.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.50 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 13.96 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 14.34 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 15.56 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 16.01 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 16.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.50 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 13.74 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 13.93 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 14.57 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 14.80 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 14.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.50 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 13.83 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 14.11 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 14.99 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 15.32 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 15.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 27.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 27.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 27.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 29.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 29.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 29.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 27.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 27.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 27.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 28.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 28.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 28.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 27.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 27.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 27.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 28.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 28.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 29.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Tunnel / dolly-through as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.32 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.56 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.75 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.39 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.62 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.32 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 4.65 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 4.93 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.81 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.14 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.38 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 10.80 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 11.26 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 11.64 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 12.86 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 13.31 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 13.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 10.80 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 11.04 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 11.23 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 11.87 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 12.10 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 12.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 10.80 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 11.13 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 11.41 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 12.29 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 12.62 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 12.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 17.28 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 17.74 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 18.12 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 19.34 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 19.79 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 20.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 17.28 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 17.52 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 17.71 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 18.35 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 18.58 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 18.69 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 17.28 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 17.61 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 17.89 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 18.77 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 19.10 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 19.34 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 21.60 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 22.06 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 22.44 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 23.66 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 24.11 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 24.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 21.60 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 21.84 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 22.03 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 22.67 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 22.90 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 23.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 21.60 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 21.93 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 22.21 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 23.09 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 23.42 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 23.66 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 43.20 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 43.66 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 44.04 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 45.26 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 45.71 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 46.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 43.20 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 43.44 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 43.63 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 44.27 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 44.50 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 44.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 43.20 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 43.53 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 43.81 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 44.69 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 45.02 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 45.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Tunnel / dolly-through as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.80 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 5.04 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 5.23 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 5.87 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.10 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 4.80 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 5.13 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 5.41 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 6.29 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.62 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 12.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 12.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 12.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 14.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 14.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 14.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 12.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 12.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 12.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 13.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 13.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 13.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 12.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 12.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 12.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 13.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 13.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 14.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 19.20 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 19.66 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 20.04 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 21.26 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 21.71 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 22.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 19.20 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 19.44 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 19.63 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 20.27 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 20.50 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 20.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 19.20 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 19.53 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 19.81 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 20.69 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 21.02 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 21.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 24.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 24.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 24.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 26.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 26.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 26.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 24.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 24.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 24.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 25.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 25.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 25.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 24.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 24.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 24.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 25.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 25.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 26.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 48.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 48.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 48.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 50.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 50.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 50.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 48.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 48.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 48.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 49.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 49.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 49.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 48.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 48.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 48.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 49.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 49.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 50.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Tunnel / dolly-through as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.30 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.54 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 3.73 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 4.37 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 4.60 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 4.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 3.30 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 3.63 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 3.91 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 4.79 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 5.12 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 5.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 8.25 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 8.71 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 9.09 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 10.31 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 10.76 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 11.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 8.25 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 8.49 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 8.68 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 9.32 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 9.55 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 9.66 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 8.25 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 8.58 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 8.86 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 9.74 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 10.07 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 10.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.20 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 13.66 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 14.04 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 15.26 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 15.71 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 16.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.20 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 13.44 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 13.63 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 14.27 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 14.50 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 14.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.20 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 13.53 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 13.81 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 14.69 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 15.02 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 15.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 16.50 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 16.96 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 17.34 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 18.56 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 19.01 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 19.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 16.50 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 16.74 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 16.93 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 17.57 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 17.80 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 17.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 16.50 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 16.83 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 17.11 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 17.99 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 18.32 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 18.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 33.00 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 33.46 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 33.84 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 35.06 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 35.51 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 35.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 33.00 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 33.24 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 33.43 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 34.07 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 34.30 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 34.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 33.00 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 33.33 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 33.61 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 34.49 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 34.82 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 35.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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

### Tunnel / dolly-through as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈2.30 s (38.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 5.52 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 5.76 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 5.95 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 6.59 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 6.82 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 6.93 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈2.72 s (45.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 5.52 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 5.85 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 6.13 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 7.01 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 7.34 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 7.58 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈3.20 s (21.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.80 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 14.26 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 14.64 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 15.86 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 16.31 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 16.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈2.30 s (15.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.80 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 14.04 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 14.23 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 14.87 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 15.10 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 15.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈2.72 s (18.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 13.80 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 14.13 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 14.41 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 15.29 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 15.62 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 15.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈3.20 s (13.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 22.08 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 22.54 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 22.92 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 24.14 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 24.59 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 25.03 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈2.30 s (9.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 22.08 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 22.32 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 22.51 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 23.15 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 23.38 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 23.49 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈2.72 s (11.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 22.08 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 22.41 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 22.69 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 23.57 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 23.90 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 24.14 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈3.20 s (10.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 27.60 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 28.06 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 28.44 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 29.66 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 30.11 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 30.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈2.30 s (7.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 27.60 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 27.84 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 28.03 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 28.67 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 28.90 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 29.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈2.72 s (9.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 27.60 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 27.93 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 28.21 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 29.09 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 29.42 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 29.66 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈3.20 s (5.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 55.20 s | 457 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 55.66 s | 381 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 56.04 s | 1219 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 57.26 s | 457 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 57.71 s | 686 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 58.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈2.30 s (3.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 55.20 s | 237 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 55.44 s | 197 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 55.63 s | 632 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 56.27 s | 237 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 56.50 s | 355 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 56.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Tunnel / dolly-through as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈2.72 s (4.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Establish depth | 55.20 s | 330 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corridor before |
| Accelerate | 55.53 s | 275 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt, not consta |
| Cruise + landmarks | 55.81 s | 881 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parallax layers  |
| Decelerate to target | 56.69 s | 330 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not crashing. |
| Dock hold | 57.02 s | 495 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Next beat overlap | 57.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Tunnel / dolly-through

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Tunnel / dolly-through

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Tunnel / dolly-through

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Tunnel / dolly-through

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Tunnel / dolly-through

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Tunnel / dolly-through

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Tunnel / dolly-through

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Tunnel / dolly-through

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Tunnel / dolly-through

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Tunnel / dolly-through

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Tunnel / dolly-through

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Tunnel / dolly-through

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Tunnel / dolly-through

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Tunnel / dolly-through

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Tunnel / dolly-through

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Tunnel / dolly-through

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Tunnel / dolly-through

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Tunnel / dolly-through

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Tunnel / dolly-through

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Tunnel / dolly-through

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Tunnel / dolly-through

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Tunnel / dolly-through

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Tunnel / dolly-through

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Tunnel / dolly-through

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Tunnel / dolly-through

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Tunnel / dolly-through

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Tunnel / dolly-through

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Tunnel / dolly-through

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Tunnel / dolly-through

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Tunnel / dolly-through

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Tunnel / dolly-through

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Tunnel / dolly-through

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Tunnel / dolly-through

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Tunnel / dolly-through

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Tunnel / dolly-through

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Tunnel / dolly-through

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Tunnel / dolly-through

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Tunnel / dolly-through

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Tunnel / dolly-through

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Tunnel / dolly-through

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Tunnel / dolly-through

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Tunnel / dolly-through

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Tunnel / dolly-through

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Tunnel / dolly-through

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Tunnel / dolly-through

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Tunnel / dolly-through

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Tunnel / dolly-through

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Tunnel / dolly-through

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Tunnel / dolly-through

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Tunnel / dolly-through

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Tunnel / dolly-through

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Tunnel / dolly-through

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Tunnel / dolly-through

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Tunnel / dolly-through

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Tunnel / dolly-through

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Tunnel / dolly-through

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Tunnel / dolly-through

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Tunnel / dolly-through

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Tunnel / dolly-through

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Tunnel / dolly-through

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Tunnel / dolly-through

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Tunnel / dolly-through

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Establish depth | 0 ms | 600 ms | First plane readable, further planes visible smaller/blurred behind it. Viewer understands the corri |
| Accelerate | 600 ms | 500 ms | Camera eases in (power2.in segment): planes scale up and exit past camera with blur. Speed is felt,  |
| Cruise + landmarks | 1100 ms | 1600 ms | Planes pass at 400–700 ms intervals; centre-locked type/protagonist updates at each landmark. Parall |
| Decelerate to target | 2700 ms | 600 ms | Final plane approaches, rotation corrects to front, blur clears. Arrival must feel like docking, not |
| Dock hold | 3300 ms | 900 ms | Arrived UI readable, cursor/protagonist acts. The stillness after travel is the payoff. |
| Hold / read | 4200 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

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

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |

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
