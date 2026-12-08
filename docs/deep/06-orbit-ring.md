# Deep dive — Orbit ring

*Also called: integration orbit, avatar ring, ecosystem wheel. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

Elements — integration logos, avatars, feature chips, model cards — are arranged on a ring around a central protagonist and rotate slowly, or assemble onto the ring one by one. 'Many things, one centre' becomes a single readable diagram that moves.

## Narrative job

Orbit shows ecosystem, integrations, team, or capability breadth without a list. The centre is the product; the ring is everything it connects. Assembly onto the ring is proof of breadth; slow rotation is ambient confidence; one element leaving the ring to be used is a story.

## Use it when

- Integrations / ecosystem breadth (many logos, one hub).
- Team/collaboration: avatars around a document.
- Feature constellation around a core capability.

## Avoid it when

- Logos you do not have rights/permission to show, or integrations that do not exist — product truth law applies to orbit contents.
- More than ~14 items on one ring; use two rings or a wall instead.
- Fast rotation with readable labels; labels orbit as icons or not at all.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with back.out(1.4). Guide ring draws/fades in. |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if they carry glyphs. |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| **Total (typical)** |  | **5400 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Ring radius | 260–420 px at 1080p | 340 px | Radius vs item size: circumference 2πr must fit items with ≥24 px gaps. r=340 → 2136 px circumference → 12 items of 120 px + gaps. |
| Item count | 6–14 | 9–12 | Odd counts avoid a dead item at exact bottom centre; prime-ish counts look designed, not gridded. |
| Assembly stagger | 100–250 ms | 160 ms | Clockwise from top reads as intentional; random order reads as swarm (use swarm grammar if chaos is the point). |
| Rotation speed | 4–10°/s | 6°/s | Ambient, not a merry-go-round. Pause rotation when an item is chosen. |
| Counter-rotation | items stay upright | always for glyphs/logos | Logos upside down = brand damage and comedy. Counter-rotate item inner layer. |
| Depth cue | back items scale 0.85, opacity 0.7 | subtle | Fake 3D tilt: ring as ellipse (scaleY 0.82) with size/opacity by y position. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `back.out(1.4)` | 0% | 38% | 67% | 86% | 99% | 105% | 107% | 106% | 104% | 101% | 100% | 7.1% | 14% | 33% | 4.40× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |

## GSAP implementation

