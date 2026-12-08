# Deep dive — Chip swarm collapse

*Also called: logo chips collapse, swarm to point, many-to-one. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

A swarm of small chips — platform logos, tool icons, tags, notifications — fills or orbits the frame, then every chip accelerates toward a single point and vanishes into it, birthing the protagonist dot, logo, or one unified pill. Fifteen things become one thing, physically.

## Narrative job

Chip collapse is the sharpest many→one argument in the grammar: fragmentation pain (too many tools/platforms) resolved into unity (one workspace). The collapse point is a birth moment — whatever emerges there inherits the energy of everything that fed it.

## Use it when

- 'Replace N tools with one' positioning.
- Fragmentation pain: platforms, tabs, logins, subscriptions.
- Protagonist/logo birth with maximum energy.

## Avoid it when

- Chips bearing real third-party logos without rights, or implying integrations/replacements that are not true.
- Collapse with nothing emerging — energy must go somewhere (dot, pill, logo, UI).
- Swarm phase so long it becomes the film; swarm is setup, collapse is the beat.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, varied sizes 56–96 px. |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — restlessness is the point. |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feels accidental. |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/streaks optional, subtle. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| **Total (typical)** |  | **4600 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Chip count | 9–20 | 15 | Enough to feel like fragmentation; each chip still recognisable as a category (generic glyphs if no logo rights). |
| Swarm motion | bob ±6 px, drift, slow orbit | sine, varied phase | Synchronised bob = chorus line. Random phase/amplitude per chip = swarm. |
| Collapse duration | 500–900 ms | 700 ms power2.in | Acceleration into the point is essential: ease-in, not out. Things fall into gravity. |
| Collapse stagger | 20–50 ms | 35 ms | Near-simultaneous with slight cascade; outer chips often first (implosion) or inner first (vacuum) — pick one physics. |
| Shrink + blur | scale →0, blur 0→6 px | both | Shrink alone looks like zoom-out; blur sells speed/dissolution. |
| Birth pop | scale 0→1.12→1, 450 ms | back.out(1.6) | Overshoot is earned here: energy of 15 chips into one dot. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `power3.in` | 0% | 0% | 0% | 1% | 3% | 6% | 13% | 24% | 41% | 66% | 100% | — | 84% | 97% | 4.00× |
| `back.out(1.6)` | 0% | 40% | 69% | 89% | 101% | 108% | 109% | 107% | 104% | 101% | 100% | 9.0% | 13% | 30% | 4.60× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

## GSAP implementation

