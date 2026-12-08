# Fonts — OFL typefaces for SaaS motion graphics

27 static TrueType (`.ttf`) files across 6 families, all licensed under the
**SIL Open Font License 1.1** — free for commercial use, embedding and
redistribution with the license file included. Each family folder carries its
own `OFL.txt`; keep it with the fonts if you copy them elsewhere. Total ≈ 3.4 MiB.

Static per-weight TTFs (not variable fonts) so every tool — ffmpeg `drawtext`,
Remotion/HyperFrames, browsers, editors — picks the exact weight you name.

## Families

| Folder | Files | Weights | Role in a film |
|---|---|---|---|
| `inter/` | 5 | Regular 400 · Medium 500 · SemiBold 600 · Bold 700 · ExtraBold 800 | Default SaaS UI/kinetic type. Neutral, legible at small sizes, tabular feel for metrics and dashboards. |
| `manrope/` | 5 | 400 · 500 · 600 · 700 · 800 | Friendlier geometric alternative to Inter; good for consumer/fintech brands. |
| `space-grotesk/` | 4 | 400 · 500 · 600 · 700 | Techy, slightly quirky display sans; dev-tools, AI, infra. Strong headlines, weaker for dense UI. |
| `sora/` | 4 | 400 · 600 · 700 · 800 | Modern geometric display sans; confident headlines and logo lockups. |
| `playfair-display/` | 7 | 400 · 500 · 600 · 700 · 800 + Regular/SemiBold Italic | High-contrast editorial serif; premium/luxury/finance reveals, one italic accent word. |
| `dm-serif-display/` | 2 | Regular 400 + Italic | Soft display serif with only one weight; big emotional headline moments, not body text. |

## Usage guidance

- **One typeface per film** (plus, at most, one serif accent word). Mixing two
  sans families reads as a template, not a brand.
- Sentence case for kinetic type; keyword in the accent colour; weight does
  the emphasis (SemiBold/Bold keywords against Regular/Medium lines), not
  ALL-CAPS and not underline.
- UI mockups should use the product's real typeface if known — these are for
  the film's own captions/headlines, or as a stand-in labelled as such.
- Check the ₹ / $ / € / % glyphs and tabular figures at your render size
  before locking a metrics scene.

### ffmpeg (`drawtext`)

```bash
ffmpeg -i in.mp4 -vf "drawtext=fontfile=assets/fonts/inter/Inter-SemiBold.ttf:\
text='Ship it in a day':fontsize=64:fontcolor=white:x=(w-text_w)/2:y=h*0.8" out.mp4
```

### CSS / HTML (HyperFrames, web renders)

```css
@font-face {
  font-family: "Inter";
  src: url("assets/fonts/inter/Inter-SemiBold.ttf") format("truetype");
  font-weight: 600;
}
.headline { font-family: "Inter", sans-serif; font-weight: 600; }
```

Declare one `@font-face` per weight you actually use, with the matching
`font-weight`, so the browser doesn't synthesise a fake bold.

## Provenance

Downloaded 2026-12-08 from Google Fonts: static TTFs via the Google Fonts
CSS API (`fonts.googleapis.com/css2`, files served from `fonts.gstatic.com`),
license texts from the `google/fonts` GitHub repository
(`raw.githubusercontent.com/google/fonts/main/ofl/<family>/OFL.txt`).
Every file was verified after download (TrueType magic bytes plus internal
family/weight/italic metadata). No family failed to download.
