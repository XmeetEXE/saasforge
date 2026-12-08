# Performance optimization for motion compositions

Why compositions stutter, render slowly, or drop frames — and the budgets
that keep 60fps honest. Applies to browser-rendered compositions
(HyperFrames/GSAP), Remotion, and editor timelines alike.

## Frame budgets

| fps | Frame budget | Practical target (leave headroom) |
|---|---|---|
| 24 | 41.7 ms | <= 30 ms |
| 30 | 33.3 ms | <= 24 ms |
| 60 | 16.7 ms | <= 12 ms |

In frame-by-frame rendering, exceeding budget costs render time, not dropped
frames — but the same costs decide preview smoothness and render duration.
A 30s film at 60fps is 1800 frames; every extra 10ms/frame is 18s of render.

## The cost hierarchy (cheapest first)

1. **Transforms and opacity** — GPU-composited; animate freely.
2. **Colour/background changes** — paint, usually fine.
3. **Clip-path, masks** — moderate; watch large areas.
4. **Box-shadow animation** — paint per frame; small elements only.
5. **Filter blur / drop-shadow** — the budget killer at large radius/area.
6. **Layout properties** (width/height/top/left) — layout + paint; avoid per-frame.
7. **Backdrop-filter (glass)** — blurs everything beneath, every frame the
   backdrop moves; the most expensive common effect in SaaS films.

## Blur cost, quantified

Blur cost scales with area x radius (separable blur ~ area x radius; naive
~ area x radius^2). Pixel-radii touched per frame:

| Blurred area | r=4 | r=8 | r=16 | r=32 | r=64 |
|---|---|---|---|---|---|
| 480x270 | 1M | 1M | 2M | 4M | 8M |
| 960x540 | 2M | 4M | 8M | 17M | 33M |
| 1280x720 | 4M | 7M | 15M | 29M | 59M |
| 1920x1080 | 8M | 17M | 33M | 66M | 133M |
| 3840x2160 | 33M | 66M | 133M | 265M | 531M |
Rules: cap animated blur radius (8-16px at 1080p reads as plenty for
arrive-blurred type); blur small elements, not full frames; pre-blur static
backgrounds into an image; never stack backdrop-filter over animated blur.
A full-frame 32px blur at 1080p touches ~66M pixel-radii per frame — at
60fps that is ~4B/s before anything else renders.

## Layer count budgets

Every composited layer costs memory (width x height x 4 bytes, x2 for
double-buffering) and compositing time.

| Layer size | 1 layer | 10 layers | 30 layers | 60 layers |
|---|---|---|---|---|
| 320x180 | 0.23 MB | 2.3 MB | 7 MB | 14 MB |
| 640x360 | 0.92 MB | 9.2 MB | 28 MB | 55 MB |
| 960x540 | 2.07 MB | 20.7 MB | 62 MB | 124 MB |
| 1280x720 | 3.69 MB | 36.9 MB | 111 MB | 221 MB |
| 1920x1080 | 8.29 MB | 82.9 MB | 249 MB | 498 MB |
Guidance: keep simultaneously-animated layers in the low dozens; promote
only elements that actually move (`will-change` sparingly — it allocates
the layer permanently); remove/hide off-stage elements with `autoAlpha`
(visibility hidden skips compositing); reuse DOM nodes for grids instead of
creating hundreds of card elements when 30 would read the same.

## Practical optimisations

- **Animate transform/opacity only** in hot paths; convert width/height
  animations to scale, position to x/y.
- **Pre-render static complexity**: grain, gradients, glass panels, and
  diagram backgrounds as images/SVG where they don't move.
- **SVG over canvas** for diagrams/type (crisp, seekable); canvas only for
  particle fields, and cap particle counts (hundreds, not thousands, at 1080p).
- **Fonts**: subset/load only used weights; `document.fonts.ready` before
  render; variable fonts animate weight expensively — avoid per-frame.
- **Images**: size to display size x1.5 max; decode before render; avoid
  huge PNGs where WebP/JPG suffices (UI captures: PNG for crispness, sized).
- **Shadows**: one shadow language; animate shadow only on the protagonist/
  lifted item; static cards get static shadows (painted once).
- **Gradients**: large animated gradients repaint; move a pre-rendered
  gradient layer with transform instead of animating gradient stops.
- **Reduce overdraw**: full-frame translucent overlays stack cost; count
  translucent layers over the busiest region and keep it <= ~4.

## Profiling workflow

1. Preview at target fps; note beats that stutter (usually blur/glass entries).
2. Toggle effects off per beat (blur, backdrop-filter, shadows, grain) to
   find the culprit — binary search, one variable at a time.
