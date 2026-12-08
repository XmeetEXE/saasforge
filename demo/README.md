# Demo films — Nimbus (fictional)

Three short technique demos for this playbook, built around **Nimbus**, a
fictional file-organisation product. No real product, customer, metric, or
personal data appears in any frame; all UI and copy are illustrative.

**Specs (all three):** 1920×1080 · 60 fps · H.264 (High profile, yuv420p,
CRF 17, faststart) · AAC 48 kHz synthesized SFX, sparse by design,
loudnorm-finished (≈ −16 LUFS integrated, true peak ≤ −1.3 dBTP) ·
one accent colour (violet `#8B7CFF`), green reserved for success ·
Inter typeface, sentence case · subtle animated grain/dither over a dark
gradient world. Each film carries a small annotation track (title top-left,
technique caption bottom-left) so it can be watched as a lesson, not just
an ad.

## 01 — Kinetic type (`01-kinetic-type.mp4`, 8 s)

Kinetic type *is* the caption: claim first, proof line after.

| Time | Technique |
|---|---|
| 0.45–2.7 s | Word stagger, 180 ms apart; each word arrives blurred + accent-tinted and settles sharp ("Scattered files **slow** you down.") |
| 2.75–3.9 s | Blur-swap transition — the old line blurs/fades out as the new line resolves in the same position; no hard cut |
| 3.9–5.5 s | Sentence case throughout, exactly one accent keyword (**Nimbus**) |
| 5.55–8.0 s | Second blur-swap into a two-line spike-and-hold payoff ("Less searching. / More **shipping.**"), then a gentle dim — no fade-only exit |

SFX: whoosh on each blur-swap, pop on the payoff line, soft sub "land" at the end.

## 02 — Morph transitions (`02-morph-transition.mp4`, 9 s)

Chaos → order shown, not said; one protagonist object carries continuity.

| Time | Technique |
|---|---|
| 0.25–1.9 s | Chaos state: eight scattered file chips drift in one world |
| 1.9–3.6 s | Chips collapse (ease-in-out, shrinking) into a single protagonist dot |
| 3.7–5.4 s | Dot morphs into a status pill ("Organising…") — state change, not a cut |
| 5.45–7.3 s | Pill → ring (arc draws) → check; green appears only for success |
| 7.35–9.0 s | Check resolves into the Nimbus logo lockup + tagline; longest hold in the film |

SFX: whoosh on the collapse, pop as the dot lands, chime on the check,
sub land under the lockup.

## 03 — Cursor + UI proof (`03-cursor-ui-proof.mp4`, 9 s)

Every claim gets immediate visual proof as a UI state.

| Time | Technique |
|---|---|
| 0.3–2.6 s | UI plane enters (scale/rise) under a slow camera push-in; cursor travels on a cubic-bezier path, never a straight line |
| 2.6–4.2 s | Dwell (~0.5 s) before the click; click ripple + press squash; the file row selects — a visible state change, labelled "Selected" |
| 4.2–5.6 s | Second bezier move to the Share button, dwell again |
| 5.6–7.9 s | Claim → proof: button morphs to green "Link copied ✓" and a toast confirms "Anyone with the link can view"; proof state holds |
| 7.9–9.0 s | UI yields to the Nimbus lockup; hold to end |

SFX: whoosh on UI entry, click + tick on selection, click + chime on the
copied link, sub land under the lockup.

## Rebuilding

Rendered with PIL frames piped to ffmpeg (no browser/HyperFrames needed):

```bash
python3 render_demos.py all   # or 1 | 2 | 3
```

`render_demos.py` contains the full timeline, easing, and the SFX synth
(sine/noise events mixed in NumPy — no sampled or licensed audio). It reads
Inter from `../assets/fonts/inter/`; point `FONTDIR` at any
Inter install to rebuild elsewhere.
