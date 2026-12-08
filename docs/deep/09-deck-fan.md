# Deep dive — Deck fan / card deck

*Also called: card fan, deck multiply, stacked cards. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

Cards multiply into a deck, fan out like a hand of cards or a spread on a table, travel along as a camera-tracked stack, then resolve to one chosen card. 'Many options/models/templates' becomes a physical object with weight, order and a top card that matters.

## Narrative job

Deck fan shows abundance with hierarchy: many, but ranked; choice, but guided. It suits templates, models, candidates, documents — anywhere the product's value is curating a pile into a pick.

## Use it when

- Template/model/candidate abundance → one recommendation.
- Document piles becoming an ordered stack.
- Camera travels along a glass deck to show depth of catalogue.

## Avoid it when

- Cards with readable detail while fanned/rotated — fan shows covers/titles only.
- Deck as pure decoration behind type; if cards do not resolve to a choice, use ambient grid instead.
- More than ~9 visible cards; beyond that use conveyor/wall grammar.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with depth. |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| **Total (typical)** |  | **4100 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Fan angle total | 24–60° across deck | 40° | Angle per card = total/(n−1). 7 cards at 40° = 6.7° steps: elegant. 90°+ = playing-card trick. |
| Rotation pivot | bottom centre, 120–200% card height below | 150% | Pivot below card creates fan arc; pivot at card centre creates pinwheel. transformOrigin '50% 150%'. |
| Multiply stagger | 100–200 ms | 140 ms | Centre-out order (middle card first) reads as designed; left-to-right reads as dealt. |
| Depth dimming | each layer −8% brightness, −4% scale | gradient | Depth must be systematic or deck looks like scattered duplicates. |
| Selection lift | scale 1.06–1.12, y −24 px, shadow + | 1.08 | Lift + straighten + brighten together = chosen. One cue alone is ambiguous. |
| Card corner radius | 16–28 px at 1080p | 20 px | Consistent with UI system; fan rotation exaggerates radius differences. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `back.out(1.3)` | 0% | 38% | 65% | 85% | 97% | 104% | 106% | 105% | 103% | 101% | 100% | 6.2% | 14% | 34% | 4.30× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

## GSAP implementation