3. Check layer count and paint flashing in browser devtools for the
   composition page.
4. Measure render time per beat if the tool reports it; optimise the slowest
   beat, not the average.
5. Re-check visually after optimising: cheaper blur radius or pre-rendered
   glass must still read premium at delivery size, not just in preview.

## Export settings that protect quality per megabyte

| Lever | Setting | Why |
|---|---|---|
| CRF | 17-19 delivery | Flat motion graphics compress well; lower wastes size |
| Preset | slow (master), medium (delivery) | Time-for-size at same quality |
| Pixel format | yuv420p | Universal decode; 10-bit only if pipeline supports it |
| Grain | Add in comp, light | Heavy grain destroys compression; light grain hides banding |
| Banding | Deband/gradfun or slight noise | Dark gradients band first; check dark scenes |
| fps | 60 snappy UI, 30 calm | 60 doubles frames; spend it where motion is fast |
| Audio | AAC 160-192k | Beyond this, inaudible for SFX/voice |

## Render-time planning

| Film seconds | Frames @30 | Frames @60 | Render @16.7ms/fr | Render @50ms/fr |
|---|---|---|---|---|
| 10 | 300 | 600 | 10s at budget | 30s at 50ms/frame |
| 15 | 450 | 900 | 15s at budget | 45s at 50ms/frame |
| 24 | 720 | 1440 | 24s at budget | 72s at 50ms/frame |
| 30 | 900 | 1800 | 30s at budget | 90s at 50ms/frame |
| 45 | 1350 | 2700 | 45s at budget | 135s at 50ms/frame |
| 60 | 1800 | 3600 | 60s at budget | 180s at 50ms/frame |
| 90 | 2700 | 5400 | 90s at budget | 270s at 50ms/frame |


## Appendix A: blur cost tables (pixel-radii per frame, millions)

Separable-blur model: cost ~ area x radius. Compare against your frame budget; full-frame large-radius blur is almost always the culprit.

| Area | Pixels | r2 | r4 | r6 | r8 | r12 | r16 | r24 | r32 | r48 | r64 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 320x180 | 0.06 MP | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 3 | 4 |
| 480x270 | 0.13 MP | 0 | 1 | 1 | 1 | 2 | 2 | 3 | 4 | 6 | 8 |
| 640x360 | 0.23 MP | 0 | 1 | 1 | 2 | 3 | 4 | 6 | 7 | 11 | 15 |
| 854x480 | 0.41 MP | 1 | 2 | 2 | 3 | 5 | 7 | 10 | 13 | 20 | 26 |
| 960x540 | 0.52 MP | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 17 | 25 | 33 |
| 1080x1080 | 1.17 MP | 2 | 5 | 7 | 9 | 14 | 19 | 28 | 37 | 56 | 75 |
| 1080x1350 | 1.46 MP | 3 | 6 | 9 | 12 | 17 | 23 | 35 | 47 | 70 | 93 |
| 1080x1920 | 2.07 MP | 4 | 8 | 12 | 17 | 25 | 33 | 50 | 66 | 100 | 133 |
| 1280x720 | 0.92 MP | 2 | 4 | 6 | 7 | 11 | 15 | 22 | 29 | 44 | 59 |
| 1600x900 | 1.44 MP | 3 | 6 | 9 | 12 | 17 | 23 | 35 | 46 | 69 | 92 |
| 1920x1080 | 2.07 MP | 4 | 8 | 12 | 17 | 25 | 33 | 50 | 66 | 100 | 133 |
| 2560x1440 | 3.69 MP | 7 | 15 | 22 | 29 | 44 | 59 | 88 | 118 | 177 | 236 |
| 3840x2160 | 8.29 MP | 17 | 33 | 50 | 66 | 100 | 133 | 199 | 265 | 398 | 531 |

## Appendix B: layer memory by size and count (MB, RGBA, single buffer)

Double-buffering and mipmaps can double these figures. Hide off-stage layers (visibility) to skip compositing.

| Layer size | x1 | x5 | x10 | x20 | x30 | x50 | x80 | x120 |
|---|---|---|---|---|---|---|---|---|
| 160x90 | 0.1 | 0.3 | 0.6 | 1.2 | 1.7 | 2.9 | 4.6 | 6.9 |
| 320x180 | 0.2 | 1.2 | 2.3 | 4.6 | 6.9 | 11.5 | 18.4 | 27.6 |
| 480x270 | 0.5 | 2.6 | 5.2 | 10.4 | 15.6 | 25.9 | 41.5 | 62.2 |
| 640x360 | 0.9 | 4.6 | 9.2 | 18.4 | 27.6 | 46.1 | 73.7 | 110.6 |
| 960x540 | 2.1 | 10.4 | 20.7 | 41.5 | 62.2 | 103.7 | 165.9 | 248.8 |
| 1280x720 | 3.7 | 18.4 | 36.9 | 73.7 | 110.6 | 184.3 | 294.9 | 442.4 |
| 1920x1080 | 8.3 | 41.5 | 82.9 | 165.9 | 248.8 | 414.7 | 663.6 | 995.3 |
| 1080x1920 | 8.3 | 41.5 | 82.9 | 165.9 | 248.8 | 414.7 | 663.6 | 995.3 |

