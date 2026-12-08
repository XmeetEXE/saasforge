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

### P002 — backdrop-filter glass in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P003 — backdrop-filter glass in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P004 — backdrop-filter glass in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P005 — backdrop-filter glass in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P006 — backdrop-filter glass in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P007 — backdrop-filter glass in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P008 — backdrop-filter glass in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: pre-render glass panel; animate transform only. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P009 — filter blur on type in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P010 — filter blur on type in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P011 — filter blur on type in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P012 — filter blur on type in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P013 — filter blur on type in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P014 — filter blur on type in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P015 — filter blur on type in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P016 — filter blur on type in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: cap 8-16px at 1080p; shorten duration; blur words not frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P017 — box-shadow animation in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P018 — box-shadow animation in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P019 — box-shadow animation in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P020 — box-shadow animation in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P021 — box-shadow animation in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P022 — box-shadow animation in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P023 — box-shadow animation in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P024 — box-shadow animation in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: static shadow + transform lift illusion. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P025 — drop-shadow filter in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P026 — drop-shadow filter in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P027 — drop-shadow filter in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P028 — drop-shadow filter in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P029 — drop-shadow filter in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P030 — drop-shadow filter in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P031 — drop-shadow filter in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P032 — drop-shadow filter in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: box-shadow on rectangular cards; reserve for protagonist. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P033 — animated gradient in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P034 — animated gradient in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P035 — animated gradient in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P036 — animated gradient in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P037 — animated gradient in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P038 — animated gradient in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P039 — animated gradient in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P040 — animated gradient in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: pre-render gradient, move layer with transform. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P041 — film grain overlay in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P042 — film grain overlay in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P043 — film grain overlay in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P044 — film grain overlay in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P045 — film grain overlay in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P046 — film grain overlay in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P047 — film grain overlay in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P048 — film grain overlay in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: static grain image at low opacity, or light noise in encode. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P049 — particle field in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P050 — particle field in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P051 — particle field in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P052 — particle field in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P053 — particle field in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P054 — particle field in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P055 — particle field in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P056 — particle field in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: cap count, canvas, pause during holds. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P057 — hundreds of DOM cards in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P058 — hundreds of DOM cards in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P059 — hundreds of DOM cards in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P060 — hundreds of DOM cards in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P061 — hundreds of DOM cards in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P062 — hundreds of DOM cards in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P063 — hundreds of DOM cards in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P064 — hundreds of DOM cards in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: reuse nodes; show 24-36, imply volume with scale-out. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P065 — variable font weight animation in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P066 — variable font weight animation in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P067 — variable font weight animation in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P068 — variable font weight animation in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P069 — variable font weight animation in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P070 — variable font weight animation in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P071 — variable font weight animation in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P072 — variable font weight animation in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: two static weights crossfaded, or fixed weight. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P073 — SVG filter turbulence in 16:9 (1920x1080) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P074 — SVG filter turbulence in 16:9 (1920x1080) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P075 — SVG filter turbulence in 9:16 (1080x1920) @ 30fps
Frame budget 33.3ms; pixel rate 62 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P076 — SVG filter turbulence in 9:16 (1080x1920) @ 60fps
Frame budget 16.7ms; pixel rate 124 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P077 — SVG filter turbulence in 1:1 (1080x1080) @ 30fps
Frame budget 33.3ms; pixel rate 35 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P078 — SVG filter turbulence in 1:1 (1080x1080) @ 60fps
Frame budget 16.7ms; pixel rate 70 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P079 — SVG filter turbulence in 4:5 (1080x1350) @ 30fps
Frame budget 33.3ms; pixel rate 44 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 30fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).

### P080 — SVG filter turbulence in 4:5 (1080x1350) @ 60fps
Frame budget 16.7ms; pixel rate 87 MP/s before effects.
Fix first: pre-render texture; never animate turbulence per frame. Verify: preview at 60fps through the busiest beat;
toggle the effect off to confirm it was the culprit; re-check premium read
at delivery size after optimising (cheaper must not look cheaper).


## Appendix E: combined effect-stack cost scenarios

Estimated relative cost units per frame (transform-only baseline = 1.0 per full-frame layer). Use to rank optimisations, then profile the real composition.