```js
// Orbit assembly + slow rotation with upright items.
// Items absolutely positioned centre; transformOrigin at centre.
function orbit(tl, ring, items, at, radius = 340) {
  items.forEach((el, i) => {
    const a = (i / items.length) * Math.PI * 2 - Math.PI / 2;
    tl.fromTo(el, { x: 0, y: 0, scale: 0, opacity: 0 },
      { x: Math.cos(a) * radius, y: Math.sin(a) * radius * 0.82,
        scale: 1, opacity: 1, duration: 0.55,
        ease: "back.out(1.4)" }, at + i * 0.16);
  });
  // Ambient rotation: rotate wrapper, counter-rotate items.
  tl.to(ring, { rotation: 14, duration: 2.4, ease: "sine.inOut" },
        at + items.length * 0.16)
    .to(items, { rotation: -14, duration: 2.4, ease: "sine.inOut" },
        at + items.length * 0.16);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Logo orbit | Integration marks on ring; centre is product logo. Rights/accuracy check mandatory. | See scenario library (Appendix B) for category fits |
| Avatar ring | Team faces around a doc; one avatar's cursor enters centre and edits. | See scenario library (Appendix B) for category fits |
| Chip constellation | Feature chips at varied radii (not one ring) — looser, more editorial. | See scenario library (Appendix B) for category fits |
| Double ring | Inner ring core features, outer ring integrations, counter-rotating slowly. | See scenario library (Appendix B) for category fits |
| Orbit-to-list | Ring items fly into a checklist column and tick off: breadth becomes completion. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Logos upside down | Items rotate with ring; marks unreadable. | Counter-rotate inner layer every frame. |
| Ring too crowded | Items overlap; breadth reads as clutter (chaos, not ecosystem). | Fewer items or larger radius; ≥24 px gaps. |
| Spin too fast | Labels blur; viewer chases items. | 4–10°/s; pause on selection. |
| Centre weaker than ring | Eye orbits, never lands; product forgotten. | Centre largest, accent glow, establishes first. |
| Orbit with no handoff | Ring fades out; breadth never used. | One item chosen → demo; or ring collapses into protagonist. |

## Fictional worked examples

- **Nimbus (fictional):** Nine generic app glyphs (fictional marks) assemble around blue dot; calendar glyph travels centre and opens the schedule demo.
- **Fernway (fictional):** Avatar ring around onboarding doc; avatars check in one by one, ring becomes progress circle.
- **Ledgerly (fictional):** Bank/feed/tax chips orbit invoice; tax chip chosen, flies into invoice panel as a new row.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 1200 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Orbit ring as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 0.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 0.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 0.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 0.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.90 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 1.01 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 1.28 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 1.81 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.97 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 1.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.90 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.96 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 1.10 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 1.37 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.45 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 1.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 0.90 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 0.98 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 1.17 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 1.56 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 1.67 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 1.52 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 2.25 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 2.36 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 2.63 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 3.16 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 3.32 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 3.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 2.25 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 2.31 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 2.45 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 2.72 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 2.80 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 2.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 2.25 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 2.33 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 2.52 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 2.91 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 3.02 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 2.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.60 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.71 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.98 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.51 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.67 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.60 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.66 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.80 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.07 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.15 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 3.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.60 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.68 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.87 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.26 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.37 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.50 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.61 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.88 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 5.41 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.57 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 5.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.50 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.56 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.70 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.97 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.05 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.50 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.58 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.77 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 5.16 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.27 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 5.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 9.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 9.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 9.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 9.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 10.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 9.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 9.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 9.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 9.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 9.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 9.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 9.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 9.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 9.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 9.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 9.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 9.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 9.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 1.50 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 1.61 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 1.88 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 2.41 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 2.57 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 2.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 1.50 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 1.56 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 1.70 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 1.97 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 2.05 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 1.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 1.50 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 1.58 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 1.77 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 2.16 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 2.27 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 2.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.75 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.86 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.13 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.66 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.82 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.75 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.81 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.95 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.22 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.30 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.75 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.83 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.02 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.41 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.52 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 6.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 6.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 6.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 6.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 7.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 6.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 6.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 6.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 6.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 6.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 6.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 6.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 6.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 6.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 6.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 6.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 6.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 6.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 7.50 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 7.61 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 7.88 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 8.41 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 8.57 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 8.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 7.50 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 7.56 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 7.70 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 7.97 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 8.05 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 7.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 7.50 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 7.58 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 7.77 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 8.16 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 8.27 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 8.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 15.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 15.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 15.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 15.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 16.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 15.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 15.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 15.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 15.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 15.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 15.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 15.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 15.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 15.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 15.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 15.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 15.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 15.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 2.70 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 2.81 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.08 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 3.61 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 3.77 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 3.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 2.70 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 2.76 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 2.90 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 3.17 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 3.25 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 3.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 2.70 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 2.78 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 2.97 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 3.36 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 3.47 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 3.32 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 6.75 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 6.86 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 7.13 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 7.66 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 7.82 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 7.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 6.75 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 6.81 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 6.95 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 7.22 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 7.30 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 7.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 6.75 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 6.83 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 7.02 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 7.41 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 7.52 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 7.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 10.80 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 10.91 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 11.18 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 11.71 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 11.87 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 11.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 10.80 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 10.86 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 11.00 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 11.27 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 11.35 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 11.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 10.80 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 10.88 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 11.07 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 11.46 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 11.57 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 11.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.50 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.61 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 13.88 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 14.41 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 14.57 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 14.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.50 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.56 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 13.70 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 13.97 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 14.05 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 13.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.50 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.58 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 13.77 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 14.16 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 14.27 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 14.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 27.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 27.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 27.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 27.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 28.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 27.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 27.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 27.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 27.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 27.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 27.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 27.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 27.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 27.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 27.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 27.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 27.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 27.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.32 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.43 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.70 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 5.23 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.39 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 5.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.32 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.38 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.52 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.79 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.87 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.69 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.32 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.40 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 4.59 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.98 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.09 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.94 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 10.80 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 10.91 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 11.18 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 11.71 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 11.87 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 11.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 10.80 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 10.86 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 11.00 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 11.27 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 11.35 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 11.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 10.80 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 10.88 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 11.07 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 11.46 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 11.57 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 11.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 17.28 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 17.39 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 17.66 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 18.19 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 18.35 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 18.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 17.28 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 17.34 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 17.48 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 17.75 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 17.83 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 17.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 17.28 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 17.36 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 17.55 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 17.94 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 18.05 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 17.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 21.60 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 21.71 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 21.98 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 22.51 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 22.67 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 22.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 21.60 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 21.66 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 21.80 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 22.07 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 22.15 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 21.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 21.60 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 21.68 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 21.87 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 22.26 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 22.37 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 22.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 43.20 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 43.31 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 43.58 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 44.11 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 44.27 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 44.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 43.20 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 43.26 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 43.40 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 43.67 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 43.75 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 43.57 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 43.20 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 43.28 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 43.47 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 43.86 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 43.97 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 43.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.80 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.91 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 5.18 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 5.71 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.87 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 5.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.80 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.86 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 5.00 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 5.27 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.35 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 5.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 4.80 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 4.88 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 5.07 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 5.46 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 5.57 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 5.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 12.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 12.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 12.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 12.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 13.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 12.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 12.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 12.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 12.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 12.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 12.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 12.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 12.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 12.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 12.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 12.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 12.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 12.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 19.20 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 19.31 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 19.58 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 20.11 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 20.27 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 20.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 19.20 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 19.26 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 19.40 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 19.67 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 19.75 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 19.57 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 19.20 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 19.28 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 19.47 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 19.86 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 19.97 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 19.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 24.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 24.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 24.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 24.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 25.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 24.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 24.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 24.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 24.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 24.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 24.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 24.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 24.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 24.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 24.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 24.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 24.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 24.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 48.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 48.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 48.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 48.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 49.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 48.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 48.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 48.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 48.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 48.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 48.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 48.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 48.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 48.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 48.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 48.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 48.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 48.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.30 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.41 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.68 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 4.21 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.37 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 4.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.30 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.36 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.50 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 3.77 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 3.85 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 3.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 3.30 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 3.38 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 3.57 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 3.96 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4.07 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 3.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 8.25 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 8.36 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 8.63 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 9.16 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 9.32 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 9.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 8.25 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 8.31 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 8.45 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 8.72 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 8.80 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 8.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 8.25 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 8.33 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 8.52 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 8.91 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 9.02 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 8.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.20 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.31 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 13.58 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 14.11 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 14.27 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 14.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.20 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.26 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 13.40 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 13.67 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 13.75 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 13.57 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.20 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.28 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 13.47 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 13.86 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 13.97 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 13.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 16.50 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 16.61 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 16.88 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 17.41 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 17.57 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 17.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 16.50 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 16.56 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 16.70 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 16.97 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 17.05 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 16.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 16.50 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 16.58 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 16.77 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 17.16 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 17.27 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 17.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 33.00 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 33.11 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 33.38 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 33.91 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 34.07 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 33.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 33.00 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 33.06 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 33.20 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 33.47 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 33.55 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 33.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 33.00 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 33.08 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 33.27 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 33.66 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 33.77 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 33.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈1.20 s (20.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 5.52 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 5.63 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 5.90 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 6.43 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 6.59 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 6.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.86 s (14.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 5.52 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 5.58 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 5.72 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 5.99 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 6.07 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 5.89 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈1.02 s (17.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 5.52 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 5.60 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 5.79 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 6.18 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 6.29 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 6.14 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈1.20 s (8.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.80 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.91 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 14.18 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 14.71 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 14.87 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 14.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.86 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.80 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.86 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 14.00 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 14.27 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 14.35 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 14.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈1.02 s (6.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 13.80 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 13.88 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 14.07 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 14.46 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 14.57 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 14.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈1.20 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 22.08 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 22.19 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 22.46 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 22.99 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 23.15 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 23.03 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.86 s (3.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 22.08 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 22.14 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 22.28 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 22.55 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 22.63 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 22.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈1.02 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 22.08 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 22.16 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 22.35 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 22.74 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 22.85 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 22.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈1.20 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 27.60 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 27.71 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 27.98 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 28.51 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 28.67 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 28.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.86 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 27.60 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 27.66 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 27.80 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 28.07 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 28.15 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 27.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈1.02 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 27.60 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 27.68 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 27.87 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 28.26 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 28.37 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 28.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈1.20 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 55.20 s | 111 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 55.31 s | 267 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 55.58 s | 533 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 56.11 s | 156 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 56.27 s | 133 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 56.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.86 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 55.20 s | 58 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 55.26 s | 138 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 55.40 s | 276 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 55.67 s | 81 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 55.75 s | 69 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 55.57 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Orbit ring as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈1.02 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Centre establishes | 55.20 s | 80 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 55.28 s | 193 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in place with |
| Slow rotation | 55.47 s | 385 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay upright if  |
| One item is chosen | 55.86 s | 112 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 55.97 s | 96 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just fade. |
| Next beat overlap | 55.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Orbit ring

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Orbit ring

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Orbit ring

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Orbit ring

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Orbit ring

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Orbit ring

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Orbit ring

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Orbit ring

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Orbit ring

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Orbit ring

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Orbit ring

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Orbit ring

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Orbit ring

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Orbit ring

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Orbit ring

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Orbit ring

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Orbit ring

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Orbit ring

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Orbit ring

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Orbit ring

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Orbit ring

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Orbit ring

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Orbit ring

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Orbit ring

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Orbit ring

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Orbit ring

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Orbit ring

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Orbit ring

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Orbit ring

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Orbit ring

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Orbit ring

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Orbit ring

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Orbit ring

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Orbit ring

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Orbit ring

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Orbit ring

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Orbit ring

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Orbit ring

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Orbit ring

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Orbit ring

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Orbit ring

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Orbit ring

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Orbit ring

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Orbit ring

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Orbit ring

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Orbit ring

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Orbit ring

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Orbit ring

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Orbit ring

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Orbit ring

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Orbit ring

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Orbit ring

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Orbit ring

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Orbit ring

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Orbit ring

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Orbit ring

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Orbit ring

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Orbit ring

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Orbit ring

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Orbit ring

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Orbit ring

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Orbit ring

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Orbit ring

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Orbit ring

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Orbit ring

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Orbit ring

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Orbit ring

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Orbit ring

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Orbit ring

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Orbit ring

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Orbit ring

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Orbit ring

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Centre establishes | 0 ms | 500 ms | Protagonist/logo/core card lands centre, glow pool beneath. Centre must read before ring arrives. |
| Ring assembles | 500 ms | 1200 ms | Items pop onto ring positions stagger 100–250 ms, each travelling from centre outward or scaling in  |
| Slow rotation | 1700 ms | 2400 ms | Ring rotates 10–25° over the hold (never full spin at reading speed); items counter-rotate to stay u |
| One item is chosen | 4100 ms | 700 ms | A single item scales up, travels to centre/UI, others dim to 40%. Breadth becomes a specific story. |
| Resolve | 4800 ms | 600 ms | Ring collapses into centre, or camera pushes through centre into demo. Orbit must hand off, not just |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `back.out(1.4)` t→90% | `power3.out` t→90% | `sine.inOut` t→90% | `power2.inOut` t→90% | `expo.out` t→90% |
| --- | --- | --- | --- | --- | --- |
| 300 ms | 98 ms | 131 ms | 239 ms | 212 ms | 100 ms |
| 600 ms | 195 ms | 263 ms | 477 ms | 425 ms | 200 ms |
| 1200 ms | 391 ms | 526 ms | 955 ms | 850 ms | 399 ms |
| 2400 ms | 781 ms | 1051 ms | 1909 ms | 1699 ms | 798 ms |
| 4000 ms | 1302 ms | 1752 ms | 3182 ms | 2832 ms | 1330 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `back.out(1.4)` | 7.06% | none | 4.40× | 14% | 33% | small elements only |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `back.out(1.4)` (peak-velocity factor 4.40× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 300 ms | 600 ms | 1200 ms | 2400 ms | 4000 ms |
| --- | --- | --- | --- | --- | --- |
| 120 px | 400 / 1,759 | 200 / 879 | 100 / 440 | 50 / 220 | 30 / 132 |
| 240 px | 800 / 3,518 | 400 / 1,759 | 200 / 879 | 100 / 440 | 60 / 264 |
| 340 px | 1,133 / 4,983 | 567 / 2,492 | 283 / 1,246 | 142 / 623 | 85 / 374 |
| 480 px | 1,600 / 7,035 | 800 / 3,518 | 400 / 1,759 | 200 / 879 | 120 / 528 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 80 ms stagger | 120 ms stagger | 160 ms stagger | 250 ms stagger | 400 ms stagger |
| --- | --- | --- | --- | --- | --- |
| 2 | 80 ms | 120 ms | 160 ms | 250 ms | 400 ms |
| 3 | 160 ms | 240 ms | 320 ms | 500 ms | 800 ms |
| 4 | 240 ms | 360 ms | 480 ms | 750 ms | 1200 ms |
| 5 | 320 ms | 480 ms | 640 ms | 1000 ms | 1600 ms |
| 6 | 400 ms | 600 ms | 800 ms | 1250 ms | 2000 ms |
| 7 | 480 ms | 720 ms | 960 ms | 1500 ms | 2400 ms |
| 8 | 560 ms | 840 ms | 1120 ms | 1750 ms | 2800 ms |
| 9 | 640 ms | 960 ms | 1280 ms | 2000 ms | 3200 ms |
| 10 | 720 ms | 1080 ms | 1440 ms | 2250 ms | 3600 ms |
| 11 | 800 ms | 1200 ms | 1600 ms | 2500 ms | 4000 ms |
| 12 | 880 ms | 1320 ms | 1760 ms | 2750 ms | 4400 ms |
| 13 | 960 ms | 1440 ms | 1920 ms | 3000 ms | 4800 ms |
| 14 | 1040 ms | 1560 ms | 2080 ms | 3250 ms | 5200 ms |
| 15 | 1120 ms | 1680 ms | 2240 ms | 3500 ms | 5600 ms |
| 16 | 1200 ms | 1800 ms | 2400 ms | 3750 ms | 6000 ms |
| 17 | 1280 ms | 1920 ms | 2560 ms | 4000 ms | 6400 ms |
| 18 | 1360 ms | 2040 ms | 2720 ms | 4250 ms | 6800 ms |
| 19 | 1440 ms | 2160 ms | 2880 ms | 4500 ms | 7200 ms |
| 20 | 1520 ms | 2280 ms | 3040 ms | 4750 ms | 7600 ms |
| 21 | 1600 ms | 2400 ms | 3200 ms | 5000 ms | 8000 ms |
| 22 | 1680 ms | 2520 ms | 3360 ms | 5250 ms | 8400 ms |
| 23 | 1760 ms | 2640 ms | 3520 ms | 5500 ms | 8800 ms |
| 24 | 1840 ms | 2760 ms | 3680 ms | 5750 ms | 9200 ms |
| 25 | 1920 ms | 2880 ms | 3840 ms | 6000 ms | 9600 ms |
| 26 | 2000 ms | 3000 ms | 4000 ms | 6250 ms | 10000 ms |
| 27 | 2080 ms | 3120 ms | 4160 ms | 6500 ms | 10400 ms |
| 28 | 2160 ms | 3240 ms | 4320 ms | 6750 ms | 10800 ms |
| 29 | 2240 ms | 3360 ms | 4480 ms | 7000 ms | 11200 ms |
| 30 | 2320 ms | 3480 ms | 4640 ms | 7250 ms | 11600 ms |
| 31 | 2400 ms | 3600 ms | 4800 ms | 7500 ms | 12000 ms |
| 32 | 2480 ms | 3720 ms | 4960 ms | 7750 ms | 12400 ms |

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
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1200 ms | 28.8 (29) | 30.0 (30) | 36.0 (36) | 72.0 (72) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2400 ms | 57.6 (58) | 60.0 (60) | 72.0 (72) | 144.0 (144) |
| 4000 ms | 96.0 (96) | 100.0 (100) | 120.0 (120) | 240.0 (240) |

### C6. Format scaling

Reference Orbit ring: 1200 ms / 340 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 1200 ms | 340 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 860 ms | 401 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 1020 ms | 367 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 960 ms | 381 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 1380 ms | 320 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 1200 ms Orbit ring beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 1200 ms | 20.0% of film | major beat | 5 such beats would fill the film |
| 10 s | 1200 ms | 12.0% of film | supporting beat | 8 such beats would fill the film |
| 15 s | 1200 ms | 8.0% of film | supporting beat | 12 such beats would fill the film |
| 24 s | 1200 ms | 5.0% of film | punctuation only | 20 such beats would fill the film |
| 30 s | 1200 ms | 4.0% of film | punctuation only | 25 such beats would fill the film |
| 45 s | 1200 ms | 2.7% of film | punctuation only | 38 such beats would fill the film |
| 60 s | 1200 ms | 2.0% of film | punctuation only | 50 such beats would fill the film |
| 90 s | 1200 ms | 1.3% of film | punctuation only | 75 such beats would fill the film |

### C8. Easing progress samples

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `back.out(1.4)` | 0% | 38% | 67% | 86% | 99% | 105% | 107% | 106% | 104% | 101% | 100% | 7.1% | 14% | 33% | 4.40× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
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
| Centre establishes | 0 ms | none or room tone | — |
| Ring assembles | 500 ms | none or room tone | — |
| Slow rotation | 1700 ms | none or room tone | — |
| One item is chosen | 4100 ms | none or room tone | — |
| Resolve | 4800 ms | none or room tone | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Orbit looks like a loading spinner | Ring guide too solid, rotation constant | Guide ring 12% opacity dashed; rotation eases and pauses. |
| Items collide at ellipse sides | scaleY compression ignored in spacing | Compute positions on ellipse; widen side gaps. |
| Assembly feels random | Random order/positions | Clockwise from top, equal angles. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `05-tunnel-dolly.md` · Next: `07-scramble-decode.md` · Index: `README.md`
