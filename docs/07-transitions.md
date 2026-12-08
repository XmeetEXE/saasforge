# 07 — Transitions (glitch-free continuity)
## Priority
Morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe
> whip > world-flip cut.
## Continuity rules
Outgoing blurs/shrinks for depth. Incoming starts 100-400ms early. Motion
direction matches across the join. One element stays continuous so the eye
never re-orients. Hard cuts only: dark/light chapter, emotional shock, final
black. Target 0-5 per film.
## Recipes
- Pill → ring → check: morph width/height/radius to circle ~600ms, ring draw
  ~900ms, check draw ~350ms (total ~2300ms with holds).
- Tiles → dots → ring → star: shared node positions, morph radius/scale/
  rotation ~1500ms.
- Shrink-to-card: scale ~0.42, corner radius to ~24, settle ~800ms.
- Sparkle wipe: scale 0→~14 fills frame, swap scene, return to small accent.
- Bloom wipe: radial white bloom expands from final word, swap at full white.
- Zoom-through: transform-origin at button/focal point, scale to fill, swap
  at full coverage.
- Colour wash: 100-200ms accent wash masks a big change.
- Whip: ~270ms with blur peak mid-move; punctuation, not default.
Code: `recipes/transitions.js`.