### S001 — transform/opacity layer x1 in 16:9 @ 30fps
Relative cost ~0.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S002 — transform/opacity layer x4 in 16:9 @ 30fps
Relative cost ~2.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S003 — transform/opacity layer x12 in 16:9 @ 30fps
Relative cost ~6.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S004 — transform/opacity layer x1 in 16:9 @ 60fps
Relative cost ~1.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S005 — transform/opacity layer x4 in 16:9 @ 60fps
Relative cost ~4.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S006 — transform/opacity layer x12 in 16:9 @ 60fps
Relative cost ~12.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S007 — transform/opacity layer x1 in 9:16 @ 30fps
Relative cost ~0.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S008 — transform/opacity layer x4 in 9:16 @ 30fps
Relative cost ~2.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S009 — transform/opacity layer x12 in 9:16 @ 30fps
Relative cost ~6.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S010 — transform/opacity layer x1 in 9:16 @ 60fps
Relative cost ~1.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S011 — transform/opacity layer x4 in 9:16 @ 60fps
Relative cost ~4.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S012 — transform/opacity layer x12 in 9:16 @ 60fps
Relative cost ~12.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S013 — transform/opacity layer x1 in 1:1 @ 30fps
Relative cost ~0.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S014 — transform/opacity layer x4 in 1:1 @ 30fps
Relative cost ~1.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S015 — transform/opacity layer x12 in 1:1 @ 30fps
Relative cost ~3.4 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S016 — transform/opacity layer x1 in 1:1 @ 60fps
Relative cost ~0.6 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S017 — transform/opacity layer x4 in 1:1 @ 60fps
Relative cost ~2.2 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S018 — transform/opacity layer x12 in 1:1 @ 60fps
Relative cost ~6.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S019 — transform/opacity layer x1 in 720p @ 30fps
Relative cost ~0.2 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S020 — transform/opacity layer x4 in 720p @ 30fps
Relative cost ~0.9 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S021 — transform/opacity layer x12 in 720p @ 30fps
Relative cost ~2.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S022 — transform/opacity layer x1 in 720p @ 60fps
Relative cost ~0.4 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S023 — transform/opacity layer x4 in 720p @ 60fps
Relative cost ~1.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S024 — transform/opacity layer x12 in 720p @ 60fps
Relative cost ~5.3 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S025 — colour state change x1 in 16:9 @ 30fps
Relative cost ~0.8 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S026 — colour state change x4 in 16:9 @ 30fps
Relative cost ~3.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S027 — colour state change x12 in 16:9 @ 30fps
Relative cost ~9.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S028 — colour state change x1 in 16:9 @ 60fps
Relative cost ~1.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S029 — colour state change x4 in 16:9 @ 60fps
Relative cost ~6.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S030 — colour state change x12 in 16:9 @ 60fps
Relative cost ~18.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S031 — colour state change x1 in 9:16 @ 30fps
Relative cost ~0.8 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S032 — colour state change x4 in 9:16 @ 30fps
Relative cost ~3.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S033 — colour state change x12 in 9:16 @ 30fps
Relative cost ~9.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S034 — colour state change x1 in 9:16 @ 60fps
Relative cost ~1.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S035 — colour state change x4 in 9:16 @ 60fps
Relative cost ~6.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S036 — colour state change x12 in 9:16 @ 60fps
Relative cost ~18.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S037 — colour state change x1 in 1:1 @ 30fps
Relative cost ~0.4 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S038 — colour state change x4 in 1:1 @ 30fps
Relative cost ~1.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S039 — colour state change x12 in 1:1 @ 30fps
Relative cost ~5.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S040 — colour state change x1 in 1:1 @ 60fps
Relative cost ~0.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S041 — colour state change x4 in 1:1 @ 60fps
Relative cost ~3.4 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S042 — colour state change x12 in 1:1 @ 60fps
Relative cost ~10.1 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S043 — colour state change x1 in 720p @ 30fps
Relative cost ~0.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S044 — colour state change x4 in 720p @ 30fps
Relative cost ~1.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S045 — colour state change x12 in 720p @ 30fps
Relative cost ~4.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S046 — colour state change x1 in 720p @ 60fps
Relative cost ~0.7 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S047 — colour state change x4 in 720p @ 60fps
Relative cost ~2.7 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S048 — colour state change x12 in 720p @ 60fps
Relative cost ~8.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S049 — clip-path wipe x1 in 16:9 @ 30fps
Relative cost ~1.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S050 — clip-path wipe x4 in 16:9 @ 30fps
Relative cost ~6.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S051 — clip-path wipe x12 in 16:9 @ 30fps
Relative cost ~18.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S052 — clip-path wipe x1 in 16:9 @ 60fps
Relative cost ~3.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S053 — clip-path wipe x4 in 16:9 @ 60fps
Relative cost ~12.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S054 — clip-path wipe x12 in 16:9 @ 60fps
Relative cost ~36.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S055 — clip-path wipe x1 in 9:16 @ 30fps
Relative cost ~1.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S056 — clip-path wipe x4 in 9:16 @ 30fps
Relative cost ~6.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S057 — clip-path wipe x12 in 9:16 @ 30fps
Relative cost ~18.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S058 — clip-path wipe x1 in 9:16 @ 60fps
Relative cost ~3.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S059 — clip-path wipe x4 in 9:16 @ 60fps
Relative cost ~12.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S060 — clip-path wipe x12 in 9:16 @ 60fps
Relative cost ~36.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S061 — clip-path wipe x1 in 1:1 @ 30fps
Relative cost ~0.8 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S062 — clip-path wipe x4 in 1:1 @ 30fps
Relative cost ~3.4 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S063 — clip-path wipe x12 in 1:1 @ 30fps
Relative cost ~10.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S064 — clip-path wipe x1 in 1:1 @ 60fps
Relative cost ~1.7 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S065 — clip-path wipe x4 in 1:1 @ 60fps
Relative cost ~6.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S066 — clip-path wipe x12 in 1:1 @ 60fps
Relative cost ~20.2 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S067 — clip-path wipe x1 in 720p @ 30fps
Relative cost ~0.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S068 — clip-path wipe x4 in 720p @ 30fps
Relative cost ~2.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S069 — clip-path wipe x12 in 720p @ 30fps
Relative cost ~8.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S070 — clip-path wipe x1 in 720p @ 60fps
Relative cost ~1.3 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S071 — clip-path wipe x4 in 720p @ 60fps
Relative cost ~5.3 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S072 — clip-path wipe x12 in 720p @ 60fps
Relative cost ~16.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S073 — box-shadow animated (card) x1 in 16:9 @ 30fps
Relative cost ~2.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S074 — box-shadow animated (card) x4 in 16:9 @ 30fps
Relative cost ~8.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S075 — box-shadow animated (card) x12 in 16:9 @ 30fps
Relative cost ~24.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S076 — box-shadow animated (card) x1 in 16:9 @ 60fps
Relative cost ~4.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S077 — box-shadow animated (card) x4 in 16:9 @ 60fps
Relative cost ~16.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S078 — box-shadow animated (card) x12 in 16:9 @ 60fps
Relative cost ~48.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S079 — box-shadow animated (card) x1 in 9:16 @ 30fps
Relative cost ~2.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S080 — box-shadow animated (card) x4 in 9:16 @ 30fps
Relative cost ~8.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S081 — box-shadow animated (card) x12 in 9:16 @ 30fps
Relative cost ~24.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S082 — box-shadow animated (card) x1 in 9:16 @ 60fps
Relative cost ~4.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S083 — box-shadow animated (card) x4 in 9:16 @ 60fps
Relative cost ~16.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S084 — box-shadow animated (card) x12 in 9:16 @ 60fps
Relative cost ~48.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S085 — box-shadow animated (card) x1 in 1:1 @ 30fps
Relative cost ~1.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S086 — box-shadow animated (card) x4 in 1:1 @ 30fps
Relative cost ~4.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S087 — box-shadow animated (card) x12 in 1:1 @ 30fps
Relative cost ~13.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S088 — box-shadow animated (card) x1 in 1:1 @ 60fps
Relative cost ~2.2 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S089 — box-shadow animated (card) x4 in 1:1 @ 60fps
Relative cost ~9.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S090 — box-shadow animated (card) x12 in 1:1 @ 60fps
Relative cost ~27.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S091 — box-shadow animated (card) x1 in 720p @ 30fps
Relative cost ~0.9 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S092 — box-shadow animated (card) x4 in 720p @ 30fps
Relative cost ~3.6 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S093 — box-shadow animated (card) x12 in 720p @ 30fps
Relative cost ~10.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S094 — box-shadow animated (card) x1 in 720p @ 60fps
Relative cost ~1.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S095 — box-shadow animated (card) x4 in 720p @ 60fps
Relative cost ~7.1 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S096 — box-shadow animated (card) x12 in 720p @ 60fps
Relative cost ~21.3 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S097 — blur r=8 (card) x1 in 16:9 @ 30fps
Relative cost ~3.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S098 — blur r=8 (card) x4 in 16:9 @ 30fps
Relative cost ~12.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S099 — blur r=8 (card) x12 in 16:9 @ 30fps
Relative cost ~36.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S100 — blur r=8 (card) x1 in 16:9 @ 60fps
Relative cost ~6.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S101 — blur r=8 (card) x4 in 16:9 @ 60fps
Relative cost ~24.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S102 — blur r=8 (card) x12 in 16:9 @ 60fps
Relative cost ~72.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S103 — blur r=8 (card) x1 in 9:16 @ 30fps
Relative cost ~3.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S104 — blur r=8 (card) x4 in 9:16 @ 30fps
Relative cost ~12.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S105 — blur r=8 (card) x12 in 9:16 @ 30fps
Relative cost ~36.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S106 — blur r=8 (card) x1 in 9:16 @ 60fps
Relative cost ~6.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S107 — blur r=8 (card) x4 in 9:16 @ 60fps
Relative cost ~24.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S108 — blur r=8 (card) x12 in 9:16 @ 60fps
Relative cost ~72.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S109 — blur r=8 (card) x1 in 1:1 @ 30fps
Relative cost ~1.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S110 — blur r=8 (card) x4 in 1:1 @ 30fps
Relative cost ~6.8 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S111 — blur r=8 (card) x12 in 1:1 @ 30fps
Relative cost ~20.2 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S112 — blur r=8 (card) x1 in 1:1 @ 60fps
Relative cost ~3.4 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S113 — blur r=8 (card) x4 in 1:1 @ 60fps
Relative cost ~13.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S114 — blur r=8 (card) x12 in 1:1 @ 60fps
Relative cost ~40.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S115 — blur r=8 (card) x1 in 720p @ 30fps
Relative cost ~1.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S116 — blur r=8 (card) x4 in 720p @ 30fps
Relative cost ~5.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S117 — blur r=8 (card) x12 in 720p @ 30fps
Relative cost ~16.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S118 — blur r=8 (card) x1 in 720p @ 60fps
Relative cost ~2.7 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S119 — blur r=8 (card) x4 in 720p @ 60fps
Relative cost ~10.7 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S120 — blur r=8 (card) x12 in 720p @ 60fps
Relative cost ~32.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S121 — blur r=16 (half frame) x1 in 16:9 @ 30fps
Relative cost ~7.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S122 — blur r=16 (half frame) x4 in 16:9 @ 30fps
Relative cost ~28.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S123 — blur r=16 (half frame) x12 in 16:9 @ 30fps
Relative cost ~84.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S124 — blur r=16 (half frame) x1 in 16:9 @ 60fps
Relative cost ~14.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S125 — blur r=16 (half frame) x4 in 16:9 @ 60fps
Relative cost ~56.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S126 — blur r=16 (half frame) x12 in 16:9 @ 60fps
Relative cost ~168.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S127 — blur r=16 (half frame) x1 in 9:16 @ 30fps
Relative cost ~7.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S128 — blur r=16 (half frame) x4 in 9:16 @ 30fps
Relative cost ~28.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S129 — blur r=16 (half frame) x12 in 9:16 @ 30fps
Relative cost ~84.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S130 — blur r=16 (half frame) x1 in 9:16 @ 60fps
Relative cost ~14.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S131 — blur r=16 (half frame) x4 in 9:16 @ 60fps
Relative cost ~56.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S132 — blur r=16 (half frame) x12 in 9:16 @ 60fps
Relative cost ~168.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S133 — blur r=16 (half frame) x1 in 1:1 @ 30fps
Relative cost ~3.9 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S134 — blur r=16 (half frame) x4 in 1:1 @ 30fps
Relative cost ~15.8 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S135 — blur r=16 (half frame) x12 in 1:1 @ 30fps
Relative cost ~47.2 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S136 — blur r=16 (half frame) x1 in 1:1 @ 60fps
Relative cost ~7.9 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S137 — blur r=16 (half frame) x4 in 1:1 @ 60fps
Relative cost ~31.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S138 — blur r=16 (half frame) x12 in 1:1 @ 60fps
Relative cost ~94.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S139 — blur r=16 (half frame) x1 in 720p @ 30fps
Relative cost ~3.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S140 — blur r=16 (half frame) x4 in 720p @ 30fps
Relative cost ~12.4 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S141 — blur r=16 (half frame) x12 in 720p @ 30fps
Relative cost ~37.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S142 — blur r=16 (half frame) x1 in 720p @ 60fps
Relative cost ~6.2 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S143 — blur r=16 (half frame) x4 in 720p @ 60fps
Relative cost ~24.9 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S144 — blur r=16 (half frame) x12 in 720p @ 60fps
Relative cost ~74.7 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S145 — backdrop-filter glass (card) x1 in 16:9 @ 30fps
Relative cost ~9.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S146 — backdrop-filter glass (card) x4 in 16:9 @ 30fps
Relative cost ~36.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S147 — backdrop-filter glass (card) x12 in 16:9 @ 30fps
Relative cost ~108.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S148 — backdrop-filter glass (card) x1 in 16:9 @ 60fps
Relative cost ~18.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S149 — backdrop-filter glass (card) x4 in 16:9 @ 60fps
Relative cost ~72.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S150 — backdrop-filter glass (card) x12 in 16:9 @ 60fps
Relative cost ~216.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S151 — backdrop-filter glass (card) x1 in 9:16 @ 30fps
Relative cost ~9.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S152 — backdrop-filter glass (card) x4 in 9:16 @ 30fps
Relative cost ~36.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S153 — backdrop-filter glass (card) x12 in 9:16 @ 30fps
Relative cost ~108.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S154 — backdrop-filter glass (card) x1 in 9:16 @ 60fps
Relative cost ~18.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S155 — backdrop-filter glass (card) x4 in 9:16 @ 60fps
Relative cost ~72.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S156 — backdrop-filter glass (card) x12 in 9:16 @ 60fps
Relative cost ~216.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S157 — backdrop-filter glass (card) x1 in 1:1 @ 30fps
Relative cost ~5.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S158 — backdrop-filter glass (card) x4 in 1:1 @ 30fps
Relative cost ~20.2 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S159 — backdrop-filter glass (card) x12 in 1:1 @ 30fps
Relative cost ~60.8 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S160 — backdrop-filter glass (card) x1 in 1:1 @ 60fps
Relative cost ~10.1 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S161 — backdrop-filter glass (card) x4 in 1:1 @ 60fps
Relative cost ~40.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S162 — backdrop-filter glass (card) x12 in 1:1 @ 60fps
Relative cost ~121.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S163 — backdrop-filter glass (card) x1 in 720p @ 30fps
Relative cost ~4.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S164 — backdrop-filter glass (card) x4 in 720p @ 30fps
Relative cost ~16.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S165 — backdrop-filter glass (card) x12 in 720p @ 30fps
Relative cost ~48.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S166 — backdrop-filter glass (card) x1 in 720p @ 60fps
Relative cost ~8.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S167 — backdrop-filter glass (card) x4 in 720p @ 60fps
Relative cost ~32.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S168 — backdrop-filter glass (card) x12 in 720p @ 60fps
Relative cost ~96.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S169 — full-frame blur r=32 x1 in 16:9 @ 30fps
Relative cost ~20.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S170 — full-frame blur r=32 x4 in 16:9 @ 30fps
Relative cost ~80.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S171 — full-frame blur r=32 x12 in 16:9 @ 30fps
Relative cost ~240.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S172 — full-frame blur r=32 x1 in 16:9 @ 60fps
Relative cost ~40.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S173 — full-frame blur r=32 x4 in 16:9 @ 60fps
Relative cost ~160.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S174 — full-frame blur r=32 x12 in 16:9 @ 60fps
Relative cost ~480.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S175 — full-frame blur r=32 x1 in 9:16 @ 30fps
Relative cost ~20.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S176 — full-frame blur r=32 x4 in 9:16 @ 30fps
Relative cost ~80.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S177 — full-frame blur r=32 x12 in 9:16 @ 30fps
Relative cost ~240.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S178 — full-frame blur r=32 x1 in 9:16 @ 60fps
Relative cost ~40.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S179 — full-frame blur r=32 x4 in 9:16 @ 60fps
Relative cost ~160.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S180 — full-frame blur r=32 x12 in 9:16 @ 60fps
Relative cost ~480.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S181 — full-frame blur r=32 x1 in 1:1 @ 30fps
Relative cost ~11.2 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S182 — full-frame blur r=32 x4 in 1:1 @ 30fps
Relative cost ~45.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S183 — full-frame blur r=32 x12 in 1:1 @ 30fps
Relative cost ~135.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S184 — full-frame blur r=32 x1 in 1:1 @ 60fps
Relative cost ~22.5 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S185 — full-frame blur r=32 x4 in 1:1 @ 60fps
Relative cost ~90.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S186 — full-frame blur r=32 x12 in 1:1 @ 60fps
Relative cost ~270.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S187 — full-frame blur r=32 x1 in 720p @ 30fps
Relative cost ~8.9 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S188 — full-frame blur r=32 x4 in 720p @ 30fps
Relative cost ~35.6 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S189 — full-frame blur r=32 x12 in 720p @ 30fps
Relative cost ~106.7 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S190 — full-frame blur r=32 x1 in 720p @ 60fps
Relative cost ~17.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S191 — full-frame blur r=32 x4 in 720p @ 60fps
Relative cost ~71.1 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S192 — full-frame blur r=32 x12 in 720p @ 60fps
Relative cost ~213.3 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S193 — grain overlay x1 in 16:9 @ 30fps
Relative cost ~2.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S194 — grain overlay x4 in 16:9 @ 30fps
Relative cost ~10.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S195 — grain overlay x12 in 16:9 @ 30fps
Relative cost ~30.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S196 — grain overlay x1 in 16:9 @ 60fps
Relative cost ~5.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S197 — grain overlay x4 in 16:9 @ 60fps
Relative cost ~20.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S198 — grain overlay x12 in 16:9 @ 60fps
Relative cost ~60.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S199 — grain overlay x1 in 9:16 @ 30fps
Relative cost ~2.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S200 — grain overlay x4 in 9:16 @ 30fps
Relative cost ~10.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S201 — grain overlay x12 in 9:16 @ 30fps
Relative cost ~30.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S202 — grain overlay x1 in 9:16 @ 60fps
Relative cost ~5.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S203 — grain overlay x4 in 9:16 @ 60fps
Relative cost ~20.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S204 — grain overlay x12 in 9:16 @ 60fps
Relative cost ~60.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S205 — grain overlay x1 in 1:1 @ 30fps
Relative cost ~1.4 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S206 — grain overlay x4 in 1:1 @ 30fps
Relative cost ~5.6 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S207 — grain overlay x12 in 1:1 @ 30fps
Relative cost ~16.9 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S208 — grain overlay x1 in 1:1 @ 60fps
Relative cost ~2.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S209 — grain overlay x4 in 1:1 @ 60fps
Relative cost ~11.2 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S210 — grain overlay x12 in 1:1 @ 60fps
Relative cost ~33.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S211 — grain overlay x1 in 720p @ 30fps
Relative cost ~1.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S212 — grain overlay x4 in 720p @ 30fps
Relative cost ~4.4 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S213 — grain overlay x12 in 720p @ 30fps
Relative cost ~13.3 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S214 — grain overlay x1 in 720p @ 60fps
Relative cost ~2.2 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S215 — grain overlay x4 in 720p @ 60fps
Relative cost ~8.9 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S216 — grain overlay x12 in 720p @ 60fps
Relative cost ~26.7 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S217 — animated gradient (full frame) x1 in 16:9 @ 30fps
Relative cost ~4.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S218 — animated gradient (full frame) x4 in 16:9 @ 30fps
Relative cost ~18.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S219 — animated gradient (full frame) x12 in 16:9 @ 30fps
Relative cost ~54.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S220 — animated gradient (full frame) x1 in 16:9 @ 60fps
Relative cost ~9.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S221 — animated gradient (full frame) x4 in 16:9 @ 60fps
Relative cost ~36.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S222 — animated gradient (full frame) x12 in 16:9 @ 60fps
Relative cost ~108.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S223 — animated gradient (full frame) x1 in 9:16 @ 30fps
Relative cost ~4.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S224 — animated gradient (full frame) x4 in 9:16 @ 30fps
Relative cost ~18.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S225 — animated gradient (full frame) x12 in 9:16 @ 30fps
Relative cost ~54.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S226 — animated gradient (full frame) x1 in 9:16 @ 60fps
Relative cost ~9.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S227 — animated gradient (full frame) x4 in 9:16 @ 60fps
Relative cost ~36.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S228 — animated gradient (full frame) x12 in 9:16 @ 60fps
Relative cost ~108.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S229 — animated gradient (full frame) x1 in 1:1 @ 30fps
Relative cost ~2.5 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S230 — animated gradient (full frame) x4 in 1:1 @ 30fps
Relative cost ~10.1 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S231 — animated gradient (full frame) x12 in 1:1 @ 30fps
Relative cost ~30.4 units/frame-equivalent; frame budget 33.3ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S232 — animated gradient (full frame) x1 in 1:1 @ 60fps
Relative cost ~5.1 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S233 — animated gradient (full frame) x4 in 1:1 @ 60fps
Relative cost ~20.2 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S234 — animated gradient (full frame) x12 in 1:1 @ 60fps
Relative cost ~60.8 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S235 — animated gradient (full frame) x1 in 720p @ 30fps
Relative cost ~2.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S236 — animated gradient (full frame) x4 in 720p @ 30fps
Relative cost ~8.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S237 — animated gradient (full frame) x12 in 720p @ 30fps
Relative cost ~24.0 units/frame-equivalent; frame budget 33.3ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S238 — animated gradient (full frame) x1 in 720p @ 60fps
Relative cost ~4.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: comfortable.
First lever: none needed.
Verify at delivery size; cheaper must not look cheaper.

