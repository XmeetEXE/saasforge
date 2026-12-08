# 08 — Camera, depth, overlays
## Camera
Calm camera, energetic objects. Slow push, pull, pan, orbit, tracking. Dive
toward click target; pull back to reveal system/result. Giant cropped type
pan is the cheapest camera move. Whip = punctuation only. Micro-drift 1-2%
during holds.
## UI planes (3D)
Perspective ~1200px. Enter rotationY -15..-35deg, rotationX 8-18deg; correct
toward front during camera push. Cards lift toward camera in 100-200ms
stagger. Exit past camera with controlled blur. Keep UI readable.
## Depth layers
Background glow/rings/ghost type/grid → UI → callouts/cursor → foreground
icons. Parallax starting values 0.85 / 1 / 1.15. Blurred background UI gives
depth without full 3D.
## Overlays and callouts
Emerge from the element they annotate (shared origin), never screen edge
alone. Callout outline draw ~500ms. Floating pills/cards: soft tinted shadow
or glow, gentle bob ±6px sine. Leader lines + scan dots connect image → data.
