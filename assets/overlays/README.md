# Overlays

Transparent PNG overlays for finishing SaaS motion graphics. All procedural
(PIL/numpy), no external material.

## Families & suggested use

| Family | Size | Blend / opacity | Use |
|---|---|---|---|
| `film-grain-*` | 1920×1080 | Normal or Overlay, 35–70% | Kill banding, add filmic texture. Animate by swapping 2–3 grain files per second or offsetting position a few px/frame. `light` for dark scenes, `dark` for light scenes, `heavy` for gritty beats only. |
| `light-leak-*` | 1920×1080 | Screen / Add, 40–80% | Warm/cool atmosphere at scene opens and transitions; fade in/out over 8–16 frames. |
| `vignette-*` | 1920×1080 | Normal, 60–100% | Seat the UI in the centre; `strong` for title cards, `soft` for product scenes, `light-edges` on light worlds, `indigo-tint` for brand-coloured falloff. |
| `glow-orb-*` | 1024×1024 | Screen / Add, 50–90% | Place behind logos, cursors, key UI; scale freely, pulse slowly (scale 100↔108%). One accent colour per film. |
| `rings-*` | 1024×1024 | Screen (dark) / Normal (light), 40–80% | Orbit diagrams, logo resolves, radar/pulse moments; rotate `rings-cyan-dashed` slowly. |
| `particles-*` | 1920×1080 | Screen / Add, 40–85% | Ambient depth. Drift upward 10–30px over a scene. `bokeh` = soft foreground blur layer; `dense-starfield` for dark hero shots. |
| `glass-sheen-*` | 1920×1080 | Screen, 50–90% | Sweep across glass cards by animating position diagonally. |
| `grid-overlay-*` / `dot-grid-overlay-*` | 1920×1080 | Screen, 30–60% | Add technical texture over any plain world without swapping the background. |

## Rules of thumb

- Stack order: background → glow orbs / particles → UI → sheen → light leak →
  vignette → grain (grain always last, above everything).
- Never stack two heavy effects at full opacity; grain + vignette is the
  default finish, everything else is a moment.
- Match the overlay accent to the background accent in the filename.

## Inventory

- `dot-grid-overlay-white-fade.png` — 1920×1080 RGBA, 0.03 MB
- `film-grain-dark-coarse.png` — 1920×1080 RGBA, 1.18 MB
- `film-grain-dark-fine.png` — 1920×1080 RGBA, 1.36 MB
- `film-grain-heavy.png` — 1920×1080 RGBA, 1.54 MB
- `film-grain-light-coarse.png` — 1920×1080 RGBA, 1.18 MB
- `film-grain-light-fine.png` — 1920×1080 RGBA, 1.68 MB
- `film-grain-neutral-mid.png` — 1920×1080 RGBA, 1.50 MB
- `glass-sheen-diagonal.png` — 1920×1080 RGBA, 0.11 MB
- `glass-sheen-narrow.png` — 1920×1080 RGBA, 0.08 MB
- `glow-orb-blue.png` — 1024×1024 RGBA, 0.12 MB
- `glow-orb-cyan.png` — 1024×1024 RGBA, 0.11 MB
- `glow-orb-green.png` — 1024×1024 RGBA, 0.12 MB
- `glow-orb-indigo.png` — 1024×1024 RGBA, 0.11 MB
- `glow-orb-orange.png` — 1024×1024 RGBA, 0.11 MB
- `glow-orb-violet.png` — 1024×1024 RGBA, 0.12 MB
- `grid-overlay-white-fade.png` — 1920×1080 RGBA, 0.03 MB
- `light-leak-cyan-bottom.png` — 1920×1080 RGBA, 0.21 MB
- `light-leak-orange-right-edge.png` — 1920×1080 RGBA, 0.19 MB
- `light-leak-violet-corner.png` — 1920×1080 RGBA, 0.16 MB
- `light-leak-warm-top-left.png` — 1920×1080 RGBA, 0.15 MB
- `particles-cyan-bokeh.png` — 1920×1080 RGBA, 0.43 MB
- `particles-dense-starfield.png` — 1920×1080 RGBA, 0.04 MB
- `particles-indigo-dust.png` — 1920×1080 RGBA, 0.03 MB
- `particles-warm-sparks.png` — 1920×1080 RGBA, 0.02 MB
- `particles-white-dust-sparse.png` — 1920×1080 RGBA, 0.02 MB
- `rings-cyan-dashed.png` — 1024×1024 RGBA, 0.08 MB
- `rings-indigo-concentric.png` — 1024×1024 RGBA, 0.09 MB
- `rings-orange-concentric.png` — 1024×1024 RGBA, 0.09 MB
- `rings-white-concentric.png` — 1024×1024 RGBA, 0.09 MB
- `vignette-indigo-tint.png` — 1920×1080 RGBA, 0.11 MB
- `vignette-light-edges.png` — 1920×1080 RGBA, 0.08 MB
- `vignette-soft-dark.png` — 1920×1080 RGBA, 0.09 MB
- `vignette-strong-dark.png` — 1920×1080 RGBA, 0.14 MB