### S239 — animated gradient (full frame) x4 in 720p @ 60fps
Relative cost ~16.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: profile the busiest beat.
First lever: pre-render or cap radius/area; animate transform instead.
Verify at delivery size; cheaper must not look cheaper.

### S240 — animated gradient (full frame) x12 in 720p @ 60fps
Relative cost ~48.0 units/frame-equivalent; frame budget 16.7ms.
Verdict: optimise before adding anything else.
First lever: pre-render or cap radius/area; animate transform instead.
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

### 002 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 003 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 004 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 005 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 006 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 007 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 008 — ('backdrop-filter glass', 'pre-render panel, transform only') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit backdrop-filter glass: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render panel, transform only. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 009 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 010 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 011 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 012 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 013 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 014 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 015 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 016 — ('full-frame blur', 'cap radius/area, pre-blur background image') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit full-frame blur: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap radius/area, pre-blur background image. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 017 — ('animated shadows', 'static shadow + transform lift') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 018 — ('animated shadows', 'static shadow + transform lift') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 019 — ('animated shadows', 'static shadow + transform lift') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 020 — ('animated shadows', 'static shadow + transform lift') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 021 — ('animated shadows', 'static shadow + transform lift') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 022 — ('animated shadows', 'static shadow + transform lift') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 023 — ('animated shadows', 'static shadow + transform lift') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 024 — ('animated shadows', 'static shadow + transform lift') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit animated shadows: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static shadow + transform lift. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 025 — ('particle field', 'cap count, canvas, pause in holds') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 026 — ('particle field', 'cap count, canvas, pause in holds') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 027 — ('particle field', 'cap count, canvas, pause in holds') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 028 — ('particle field', 'cap count, canvas, pause in holds') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 029 — ('particle field', 'cap count, canvas, pause in holds') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 030 — ('particle field', 'cap count, canvas, pause in holds') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 031 — ('particle field', 'cap count, canvas, pause in holds') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 032 — ('particle field', 'cap count, canvas, pause in holds') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit particle field: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: cap count, canvas, pause in holds. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 033 — ('DOM card grid', 'reuse nodes, imply volume') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 034 — ('DOM card grid', 'reuse nodes, imply volume') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 035 — ('DOM card grid', 'reuse nodes, imply volume') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 036 — ('DOM card grid', 'reuse nodes, imply volume') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 037 — ('DOM card grid', 'reuse nodes, imply volume') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 038 — ('DOM card grid', 'reuse nodes, imply volume') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 039 — ('DOM card grid', 'reuse nodes, imply volume') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 040 — ('DOM card grid', 'reuse nodes, imply volume') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit DOM card grid: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: reuse nodes, imply volume. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 041 — ('animated gradient', 'pre-render, move layer') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 042 — ('animated gradient', 'pre-render, move layer') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 043 — ('animated gradient', 'pre-render, move layer') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 044 — ('animated gradient', 'pre-render, move layer') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 045 — ('animated gradient', 'pre-render, move layer') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 046 — ('animated gradient', 'pre-render, move layer') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 047 — ('animated gradient', 'pre-render, move layer') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 048 — ('animated gradient', 'pre-render, move layer') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit animated gradient: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render, move layer. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 049 — ('grain overlay', 'static low-opacity grain or encode noise') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 050 — ('grain overlay', 'static low-opacity grain or encode noise') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 051 — ('grain overlay', 'static low-opacity grain or encode noise') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 052 — ('grain overlay', 'static low-opacity grain or encode noise') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 053 — ('grain overlay', 'static low-opacity grain or encode noise') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 054 — ('grain overlay', 'static low-opacity grain or encode noise') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 055 — ('grain overlay', 'static low-opacity grain or encode noise') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 056 — ('grain overlay', 'static low-opacity grain or encode noise') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit grain overlay: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: static low-opacity grain or encode noise. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 057 — ('variable-font animation', 'fixed weight or crossfade') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 058 — ('variable-font animation', 'fixed weight or crossfade') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 059 — ('variable-font animation', 'fixed weight or crossfade') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 060 — ('variable-font animation', 'fixed weight or crossfade') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 061 — ('variable-font animation', 'fixed weight or crossfade') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 062 — ('variable-font animation', 'fixed weight or crossfade') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 063 — ('variable-font animation', 'fixed weight or crossfade') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 064 — ('variable-font animation', 'fixed weight or crossfade') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit variable-font animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: fixed weight or crossfade. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 065 — ('SVG turbulence', 'pre-render texture') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 066 — ('SVG turbulence', 'pre-render texture') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 067 — ('SVG turbulence', 'pre-render texture') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 068 — ('SVG turbulence', 'pre-render texture') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 069 — ('SVG turbulence', 'pre-render texture') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 070 — ('SVG turbulence', 'pre-render texture') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 071 — ('SVG turbulence', 'pre-render texture') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 072 — ('SVG turbulence', 'pre-render texture') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit SVG turbulence: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: pre-render texture. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 073 — ('layout animation', 'convert to transform/scale') / ('preview laptop', 'interactive fps matters') / 30
Context: preview laptop (interactive fps matters), 30fps, frame budget 33.3ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 074 — ('layout animation', 'convert to transform/scale') / ('preview laptop', 'interactive fps matters') / 60
Context: preview laptop (interactive fps matters), 60fps, frame budget 16.7ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 075 — ('layout animation', 'convert to transform/scale') / ('render worker', 'ms/frame = render time') / 30
Context: render worker (ms/frame = render time), 30fps, frame budget 33.3ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 076 — ('layout animation', 'convert to transform/scale') / ('render worker', 'ms/frame = render time') / 60
Context: render worker (ms/frame = render time), 60fps, frame budget 16.7ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 077 — ('layout animation', 'convert to transform/scale') / ('low-end phone playback', 'decode + compositing budget') / 30
Context: low-end phone playback (decode + compositing budget), 30fps, frame budget 33.3ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 078 — ('layout animation', 'convert to transform/scale') / ('low-end phone playback', 'decode + compositing budget') / 60
Context: low-end phone playback (decode + compositing budget), 60fps, frame budget 16.7ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 079 — ('layout animation', 'convert to transform/scale') / ('event screen player', 'codec/profile compatibility') / 30
Context: event screen player (codec/profile compatibility), 30fps, frame budget 33.3ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.

