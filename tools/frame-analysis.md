# Frame analysis method (how the 14-film study was done)
1. Download reference for private study (`tools/reference-download.md`).
2. Extract dense frames 2-6fps; build contact sheets; view every sheet.
3. Native-fps bursts (25/30/60fps) around transitions, entrances, typing.
4. Per-frame motion-energy: mean absolute pixel diff between consecutive
   frames → spike-and-hold profile, cut detection (diff spike), hold lengths.
5. Measure: stagger, entrance settle, exit, morph duration, cursor dwell,
   count-up, holds — report ±1 frame honestly.
6. Loudness only for audio unless you actually listen and log SFX sync.
Script: `tools/motion_energy.py`.