```js
// Chip swarm collapse -> protagonist birth.
// Chips pre-positioned; collapse target is stage centre (0,0 offsets).
function chipCollapse(tl, chips, dot, ring, at) {
  // ambient swarm: unsynchronised bob
  chips.forEach((chip, i) => {
    tl.to(chip, { y: "+=" + gsap.utils.random(-8, 8),
                  duration: gsap.utils.random(1.1, 1.9),
                  ease: "sine.inOut", repeat: 1, yoyo: true }, at);
  });
  const gather = at + 1.4, collapse = gather + 0.3;
  tl.to(chips, { scale: 0.92, duration: 0.3, ease: "power2.out" }, gather)
    .to(chips, { x: 0, y: 0, scale: 0, opacity: 0,
                 filter: "blur(6px) saturate(0.3)",
                 duration: 0.7, ease: "power2.in",
                 stagger: 0.035 }, collapse)
    .fromTo(dot, { scale: 0 }, { scale: 1, duration: 0.5,
                 ease: "back.out(1.6)" }, collapse + 0.6)
    .fromTo(ring, { scale: 0.2, opacity: 0.8 },
      { scale: 3.2, opacity: 0, duration: 0.8, ease: "expo.out" },
      collapse + 0.6);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Orbit-then-collapse | Chips orbit centre (ecosystem) then collapse: breadth → unity in one gesture. | See scenario library (Appendix B) for category fits |
| Grid collapse | Chips in neat grid (app launcher) collapse row by row: order → unity. | See scenario library (Appendix B) for category fits |
| Reverse: one-to-many | Dot explodes into chips: 'one workspace, every tool inside'. Expansion story. | See scenario library (Appendix B) for category fits |
| Chip-to-pill | Chips collapse into a pill that stretches into search/input: unity becomes interface. | See scenario library (Appendix B) for category fits |
| Cost collapse | Price chips collapse into one lower price counter: savings arithmetic shown. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Ease-out collapse | Chips decelerate into centre like parking; no gravity, no energy. | power2/power3.in acceleration. |
| Nothing emerges | Collapse point empty; energy wasted, beat unresolved. | Dot/pill/logo birth with pop + ring. |
| Synchronised swarm | All chips bob together; chorus, not swarm. | Random phase, amplitude, duration per chip. |
| Logo rights / false replacement | Real marks implying claims you cannot make. | Generic category glyphs; truthful positioning only. |
| Collapse too slow | Chips drift home; viewer checks phone. | 500–900 ms with gather anticipation before. |

## Fictional worked examples

- **Nimbus (fictional):** Fifteen generic tool chips swarm; '15 tools. 15 logins.'; gather, collapse into blue dot; 'One list.' hold.
- **Ledgerly (fictional):** Subscription price chips collapse into one pill; counter settles at combined total (labelled illustrative).
- **Fernway (fictional):** Five onboarding-tool chips collapse into checklist pill that unfolds into status thread.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 700 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Chip swarm collapse as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 0.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 0.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 0.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 0.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.90 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 1.08 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 1.22 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 1.27 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 1.37 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 1.45 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 1.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.90 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 0.99 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 1.07 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 1.09 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 1.14 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 1.18 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 1.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 0.90 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 1.03 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 1.13 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 1.16 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 1.24 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 1.30 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 1.16 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 2.25 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 2.43 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 2.57 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 2.62 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 2.72 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 2.80 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 2.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 2.25 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 2.34 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 2.42 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 2.44 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 2.49 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 2.53 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 2.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 2.25 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 2.38 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 2.48 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 2.51 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 2.59 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 2.65 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 2.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.60 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.78 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.92 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.97 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.07 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.15 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.60 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.69 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.77 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.79 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.84 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 3.88 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 3.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.60 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.73 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.83 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.86 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.94 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.00 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 3.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.50 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.68 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.82 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.87 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.97 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 5.05 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.50 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.59 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.67 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.69 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.74 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.78 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.50 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.63 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.73 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.76 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.84 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.90 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 9.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 9.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 9.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 9.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 9.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 9.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 9.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 9.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 9.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 9.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 9.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 9.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 9.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 9.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 9.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 9.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 9.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 9.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 9.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 9.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 9.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 1.50 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 1.68 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 1.82 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 1.87 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 1.97 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 2.05 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 1.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 1.50 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 1.59 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 1.67 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 1.69 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 1.74 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 1.78 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 1.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 1.50 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 1.63 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 1.73 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 1.76 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 1.84 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 1.90 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 1.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.75 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.93 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.07 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.12 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.22 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.30 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.75 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.84 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.92 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.94 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.99 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.03 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 3.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.75 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.88 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.98 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.01 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.09 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.15 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 6.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 6.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 6.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 6.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 6.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 6.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 6.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 6.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 6.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 6.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 6.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 6.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 6.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 6.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 6.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 6.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 6.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 6.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 6.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 6.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 6.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 7.50 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 7.68 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 7.82 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 7.87 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 7.97 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 8.05 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 7.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 7.50 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 7.59 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 7.67 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 7.69 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 7.74 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 7.78 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 7.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 7.50 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 7.63 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 7.73 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 7.76 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 7.84 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 7.90 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 7.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 15.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 15.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 15.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 15.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 15.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 15.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 15.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 15.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 15.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 15.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 15.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 15.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 15.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 15.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 15.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 15.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 15.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 15.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 15.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 15.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 15.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 2.70 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 2.88 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.02 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.07 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.17 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 3.25 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 3.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 2.70 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 2.79 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 2.87 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 2.89 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 2.94 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 2.98 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 2.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 2.70 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 2.83 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 2.93 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 2.96 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.04 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 3.10 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 2.96 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 6.75 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 6.93 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 7.07 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 7.12 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 7.22 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 7.30 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 7.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 6.75 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 6.84 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 6.92 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 6.94 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 6.99 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 7.03 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 6.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 6.75 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 6.88 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 6.98 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 7.01 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 7.09 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 7.15 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 7.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 10.80 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 10.98 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 11.12 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 11.17 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 11.27 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 11.35 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 11.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 10.80 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 10.89 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 10.97 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 10.99 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 11.04 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 11.08 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 10.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 10.80 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 10.93 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 11.03 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 11.06 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 11.14 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 11.20 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 11.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.50 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.68 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 13.82 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 13.87 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 13.97 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 14.05 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 13.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.50 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.59 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 13.67 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 13.69 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 13.74 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 13.78 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 13.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.50 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.63 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 13.73 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 13.76 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 13.84 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 13.90 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 13.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 27.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 27.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 27.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 27.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 27.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 27.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 27.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 27.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 27.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 27.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 27.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 27.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 27.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 27.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 27.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 27.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 27.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 27.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 27.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 27.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 27.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.32 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.50 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.64 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.69 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.79 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.87 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.32 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.41 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.49 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.51 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.56 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.60 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.43 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.32 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.45 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.55 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.58 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 4.66 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 4.72 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.58 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 10.80 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 10.98 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 11.12 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 11.17 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 11.27 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 11.35 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 11.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 10.80 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 10.89 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 10.97 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 10.99 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 11.04 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 11.08 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 10.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 10.80 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 10.93 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 11.03 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 11.06 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 11.14 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 11.20 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 11.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 17.28 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 17.46 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 17.60 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 17.65 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 17.75 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 17.83 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 17.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 17.28 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 17.37 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 17.45 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 17.47 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 17.52 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 17.56 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 17.39 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 17.28 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 17.41 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 17.51 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 17.54 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 17.62 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 17.68 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 17.54 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 21.60 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 21.78 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 21.92 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 21.97 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 22.07 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 22.15 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 22.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 21.60 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 21.69 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 21.77 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 21.79 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 21.84 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 21.88 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 21.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 21.60 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 21.73 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 21.83 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 21.86 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 21.94 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 22.00 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 21.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 43.20 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 43.38 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 43.52 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 43.57 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 43.67 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 43.75 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 43.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 43.20 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 43.29 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 43.37 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 43.39 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 43.44 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 43.48 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 43.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 43.20 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 43.33 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 43.43 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 43.46 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 43.54 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 43.60 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 43.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.80 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.98 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 5.12 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 5.17 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 5.27 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 5.35 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 5.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.80 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.89 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 4.97 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 4.99 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 5.04 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 5.08 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 4.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 4.80 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 4.93 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 5.03 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 5.06 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 5.14 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 5.20 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 5.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 12.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 12.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 12.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 12.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 12.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 12.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 12.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 12.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 12.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 12.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 12.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 12.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 12.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 12.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 12.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 12.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 12.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 12.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 12.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 12.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 12.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 19.20 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 19.38 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 19.52 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 19.57 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 19.67 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 19.75 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 19.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 19.20 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 19.29 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 19.37 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 19.39 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 19.44 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 19.48 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 19.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 19.20 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 19.33 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 19.43 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 19.46 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 19.54 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 19.60 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 19.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 24.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 24.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 24.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 24.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 24.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 24.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 24.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 24.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 24.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 24.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 24.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 24.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 24.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 24.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 24.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 24.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 24.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 24.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 24.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 24.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 24.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 48.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 48.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 48.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 48.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 48.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 48.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 48.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 48.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 48.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 48.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 48.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 48.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 48.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 48.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 48.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 48.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 48.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 48.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 48.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 48.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 48.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.30 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.48 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.62 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.67 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.77 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 3.85 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 3.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.30 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.39 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.47 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.49 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.54 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 3.58 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 3.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 3.30 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 3.43 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 3.53 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 3.56 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 3.64 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 3.70 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 3.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 8.25 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 8.43 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 8.57 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 8.62 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 8.72 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 8.80 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 8.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 8.25 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 8.34 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 8.42 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 8.44 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 8.49 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 8.53 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 8.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 8.25 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 8.38 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 8.48 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 8.51 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 8.59 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 8.65 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 8.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.20 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.38 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 13.52 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 13.57 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 13.67 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 13.75 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 13.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.20 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.29 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 13.37 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 13.39 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 13.44 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 13.48 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 13.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.20 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.33 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 13.43 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 13.46 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 13.54 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 13.60 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 13.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 16.50 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 16.68 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 16.82 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 16.87 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 16.97 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 17.05 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 16.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 16.50 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 16.59 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 16.67 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 16.69 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 16.74 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 16.78 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 16.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 16.50 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 16.63 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 16.73 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 16.76 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 16.84 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 16.90 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 16.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 33.00 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 33.18 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 33.32 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 33.37 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 33.47 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 33.55 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 33.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 33.00 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 33.09 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 33.17 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 33.19 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 33.24 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 33.28 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 33.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 33.00 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 33.13 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 33.23 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 33.26 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 33.34 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 33.40 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 33.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 5.52 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 5.70 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 5.84 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 5.89 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 5.99 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 6.07 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 5.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 5.52 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 5.61 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 5.69 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 5.71 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 5.76 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 5.80 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 5.63 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 5.52 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 5.65 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 5.75 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 5.78 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 5.86 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 5.92 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 5.78 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.80 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.98 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 14.12 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 14.17 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 14.27 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 14.35 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 14.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.80 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.89 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 13.97 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 13.99 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 14.04 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 14.08 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 13.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 13.80 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 13.93 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 14.03 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 14.06 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 14.14 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 14.20 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 14.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 22.08 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 22.26 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 22.40 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 22.45 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 22.55 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 22.63 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 22.53 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 22.08 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 22.17 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 22.25 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 22.27 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 22.32 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 22.36 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 22.19 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 22.08 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 22.21 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 22.31 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 22.34 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 22.42 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 22.48 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 22.34 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 27.60 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 27.78 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 27.92 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 27.97 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 28.07 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 28.15 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 28.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 27.60 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 27.69 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 27.77 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 27.79 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 27.84 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 27.88 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 27.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 27.60 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 27.73 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 27.83 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 27.86 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 27.94 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 28.00 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 27.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 55.20 s | 183 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 55.38 s | 137 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 55.52 s | 46 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 55.57 s | 107 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 55.67 s | 76 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 55.75 s | 152 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 55.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 55.20 s | 95 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 55.29 s | 71 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 55.37 s | 24 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 55.39 s | 55 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 55.44 s | 39 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 55.48 s | 79 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 55.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Chip swarm collapse as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Swarm establishes | 55.20 s | 132 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision drift, va |
| Cost/pain beat | 55.33 s | 99 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keeps moving — |
| Gather (anticipation) | 55.43 s | 33 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and collapse feel |
| Collapse | 55.46 s | 77 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. Trails/st |
| Birth | 55.54 s | 55 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 200–400 ms. |
| Meaning hold | 55.60 s | 110 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Next beat overlap | 55.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Chip swarm collapse

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Chip swarm collapse

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Chip swarm collapse

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Chip swarm collapse

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Chip swarm collapse

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Chip swarm collapse

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Chip swarm collapse

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Chip swarm collapse

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Chip swarm collapse

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Chip swarm collapse

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Chip swarm collapse

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Chip swarm collapse

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Chip swarm collapse

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Chip swarm collapse

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Chip swarm collapse

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Chip swarm collapse

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Chip swarm collapse

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Chip swarm collapse

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Chip swarm collapse

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Chip swarm collapse

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Chip swarm collapse

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Chip swarm collapse

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Chip swarm collapse

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Chip swarm collapse

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Chip swarm collapse

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Chip swarm collapse

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Chip swarm collapse

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Chip swarm collapse

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Chip swarm collapse

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Chip swarm collapse

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Chip swarm collapse

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Chip swarm collapse

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Chip swarm collapse

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Chip swarm collapse

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Chip swarm collapse

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Chip swarm collapse

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Chip swarm collapse

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Chip swarm collapse

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Chip swarm collapse

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Chip swarm collapse

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Chip swarm collapse

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Chip swarm collapse

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Chip swarm collapse

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Chip swarm collapse

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Chip swarm collapse

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Chip swarm collapse

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Chip swarm collapse

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Chip swarm collapse

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Chip swarm collapse

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Chip swarm collapse

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Chip swarm collapse

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Chip swarm collapse

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Chip swarm collapse

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Chip swarm collapse

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Chip swarm collapse

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Chip swarm collapse

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Chip swarm collapse

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Chip swarm collapse

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Chip swarm collapse

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Chip swarm collapse

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Chip swarm collapse

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Chip swarm collapse

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Chip swarm collapse

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Chip swarm collapse

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Chip swarm collapse

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Chip swarm collapse

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Chip swarm collapse

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Chip swarm collapse

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Chip swarm collapse

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Chip swarm collapse

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Chip swarm collapse

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Chip swarm collapse

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Swarm establishes | 0 ms | 1200 ms | Chips stagger in 100–300 ms (or already swarming on frame one for hook energy), gentle bob/collision |
| Cost/pain beat | 1200 ms | 900 ms | Optional: bill scrolls, counter climbs, headline names the pain ('15 tools. 15 logins.'). Swarm keep |
| Gather (anticipation) | 2100 ms | 300 ms | Chips pause, orient toward centre, slight scale-down. A held breath before collapse; skip it and col |
| Collapse | 2400 ms | 700 ms | Chips accelerate centre-ward power2.in, stagger 20–50 ms, shrink + blur + desaturate as they arrive. |
| Birth | 3100 ms | 500 ms | Protagonist emerges at collapse point: dot pops back.out(1.6), ring shockwave expands, glow blooms 2 |
| Meaning hold | 3600 ms | 1000 ms | Emerged object labelled/held: 'One workspace.' Small type, quiet frame, saturation calm. |
| Hold / read | 4600 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power2.in` t→90% | `power3.in` t→90% | `back.out(1.6)` t→90% | `expo.out` t→90% | `sine.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 300 ms | 290 ms | 292 ms | 92 ms | 100 ms | 239 ms |
| 500 ms | 483 ms | 487 ms | 152 ms | 166 ms | 398 ms |
| 700 ms | 676 ms | 682 ms | 214 ms | 233 ms | 557 ms |
| 900 ms | 869 ms | 877 ms | 274 ms | 299 ms | 716 ms |
| 1200 ms | 1159 ms | 1169 ms | 366 ms | 399 ms | 955 ms |
| 2000 ms | 1931 ms | 1949 ms | 610 ms | 665 ms | 1591 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `power3.in` | none | none | 4.00× | 84% | 97% | general use |
| `back.out(1.6)` | 8.98% | none | 4.60× | 13% | 30% | small elements only |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power2.in` (peak-velocity factor 3.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 300 ms | 500 ms | 700 ms | 900 ms | 1200 ms | 2000 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 160 px | 533 / 1,599 | 320 / 960 | 229 / 685 | 178 / 533 | 133 / 400 | 80 / 240 |
| 320 px | 1,067 / 3,198 | 640 / 1,919 | 457 / 1,371 | 356 / 1,066 | 267 / 800 | 160 / 480 |
| 560 px | 1,867 / 5,597 | 1,120 / 3,358 | 800 / 2,399 | 622 / 1,866 | 467 / 1,399 | 280 / 840 |
| 820 px | 2,733 / 8,196 | 1,640 / 4,918 | 1,171 / 3,513 | 911 / 2,732 | 683 / 2,049 | 410 / 1,229 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 20 ms stagger | 35 ms stagger | 50 ms stagger | 120 ms stagger | 250 ms stagger |
| --- | --- | --- | --- | --- | --- |
| 2 | 20 ms | 35 ms | 50 ms | 120 ms | 250 ms |
| 3 | 40 ms | 70 ms | 100 ms | 240 ms | 500 ms |
| 4 | 60 ms | 105 ms | 150 ms | 360 ms | 750 ms |
| 5 | 80 ms | 140 ms | 200 ms | 480 ms | 1000 ms |
| 6 | 100 ms | 175 ms | 250 ms | 600 ms | 1250 ms |
| 7 | 120 ms | 210 ms | 300 ms | 720 ms | 1500 ms |
| 8 | 140 ms | 245 ms | 350 ms | 840 ms | 1750 ms |
| 9 | 160 ms | 280 ms | 400 ms | 960 ms | 2000 ms |
| 10 | 180 ms | 315 ms | 450 ms | 1080 ms | 2250 ms |
| 11 | 200 ms | 350 ms | 500 ms | 1200 ms | 2500 ms |
| 12 | 220 ms | 385 ms | 550 ms | 1320 ms | 2750 ms |
| 13 | 240 ms | 420 ms | 600 ms | 1440 ms | 3000 ms |
| 14 | 260 ms | 455 ms | 650 ms | 1560 ms | 3250 ms |
| 15 | 280 ms | 490 ms | 700 ms | 1680 ms | 3500 ms |
| 16 | 300 ms | 525 ms | 750 ms | 1800 ms | 3750 ms |
| 17 | 320 ms | 560 ms | 800 ms | 1920 ms | 4000 ms |
| 18 | 340 ms | 595 ms | 850 ms | 2040 ms | 4250 ms |
| 19 | 360 ms | 630 ms | 900 ms | 2160 ms | 4500 ms |
| 20 | 380 ms | 665 ms | 950 ms | 2280 ms | 4750 ms |
| 21 | 400 ms | 700 ms | 1000 ms | 2400 ms | 5000 ms |
| 22 | 420 ms | 735 ms | 1050 ms | 2520 ms | 5250 ms |
| 23 | 440 ms | 770 ms | 1100 ms | 2640 ms | 5500 ms |
| 24 | 460 ms | 805 ms | 1150 ms | 2760 ms | 5750 ms |
| 25 | 480 ms | 840 ms | 1200 ms | 2880 ms | 6000 ms |
| 26 | 500 ms | 875 ms | 1250 ms | 3000 ms | 6250 ms |
| 27 | 520 ms | 910 ms | 1300 ms | 3120 ms | 6500 ms |
| 28 | 540 ms | 945 ms | 1350 ms | 3240 ms | 6750 ms |
| 29 | 560 ms | 980 ms | 1400 ms | 3360 ms | 7000 ms |
| 30 | 580 ms | 1015 ms | 1450 ms | 3480 ms | 7250 ms |
| 31 | 600 ms | 1050 ms | 1500 ms | 3600 ms | 7500 ms |
| 32 | 620 ms | 1085 ms | 1550 ms | 3720 ms | 7750 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 300 ms | 7.2 (7) | 7.5 (8) | 9.0 (9) | 18.0 (18) |
| 500 ms | 12.0 (12) | 12.5 (12) | 15.0 (15) | 30.0 (30) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 700 ms | 16.8 (17) | 17.5 (18) | 21.0 (21) | 42.0 (42) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1200 ms | 28.8 (29) | 30.0 (30) | 36.0 (36) | 72.0 (72) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2000 ms | 48.0 (48) | 50.0 (50) | 60.0 (60) | 120.0 (120) |

### C6. Format scaling

Reference Chip swarm collapse: 700 ms / 420 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 700 ms | 420 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 500 ms | 496 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 600 ms | 454 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 560 ms | 470 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 800 ms | 395 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 700 ms Chip swarm collapse beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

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

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `power3.in` | 0% | 0% | 0% | 1% | 3% | 6% | 13% | 24% | 41% | 66% | 100% | — | 84% | 97% | 4.00× |
| `back.out(1.6)` | 0% | 40% | 69% | 89% | 101% | 108% | 109% | 107% | 104% | 101% | 100% | 9.0% | 13% | 30% | 4.60× |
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
| Swarm establishes | 0 ms | none or room tone | — |
| Cost/pain beat | 1200 ms | none or room tone | — |
| Gather (anticipation) | 2100 ms | none or room tone | — |
| Collapse | 2400 ms | soft whoosh, peak-aligned | −18 to −12 dBFS peak, short decay |
| Birth | 3100 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Meaning hold | 3600 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Collapse feels weak | No gather, ease-out, no birth pop | Anticipation 300 ms + power2.in + back.out birth. |
| Swarm feels like screensaver | Motion without pain beat | Add cost/headline beat while swarm moves. |
| Chips collide visually | Overlapping paths to centre | Stagger 35 ms; shrink early; blur arrivals. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `09-deck-fan.md` · Next: `11-selection-box.md` · Index: `README.md`