### 080 — ('layout animation', 'convert to transform/scale') / ('event screen player', 'codec/profile compatibility') / 60
Context: event screen player (codec/profile compatibility), 60fps, frame budget 16.7ms. Audit layout animation: toggle it off on the busiest beat and measure the delta; if it is the culprit, apply: convert to transform/scale. Re-check the premium read at delivery size — optimisation that looks cheaper is a regression. Record before/after ms-per-frame in qc notes.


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

### 006 — 30 / type-led film
30fps (33.3ms/frame), type-led film. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 007 — 30 / UI-heavy demo
30fps (33.3ms/frame), UI-heavy demo. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 008 — 30 / diagram film
30fps (33.3ms/frame), diagram film. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 009 — 30 / glass/premium look
30fps (33.3ms/frame), glass/premium look. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 010 — 30 / particle/ambient look
30fps (33.3ms/frame), particle/ambient look. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 011 — 60 / type-led film
60fps (16.7ms/frame), type-led film. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 012 — 60 / UI-heavy demo
60fps (16.7ms/frame), UI-heavy demo. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 013 — 60 / diagram film
60fps (16.7ms/frame), diagram film. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 014 — 60 / glass/premium look
60fps (16.7ms/frame), glass/premium look. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.

### 015 — 60 / particle/ambient look
60fps (16.7ms/frame), particle/ambient look. Allocate budget: protagonist motion and type first, UI planes second, atmosphere last. Cap animated blur, pre-render static complexity, keep translucent stacks <= ~4 over the busiest region, animate transform/opacity in hot paths. Profile the busiest beat, optimise the slowest effect, and re-check premium read at delivery size after every optimisation.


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