## Appendix C: overdraw / translucent stack cost (MP/s at 60fps)

| Frame | 1 layer | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| 1280x720 | 55 | 111 | 166 | 221 | 332 | 442 |
| 1920x1080 | 124 | 249 | 373 | 498 | 746 | 995 |
| 1080x1920 | 124 | 249 | 373 | 498 | 746 | 995 |
| 3840x2160 | 498 | 995 | 1493 | 1991 | 2986 | 3981 |
Keep translucent stacks over the busiest region at or below ~4 layers.


## Appendix D: effect budget playbook


### P001 — backdrop-filter glass in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P009 — filter blur on type in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 30fps through the busiest beat;

### P017 — box-shadow animation in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 30fps through the busiest beat;

### P025 — drop-shadow filter in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 30fps through the busiest beat;

### P033 — animated gradient in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 30fps through the busiest beat;

### P041 — film grain overlay in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 30fps through the busiest beat;

### P049 — particle field in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 30fps through the busiest beat;

### P057 — hundreds of DOM cards in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 30fps through the busiest beat;

## Appendix E: combined effect-stack cost scenarios

Estimated relative cost units per frame (transform-only baseline = 1.0 per full-frame layer). Use to rank optimisations, then profile the real composition.

### S001 — transform/opacity layer x1 in 16:9 @ 30fps
Relative cost ~0.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S019 — transform/opacity layer x1 in 720p @ 30fps
Relative cost ~0.2 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S025 — colour state change x1 in 16:9 @ 30fps
Relative cost ~0.8 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S043 — colour state change x1 in 720p @ 30fps
Relative cost ~0.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S049 — clip-path wipe x1 in 16:9 @ 30fps
Relative cost ~1.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S067 — clip-path wipe x1 in 720p @ 30fps
Relative cost ~0.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S073 — box-shadow animated (card) x1 in 16:9 @ 30fps
Relative cost ~2.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S091 — box-shadow animated (card) x1 in 720p @ 30fps
Relative cost ~0.9 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

## Appendix F: particle and DOM-node budgets

| Particles/nodes | Update rate | Guidance |
|---|---|---|
| 50 | 3,000/s updates @60fps | fine |
| 100 | 6,000/s updates @60fps | fine |
| 200 | 12,000/s updates @60fps | fine |
| 400 | 24,000/s updates @60fps | fine |
| 800 | 48,000/s updates @60fps | canvas + cap |
| 1600 | 96,000/s updates @60fps | canvas + cap |
| 3200 | 192,000/s updates @60fps | pre-render / reduce |


## Appendix G: optimisation audit playbook

Effect-by-effect audits across playback contexts.

### 001 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 003 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 005 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 007 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 009 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 011 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 013 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 015 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

## Appendix H: budget planning scenarios

Spending the frame budget where viewers notice it.

### 001 — 24 / type-led film
24fps (41.7ms/frame), type-led film. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 002 — 24 / UI-heavy demo
24fps (41.7ms/frame), UI-heavy demo. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 003 — 24 / diagram film
24fps (41.7ms/frame), diagram film. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 004 — 24 / glass/premium look
24fps (41.7ms/frame), glass/premium look. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 005 — 24 / particle/ambient look
24fps (41.7ms/frame), particle/ambient look. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

## Appendix I: quality-per-megabyte tuning

Export and composition choices that protect perceived quality.

### 001 — CRF selection / dark world
Lever: CRF selection in a dark world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 002 — CRF selection / light world
Lever: CRF selection in a light world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 003 — CRF selection / type-led
Lever: CRF selection in a type-led film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 004 — CRF selection / UI-heavy
Lever: CRF selection in a UI-heavy film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 005 — preset selection / dark world
Lever: preset selection in a dark world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 006 — preset selection / light world
Lever: preset selection in a light world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 007 — preset selection / type-led
Lever: preset selection in a type-led film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 008 — preset selection / UI-heavy
Lever: preset selection in a UI-heavy film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.


> **Deduplicated (v1.1):** 402 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
