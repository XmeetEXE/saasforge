# Asset pack

The binary assets are distributed as a release zip (`saasforge-v1.zip`),
not committed to git. Contents of the pack:

| Folder | Contents |
| --- | --- |
| `assets/backgrounds/` | 36 PNG 1920x1080 dark+light gradient/glow/grid/aurora/ring backgrounds |
| `assets/overlays/` | 33 alpha PNG film grain, light leaks, vignettes, particles, orbs, rings |
| `assets/ui-kit/` | 63 fictional SaaS UI mockups (invented product, no real data) |
| `assets/sfx/` | 60 synthesized WAV SFX in 10 folders (clicks, pops, whooshes, risers, ticks, lands, morphs, typing, success) |
| `assets/fonts/` | 27 OFL TTFs (Inter, Playfair Display, DM Serif, Space Grotesk, Sora, Manrope) + licenses — licenses are in git, font files in the pack |
| `demo/` | 3 MP4 1080p60 demos (kinetic type, morph, cursor proof) + renderer script (script in git) |
| `logo.png` | PNG logo (SVG logo is in git as `logo.svg`) |

All artwork/SFX is procedural/synthesized; fonts are OFL. No copyrighted
assets, videos or SFX are included.

## Rebuild locally

```bash
python3 tools/generate_backgrounds.py   # backgrounds + overlays
python3 tools/generate_assets.py        # UI kit + example frames
bash tools/synth_sfx.sh                 # synthesized SFX pack
```

Fonts: download the OFL families listed in `tools/fonts-palettes.md`
(license texts are kept under `assets/fonts/` in git).