### 009 — grain strategy / dark world
Lever: grain strategy in a dark world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 010 — grain strategy / light world
Lever: grain strategy in a light world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 011 — grain strategy / type-led
Lever: grain strategy in a type-led film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 012 — grain strategy / UI-heavy
Lever: grain strategy in a UI-heavy film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 013 — gradient banding / dark world
Lever: gradient banding in a dark world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 014 — gradient banding / light world
Lever: gradient banding in a light world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 015 — gradient banding / type-led
Lever: gradient banding in a type-led film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 016 — gradient banding / UI-heavy
Lever: gradient banding in a UI-heavy film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 017 — fps choice / dark world
Lever: fps choice in a dark world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 018 — fps choice / light world
Lever: fps choice in a light world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 019 — fps choice / type-led
Lever: fps choice in a type-led film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 020 — fps choice / UI-heavy
Lever: fps choice in a UI-heavy film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 021 — audio bitrate / dark world
Lever: audio bitrate in a dark world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 022 — audio bitrate / light world
Lever: audio bitrate in a light world film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 023 — audio bitrate / type-led
Lever: audio bitrate in a type-led film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 024 — audio bitrate / UI-heavy
Lever: audio bitrate in a UI-heavy film. Test on the hardest 5 seconds (darkest gradient, fastest motion, densest UI), compare frame grabs and file size, then apply to the full encode from the master. Flat motion graphics compress well; grain and blur are the size drivers. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.