```js
// Deck fan: multiply centre-out, fan around low pivot,
// chosen card lifts and straightens.
function deckFan(tl, cards, chosen, at) {
  const n = cards.length, mid = (n - 1) / 2;
  cards.forEach((card, i) => {
    const order = Math.abs(i - mid);          // centre first
    tl.fromTo(card,
      { rotation: 0, x: 0, y: 40, opacity: 0, scale: 0.92 },
      { rotation: (i - mid) * 6.7, x: (i - mid) * 92, y: 0,
        opacity: 1, scale: 1, duration: 0.65, ease: "power3.out",
        transformOrigin: "50% 150%" },
      at + order * 0.14);
  });
  tl.to(cards, { opacity: 0.45, filter: "blur(2px)",
                 duration: 0.5, ease: "power2.out" }, at + 1.6)
    .to(chosen, { rotation: 0, x: 0, y: -28, scale: 1.08,
                  opacity: 1, filter: "blur(0px)",
                  duration: 0.7, ease: "expo.out" }, at + 1.6);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Glass deck travel | Translucent cards in a receding stack; camera dollies along; covers glow at edges. | See scenario library (Appendix B) for category fits |
| Conveyor deck | Cards pass centre one by one, scaling up at centre (see counters/charts for sync). | See scenario library (Appendix B) for category fits |
| Deck shuffle | Cards riffle/reorder to show ranking/prioritisation; top card changes meaningfully. | See scenario library (Appendix B) for category fits |
| Deck collapse | Fan folds into one card (reverse multiply): many → one, chaos→order variant. | See scenario library (Appendix B) for category fits |
| Bento deck | Fan resolves into bento grid: abundance becomes organised feature map. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Pinwheel pivot | Rotation about card centre; fan looks like a star. | transformOrigin 50% 130–170%. |
| All cards equal brightness | No depth; duplicates look like a rendering error. | Systematic dim/scale by layer. |
| Readable text while rotated | Viewer tilts head, reads nothing. | Covers/titles only in fan; detail on chosen card. |
| Fan never resolves | Abundance without guidance = overwhelm (the pain, not the product). | Selection lift + resolve to demo. |
| Angle too wide | Cards exit frame / comedy playing cards. | Total 24–60°, check extremes at delivery crop. |

## Fictional worked examples

- **Atelier (fictional):** One template card multiplies to seven fanned covers; cursor taps centre card; it straightens, lifts, becomes editor canvas.
- **Fernway (fictional):** Candidate cards fan; three dim with 'not yet' tags, one lifts with 'ready' pill — curation shown.
- **Nimbus (fictional):** Task cards deck-multiply to show backlog, then collapse into Today's single card. Deck as chaos, collapse as order.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 900 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Deck fan / card deck as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 0.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 0.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 0.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.90 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 1.01 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 1.21 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 1.51 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 1.67 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 1.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.90 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.96 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 1.06 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 1.22 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 1.30 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 1.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 0.90 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 0.98 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 1.12 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 1.34 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 1.46 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 1.30 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 2.25 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 2.36 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 2.56 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 2.86 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 3.02 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 2.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 2.25 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 2.31 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 2.41 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 2.57 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 2.65 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 2.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 2.25 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 2.33 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 2.47 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 2.69 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 2.81 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 2.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.60 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.71 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.91 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.21 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.37 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.60 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.66 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.76 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 3.92 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.00 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 3.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.60 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.68 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.82 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.04 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.16 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.50 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.61 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.81 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 5.11 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 5.27 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 5.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.50 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.56 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.66 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.82 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.90 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.50 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.58 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.72 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.94 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 5.06 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 9.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 9.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 9.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 9.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 9.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 9.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 9.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 9.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 9.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 9.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 9.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 9.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 9.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 9.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 9.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 9.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 9.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 9.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 1.50 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 1.61 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 1.81 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 2.11 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 2.27 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 1.50 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 1.56 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 1.66 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 1.82 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 1.90 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 1.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 1.50 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 1.58 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 1.72 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 1.94 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 2.06 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 1.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.75 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.86 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.06 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.36 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.52 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.75 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.81 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.91 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.07 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.15 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 3.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.75 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.83 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.97 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.19 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.31 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 6.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 6.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 6.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 6.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 6.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 6.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 6.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 6.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 6.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 6.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 6.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 6.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 6.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 6.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 6.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 6.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 6.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 6.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 7.50 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 7.61 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 7.81 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 8.11 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 8.27 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 8.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 7.50 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 7.56 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 7.66 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 7.82 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 7.90 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 7.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 7.50 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 7.58 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 7.72 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 7.94 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 8.06 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 7.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 15.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 15.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 15.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 15.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 15.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 15.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 15.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 15.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 15.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 15.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 15.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 15.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 15.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 15.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 15.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 15.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 15.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 15.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 2.70 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 2.81 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.01 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 3.31 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 3.47 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 3.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 2.70 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 2.76 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 2.86 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 3.02 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 3.10 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 2.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 2.70 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 2.78 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 2.92 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 3.14 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 3.26 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 3.10 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 6.75 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 6.86 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 7.06 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 7.36 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 7.52 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 7.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 6.75 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 6.81 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 6.91 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 7.07 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 7.15 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 6.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 6.75 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 6.83 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 6.97 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 7.19 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 7.31 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 7.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 10.80 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 10.91 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 11.11 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 11.41 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 11.57 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 11.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 10.80 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 10.86 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 10.96 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 11.12 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 11.20 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 11.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 10.80 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 10.88 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 11.02 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 11.24 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 11.36 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 11.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.50 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.61 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 13.81 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 14.11 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 14.27 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 14.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.50 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.56 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 13.66 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 13.82 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 13.90 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 13.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.50 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.58 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 13.72 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 13.94 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 14.06 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 13.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 27.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 27.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 27.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 27.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 27.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 27.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 27.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 27.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 27.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 27.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 27.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 27.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 27.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 27.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 27.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 27.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 27.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 27.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.32 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.43 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.63 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.93 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 5.09 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.32 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.38 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.48 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.64 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.72 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.54 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.32 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.40 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.54 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 4.76 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.88 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 4.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 10.80 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 10.91 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 11.11 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 11.41 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 11.57 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 11.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 10.80 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 10.86 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 10.96 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 11.12 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 11.20 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 11.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 10.80 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 10.88 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 11.02 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 11.24 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 11.36 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 11.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 17.28 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 17.39 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 17.59 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 17.89 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 18.05 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 17.93 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 17.28 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 17.34 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 17.44 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 17.60 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 17.68 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 17.50 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 17.28 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 17.36 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 17.50 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 17.72 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 17.84 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 17.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 21.60 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 21.71 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 21.91 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 22.21 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 22.37 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 22.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 21.60 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 21.66 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 21.76 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 21.92 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 22.00 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 21.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 21.60 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 21.68 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 21.82 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 22.04 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 22.16 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 22.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 43.20 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 43.31 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 43.51 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 43.81 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 43.97 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 43.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 43.20 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 43.26 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 43.36 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 43.52 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 43.60 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 43.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 43.20 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 43.28 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 43.42 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 43.64 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 43.76 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 43.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.80 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.91 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 5.11 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 5.41 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 5.57 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 5.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.80 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.86 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 4.96 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 5.12 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 5.20 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 5.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 4.80 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 4.88 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 5.02 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 5.24 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 5.36 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 5.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 12.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 12.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 12.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 12.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 12.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 12.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 12.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 12.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 12.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 12.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 12.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 12.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 12.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 12.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 12.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 12.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 12.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 12.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 19.20 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 19.31 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 19.51 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 19.81 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 19.97 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 19.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 19.20 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 19.26 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 19.36 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 19.52 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 19.60 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 19.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 19.20 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 19.28 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 19.42 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 19.64 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 19.76 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 19.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 24.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 24.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 24.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 24.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 24.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 24.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 24.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 24.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 24.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 24.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 24.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 24.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 24.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 24.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 24.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 24.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 24.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 24.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 48.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 48.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 48.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 48.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 48.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 48.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 48.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 48.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 48.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 48.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 48.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 48.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 48.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 48.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 48.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 48.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 48.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 48.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.30 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.41 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.61 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 3.91 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 4.07 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 3.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.30 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.36 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.46 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 3.62 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 3.70 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 3.52 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 3.30 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 3.38 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 3.52 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 3.74 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 3.86 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 3.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 8.25 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 8.36 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 8.56 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 8.86 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 9.02 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 8.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 8.25 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 8.31 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 8.41 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 8.57 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 8.65 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 8.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 8.25 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 8.33 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 8.47 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 8.69 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 8.81 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 8.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.20 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.31 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 13.51 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 13.81 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 13.97 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 13.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.20 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.26 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 13.36 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 13.52 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 13.60 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 13.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.20 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.28 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 13.42 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 13.64 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 13.76 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 13.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 16.50 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 16.61 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 16.81 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 17.11 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 17.27 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 17.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 16.50 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 16.56 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 16.66 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 16.82 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 16.90 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 16.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 16.50 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 16.58 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 16.72 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 16.94 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 17.06 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 16.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 33.00 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 33.11 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 33.31 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 33.61 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 33.77 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 33.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 33.00 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 33.06 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 33.16 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 33.32 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 33.40 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 33.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 33.00 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 33.08 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 33.22 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 33.44 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 33.56 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 33.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.90 s (15.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 5.52 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 5.63 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 5.83 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 6.13 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 6.29 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 6.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 5.52 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 5.58 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 5.68 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 5.84 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 5.92 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 5.74 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈0.77 s (12.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 5.52 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 5.60 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 5.74 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 5.96 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 6.08 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 5.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈0.90 s (6.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.80 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.91 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 14.11 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 14.41 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 14.57 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 14.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.80 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.86 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 13.96 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 14.12 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 14.20 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 14.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈0.77 s (5.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 13.80 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 13.88 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 14.02 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 14.24 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 14.36 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 14.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈0.90 s (3.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 22.08 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 22.19 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 22.39 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 22.69 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 22.85 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 22.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 22.08 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 22.14 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 22.24 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 22.40 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 22.48 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 22.30 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈0.77 s (3.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 22.08 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 22.16 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 22.30 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 22.52 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 22.64 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 22.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈0.90 s (3.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 27.60 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 27.71 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 27.91 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 28.21 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 28.37 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 28.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 27.60 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 27.66 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 27.76 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 27.92 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 28.00 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 27.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈0.77 s (2.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 27.60 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 27.68 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 27.82 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 28.04 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 28.16 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 28.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈0.90 s (1.5% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 55.20 s | 110 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 55.31 s | 198 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 55.51 s | 307 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 55.81 s | 154 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 55.97 s | 132 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 55.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 55.20 s | 57 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 55.26 s | 102 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 55.36 s | 159 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 55.52 s | 80 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 55.60 s | 68 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 55.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Deck fan / card deck as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈0.77 s (1.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Single card | 55.20 s | 79 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 55.28 s | 143 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smaller with d |
| Fan hold / travel | 55.42 s | 222 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes only. |
| Selection | 55.64 s | 111 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back. |
| Resolve | 55.76 s | 95 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Next beat overlap | 55.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Deck fan / card deck

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Deck fan / card deck

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Deck fan / card deck

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Deck fan / card deck

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Deck fan / card deck

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Deck fan / card deck

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Deck fan / card deck

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Deck fan / card deck

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Deck fan / card deck

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Deck fan / card deck

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Deck fan / card deck

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Deck fan / card deck

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Deck fan / card deck

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Deck fan / card deck

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Deck fan / card deck

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Deck fan / card deck

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Deck fan / card deck

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Deck fan / card deck

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Deck fan / card deck

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Deck fan / card deck

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Deck fan / card deck

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Deck fan / card deck

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Deck fan / card deck

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Deck fan / card deck

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Deck fan / card deck

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Deck fan / card deck

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Deck fan / card deck

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Deck fan / card deck

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Deck fan / card deck

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Deck fan / card deck

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Deck fan / card deck

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Deck fan / card deck

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Deck fan / card deck

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Deck fan / card deck

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Deck fan / card deck

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Deck fan / card deck

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Deck fan / card deck

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Deck fan / card deck

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Deck fan / card deck

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Deck fan / card deck

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Deck fan / card deck

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Deck fan / card deck

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Deck fan / card deck

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Deck fan / card deck

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Deck fan / card deck

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Deck fan / card deck

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Deck fan / card deck

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Deck fan / card deck

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Deck fan / card deck

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Deck fan / card deck

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Deck fan / card deck

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Deck fan / card deck

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Deck fan / card deck

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Deck fan / card deck

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Deck fan / card deck

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Deck fan / card deck

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Deck fan / card deck

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Deck fan / card deck

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Deck fan / card deck

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Deck fan / card deck

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Deck fan / card deck

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Deck fan / card deck

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Deck fan / card deck

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Deck fan / card deck

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Deck fan / card deck

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Deck fan / card deck

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Deck fan / card deck

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Deck fan / card deck

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Deck fan / card deck

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Deck fan / card deck

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Deck fan / card deck

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Deck fan / card deck

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Single card | 0 ms | 500 ms | One card readable centre. Abundance needs a starting unit. |
| Multiply | 500 ms | 900 ms | Copies stagger out 100–200 ms, offsetting and rotating into fan/deck. Each copy slightly dimmer/smal |
| Fan hold / travel | 1400 ms | 1400 ms | Fan breathes (rotation ±1° sine) or camera tracks along deck; titles/covers legible at fan extremes  |
| Selection | 2800 ms | 700 ms | Chosen card lifts toward camera (scale 1.08, shadow deepens, rotation →0), others dim/blur/fall back |
| Resolve | 3500 ms | 600 ms | Chosen card becomes UI/demo surface; remaining deck stacks neatly behind or exits past camera. |
| Hold / read | 4100 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power3.out` t→90% | `back.out(1.3)` t→90% | `power2.inOut` t→90% | `expo.out` t→90% | `sine.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 300 ms | 131 ms | 101 ms | 212 ms | 100 ms | 239 ms |
| 600 ms | 263 ms | 202 ms | 425 ms | 200 ms | 477 ms |
| 900 ms | 394 ms | 303 ms | 637 ms | 299 ms | 716 ms |
| 1400 ms | 613 ms | 471 ms | 991 ms | 466 ms | 1114 ms |
| 2400 ms | 1051 ms | 808 ms | 1699 ms | 798 ms | 1909 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `back.out(1.3)` | 6.15% | none | 4.30× | 14% | 34% | small elements only |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power3.out` (peak-velocity factor 4.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 300 ms | 600 ms | 900 ms | 1400 ms | 2400 ms |
| --- | --- | --- | --- | --- | --- |
| 60 px | 200 / 799 | 100 / 400 | 67 / 266 | 43 / 171 | 25 / 100 |
| 140 px | 467 / 1,865 | 233 / 933 | 156 / 622 | 100 / 400 | 58 / 233 |
| 280 px | 933 / 3,731 | 467 / 1,865 | 311 / 1,244 | 200 / 799 | 117 / 466 |
| 480 px | 1,600 / 6,395 | 800 / 3,198 | 533 / 2,132 | 343 / 1,370 | 200 / 799 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 80 ms stagger | 120 ms stagger | 140 ms stagger | 200 ms stagger | 300 ms stagger |
| --- | --- | --- | --- | --- | --- |
| 2 | 80 ms | 120 ms | 140 ms | 200 ms | 300 ms |
| 3 | 160 ms | 240 ms | 280 ms | 400 ms | 600 ms |
| 4 | 240 ms | 360 ms | 420 ms | 600 ms | 900 ms |
| 5 | 320 ms | 480 ms | 560 ms | 800 ms | 1200 ms |
| 6 | 400 ms | 600 ms | 700 ms | 1000 ms | 1500 ms |
| 7 | 480 ms | 720 ms | 840 ms | 1200 ms | 1800 ms |
| 8 | 560 ms | 840 ms | 980 ms | 1400 ms | 2100 ms |
| 9 | 640 ms | 960 ms | 1120 ms | 1600 ms | 2400 ms |
| 10 | 720 ms | 1080 ms | 1260 ms | 1800 ms | 2700 ms |
| 11 | 800 ms | 1200 ms | 1400 ms | 2000 ms | 3000 ms |
| 12 | 880 ms | 1320 ms | 1540 ms | 2200 ms | 3300 ms |
| 13 | 960 ms | 1440 ms | 1680 ms | 2400 ms | 3600 ms |
| 14 | 1040 ms | 1560 ms | 1820 ms | 2600 ms | 3900 ms |
| 15 | 1120 ms | 1680 ms | 1960 ms | 2800 ms | 4200 ms |
| 16 | 1200 ms | 1800 ms | 2100 ms | 3000 ms | 4500 ms |
| 17 | 1280 ms | 1920 ms | 2240 ms | 3200 ms | 4800 ms |
| 18 | 1360 ms | 2040 ms | 2380 ms | 3400 ms | 5100 ms |
| 19 | 1440 ms | 2160 ms | 2520 ms | 3600 ms | 5400 ms |
| 20 | 1520 ms | 2280 ms | 2660 ms | 3800 ms | 5700 ms |
| 21 | 1600 ms | 2400 ms | 2800 ms | 4000 ms | 6000 ms |
| 22 | 1680 ms | 2520 ms | 2940 ms | 4200 ms | 6300 ms |
| 23 | 1760 ms | 2640 ms | 3080 ms | 4400 ms | 6600 ms |
| 24 | 1840 ms | 2760 ms | 3220 ms | 4600 ms | 6900 ms |
| 25 | 1920 ms | 2880 ms | 3360 ms | 4800 ms | 7200 ms |
| 26 | 2000 ms | 3000 ms | 3500 ms | 5000 ms | 7500 ms |
| 27 | 2080 ms | 3120 ms | 3640 ms | 5200 ms | 7800 ms |
| 28 | 2160 ms | 3240 ms | 3780 ms | 5400 ms | 8100 ms |
| 29 | 2240 ms | 3360 ms | 3920 ms | 5600 ms | 8400 ms |
| 30 | 2320 ms | 3480 ms | 4060 ms | 5800 ms | 8700 ms |
| 31 | 2400 ms | 3600 ms | 4200 ms | 6000 ms | 9000 ms |
| 32 | 2480 ms | 3720 ms | 4340 ms | 6200 ms | 9300 ms |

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
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2400 ms | 57.6 (58) | 60.0 (60) | 72.0 (72) | 144.0 (144) |

### C6. Format scaling

Reference Deck fan / card deck: 900 ms / 140 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 900 ms | 140 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 650 ms | 165 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 760 ms | 151 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 720 ms | 157 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 1040 ms | 132 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 900 ms Deck fan / card deck beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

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
| `back.out(1.3)` | 0% | 38% | 65% | 85% | 97% | 104% | 106% | 105% | 103% | 101% | 100% | 6.2% | 14% | 34% | 4.30× |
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
| Single card | 0 ms | none or room tone | — |
| Multiply | 500 ms | none or room tone | — |
| Fan hold / travel | 1400 ms | soft whoosh, peak-aligned | −18 to −12 dBFS peak, short decay |
| Selection | 2800 ms | none or room tone | — |
| Resolve | 3500 ms | none or room tone | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Fan looks messy | Random angles/offsets | Equal angle steps, centre-out stagger, depth gradient. |
| Chosen card unclear | Lift cues inconsistent | Scale+straighten+brighten+shadow together. |
| Deck feels static | No breath/travel during hold | ±1° sine breath or slow camera track. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `08-status-thread.md` · Next: `10-chip-collapse.md` · Index: `README.md`
