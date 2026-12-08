# Render pipeline

From approved composition to delivered files, without surprises. Generic
pipeline for HTML/GSAP (HyperFrames-style), Remotion, or editor-exported
masters — the stages and gates are the same.

## Stages and gates

| Stage | Output | Gate before next stage |
|---|---|---|
| 1. Brief + truth pack | Signed-off brief, supplied assets | Unknowns listed, not invented |
| 2. Beat sheet | Beats, seconds, verbatim text | Seconds sum <= duration ceiling |
| 3. Animatic / rough | Timing-only render | Story retellable from contact sheet |
| 4. Animation | Full motion, placeholder polish | Critic pass: no 0 scores |
| 5. Sound | SFX placed, loudness measured | -14 LUFS, TP <= -1 dBTP, cue list <= beats |
| 6. Master render | ProRes/lossless-ish master | Frame-check beats; watch full speed |
| 7. Delivery encodes | Per-format files from master | Each format recomposed, not cropped |
| 8. Delivery pack | Files + poster + notes | Approval gate: nothing sent/published without explicit OK |

## Master-first rule

Render one high-quality master (ProRes 422/4444 or CRF 12-15 H.264), then
derive every delivery file from it. Never chain delivery encodes. Archive
the master, project source, fonts list, asset licences, and the brief/beat
sheet together — a film you cannot re-render is a film you cannot revise.

## Naming and versioning

```
project/
  brief.md  beat-sheet.md  truth-pack/
  src/            composition source
  assets/         supplied captures, fonts, SFX (with licences)
  renders/
    film_master_v03.mov
    film_16x9_1920x1080_60_v03.mp4
    film_9x16_1080x1920_60_v03.mp4
    film_poster_v03.jpg
  qc/             contact sheets, loudness reports, critic notes
```

Version bumps on any visual change; never overwrite a file someone has
reviewed. `final` is not a version. Include dimensions and fps in delivery
filenames; include nothing client-confidential in filenames that leave your
machine.

## Determinism checks

Render twice from the same source; compare hashes of extracted frames at beat
labels. Differences mean wall-clock/random leakage (see
`hyperframes-gsap-api-notes.md`). Fix determinism before timing reviews —
otherwise every review is of a slightly different film.

## Render settings by purpose

| Purpose | Codec | Quality | fps | Notes |
|---|---|---|---|---|
| Master/archive | ProRes 422 HQ | — | native | Large; the source of all encodes |
| Master (alpha) | ProRes 4444 | — | native | Overlays, compositing |
| Web/social delivery | H.264 high | CRF 17-19 | 30 or 60 | faststart, yuv420p, AAC 160-192k |
| Vertical social | H.264 high | CRF 18-20 | 30 or 60 | Recomposed staging, safe zones |
| Preview/review | H.264 | CRF 22-24, 720p | 30 | Small enough to send anywhere |
| Docs/issue GIF | GIF palette | 15fps, 640w | 15 | Two-pass palette method |
| Web loop | VP9/WebM or H.264 muted | CRF 24 / 20 | 30 | Autoplay-safe: muted, loop, poster |

## Format matrix (recompose, never centre-crop)

| Format | Size | fps | Pixels/frame | Pixel rate | Typical use |
|---|---|---|---|---|---|
| 16:9 | 1920x1080 | 30 | 2.07 MP | 62 MP/s | Website hero, YouTube, presentations |
| 16:9 | 1920x1080 | 60 | 2.07 MP | 124 MP/s | Website hero, YouTube, presentations |
| 9:16 | 1080x1920 | 30 | 2.07 MP | 62 MP/s | Vertical feeds/stories |
| 9:16 | 1080x1920 | 60 | 2.07 MP | 124 MP/s | Vertical feeds/stories |
| 1:1 | 1080x1080 | 30 | 1.17 MP | 35 MP/s | Square feed |
| 1:1 | 1080x1080 | 60 | 1.17 MP | 70 MP/s | Square feed |
| 4:5 | 1080x1350 | 30 | 1.46 MP | 44 MP/s | Portrait feed |
| 4:5 | 1080x1350 | 60 | 1.46 MP | 87 MP/s | Portrait feed |
| 21:9 | 2560x1080 | 30 | 2.76 MP | 83 MP/s | Cinematic banner (rare) |
| 21:9 | 2560x1080 | 60 | 2.76 MP | 166 MP/s | Cinematic banner (rare) |
| 16:9 small | 1280x720 | 30 | 0.92 MP | 28 MP/s | Preview/review |
| 16:9 small | 1280x720 | 60 | 0.92 MP | 55 MP/s | Preview/review |
## Safe zones and staging per format

- **9:16:** keep type and protagonist inside the middle 70% vertically;
  platform UI covers top ~12% and bottom ~20%. Type upper third, UI plane
  lower-centre, travel mostly vertical.
- **1:1 / 4:5:** centre-weighted; shorten travel; enlarge type relative to
  frame; UI planes narrower with taller aspect.
- **16:9:** horizontal travel, type left or centre, UI right or centre-stage.
- Every format gets its own contact sheet and critic pass. A format nobody
  frame-checked is a format nobody approved.

## Queueing, caching, and failure recovery

- Render beats/formats as separate jobs where the tool allows; a failed
  vertical render should not block the master.
- Cache by source hash: if composition + assets + settings are unchanged,
  reuse the render. Timestamp-based caching lies after checkouts/copies.
- On render failure: read the first error, not the last; check fonts/assets
  paths first (missing asset = most common), then memory (large blur/shadow
  stacks), then codec/profile mismatches.
- Keep one known-good render per version. Never delete the last approved
  version to save disk during a revision round.
- Long renders: render a 720p timing preview first, approve timing, then
  commit to the full-res master. Resolution is the last thing to spend on.

## Delivery pack checklist

- [ ] Master archived with source, brief, beat sheet, licences
- [ ] Each format file: correct dimensions/fps, recomposed staging
- [ ] Loudness report per file with audio (-14 LUFS, TP <= -1)
- [ ] Poster/thumbnail frame (final frame or chosen beat)
- [ ] Captions file if voiceover exists (SRT/VTT), verbatim-checked
- [ ] One-line notes: what changed in this version, what is locked
- [ ] Approval gate respected: prepared, not published/sent, until explicit OK


## Appendix A: delivery spec sheets

One sheet per format/codec/purpose combination. Fill the bracketed fields per project; the checks are not optional.

### R001 — 16:9 1920x1080 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R002 — 16:9 1920x1080 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R003 — 16:9 1920x1080 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R004 — 16:9 1920x1080 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R005 — 16:9 1920x1080 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R006 — 16:9 1920x1080 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R007 — 16:9 1920x1080 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R008 — 16:9 1920x1080 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R009 — 16:9 1920x1080 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R010 — 16:9 1920x1080 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R011 — 16:9 1920x1080 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R012 — 16:9 1920x1080 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R013 — 16:9 1920x1080 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R014 — 16:9 1920x1080 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R015 — 16:9 1920x1080 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R016 — 16:9 1920x1080 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R017 — 16:9 1920x1080 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R018 — 16:9 1920x1080 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 16:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R019 — 9:16 1080x1920 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R020 — 9:16 1080x1920 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R021 — 9:16 1080x1920 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R022 — 9:16 1080x1920 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R023 — 9:16 1080x1920 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R024 — 9:16 1080x1920 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R025 — 9:16 1080x1920 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R026 — 9:16 1080x1920 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R027 — 9:16 1080x1920 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R028 — 9:16 1080x1920 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R029 — 9:16 1080x1920 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R030 — 9:16 1080x1920 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R031 — 9:16 1080x1920 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R032 — 9:16 1080x1920 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R033 — 9:16 1080x1920 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R034 — 9:16 1080x1920 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R035 — 9:16 1080x1920 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R036 — 9:16 1080x1920 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 124 MP/s.
- [ ] Staging recomposed for 9:16 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R037 — 1:1 1080x1080 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R038 — 1:1 1080x1080 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R039 — 1:1 1080x1080 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R040 — 1:1 1080x1080 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R041 — 1:1 1080x1080 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R042 — 1:1 1080x1080 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R043 — 1:1 1080x1080 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R044 — 1:1 1080x1080 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R045 — 1:1 1080x1080 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 35 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R046 — 1:1 1080x1080 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R047 — 1:1 1080x1080 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R048 — 1:1 1080x1080 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R049 — 1:1 1080x1080 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R050 — 1:1 1080x1080 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R051 — 1:1 1080x1080 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R052 — 1:1 1080x1080 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R053 — 1:1 1080x1080 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R054 — 1:1 1080x1080 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 70 MP/s.
- [ ] Staging recomposed for 1:1 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R055 — 4:5 1080x1350 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R056 — 4:5 1080x1350 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R057 — 4:5 1080x1350 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R058 — 4:5 1080x1350 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R059 — 4:5 1080x1350 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R060 — 4:5 1080x1350 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R061 — 4:5 1080x1350 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R062 — 4:5 1080x1350 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R063 — 4:5 1080x1350 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 44 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R064 — 4:5 1080x1350 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R065 — 4:5 1080x1350 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R066 — 4:5 1080x1350 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R067 — 4:5 1080x1350 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R068 — 4:5 1080x1350 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R069 — 4:5 1080x1350 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R070 — 4:5 1080x1350 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R071 — 4:5 1080x1350 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R072 — 4:5 1080x1350 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 87 MP/s.
- [ ] Staging recomposed for 4:5 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R073 — 16:9 preview 1280x720 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R074 — 16:9 preview 1280x720 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R075 — 16:9 preview 1280x720 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R076 — 16:9 preview 1280x720 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R077 — 16:9 preview 1280x720 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R078 — 16:9 preview 1280x720 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R079 — 16:9 preview 1280x720 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R080 — 16:9 preview 1280x720 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R081 — 16:9 preview 1280x720 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R082 — 16:9 preview 1280x720 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R083 — 16:9 preview 1280x720 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R084 — 16:9 preview 1280x720 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R085 — 16:9 preview 1280x720 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R086 — 16:9 preview 1280x720 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R087 — 16:9 preview 1280x720 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R088 — 16:9 preview 1280x720 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R089 — 16:9 preview 1280x720 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R090 — 16:9 preview 1280x720 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 16:9 preview (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R091 — 21:9 2560x1080 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R092 — 21:9 2560x1080 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R093 — 21:9 2560x1080 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R094 — 21:9 2560x1080 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R095 — 21:9 2560x1080 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R096 — 21:9 2560x1080 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R097 — 21:9 2560x1080 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R098 — 21:9 2560x1080 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R099 — 21:9 2560x1080 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 83 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R100 — 21:9 2560x1080 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R101 — 21:9 2560x1080 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R102 — 21:9 2560x1080 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R103 — 21:9 2560x1080 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R104 — 21:9 2560x1080 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R105 — 21:9 2560x1080 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R106 — 21:9 2560x1080 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R107 — 21:9 2560x1080 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R108 — 21:9 2560x1080 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 166 MP/s.
- [ ] Staging recomposed for 21:9 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R109 — 4:3 1440x1080 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R110 — 4:3 1440x1080 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R111 — 4:3 1440x1080 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R112 — 4:3 1440x1080 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R113 — 4:3 1440x1080 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R114 — 4:3 1440x1080 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R115 — 4:3 1440x1080 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R116 — 4:3 1440x1080 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R117 — 4:3 1440x1080 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 47 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R118 — 4:3 1440x1080 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R119 — 4:3 1440x1080 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R120 — 4:3 1440x1080 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R121 — 4:3 1440x1080 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R122 — 4:3 1440x1080 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R123 — 4:3 1440x1080 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R124 — 4:3 1440x1080 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R125 — 4:3 1440x1080 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R126 — 4:3 1440x1080 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 93 MP/s.
- [ ] Staging recomposed for 4:3 (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R127 — 9:16 small 720x1280 @ 30fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R128 — 9:16 small 720x1280 @ 30fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R129 — 9:16 small 720x1280 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R130 — 9:16 small 720x1280 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R131 — 9:16 small 720x1280 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R132 — 9:16 small 720x1280 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R133 — 9:16 small 720x1280 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R134 — 9:16 small 720x1280 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R135 — 9:16 small 720x1280 @ 30fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 28 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R136 — 9:16 small 720x1280 @ 60fps / H.264 / delivery
Purpose: final placement file. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R137 — 9:16 small 720x1280 @ 60fps / H.264 / review
Purpose: stakeholder approval copy. Encode: CRF 17-19, high profile, yuv420p, faststart, AAC 192k. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R138 — 9:16 small 720x1280 @ 60fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R139 — 9:16 small 720x1280 @ 60fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R140 — 9:16 small 720x1280 @ 60fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R141 — 9:16 small 720x1280 @ 60fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R142 — 9:16 small 720x1280 @ 60fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R143 — 9:16 small 720x1280 @ 60fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

### R144 — 9:16 small 720x1280 @ 60fps / ProRes 422 HQ / archive
Purpose: long-term master with source. Encode: master/intermediate; PCM audio; large files. Pixel rate: 55 MP/s.
- [ ] Staging recomposed for 9:16 small (not centre-cropped); safe zones respected
- [ ] Beat contact sheet extracted and checked (protagonist, accent count, holds)
- [ ] Loudness measured: -14 LUFS integrated, TP <= -1 dBTP (files with audio)
- [ ] Final frame works as poster/thumbnail; duration within ceiling
- [ ] Filename carries format, dimensions, fps, version; master archived
- [ ] Approval gate: prepared only — not published/sent without explicit OK

## Appendix B: render-time estimates by format

| Format | Size | fps | Frames/30s | @16.7ms/fr | @50ms/fr | @150ms/fr |
|---|---|---|---|---|---|---|
| 16:9 | 1920x1080 | 30 | 900 | 15s | 45s | 135s |
| 16:9 | 1920x1080 | 60 | 1800 | 30s | 90s | 270s |
| 9:16 | 1080x1920 | 30 | 900 | 15s | 45s | 135s |
| 9:16 | 1080x1920 | 60 | 1800 | 30s | 90s | 270s |
| 1:1 | 1080x1080 | 30 | 900 | 15s | 45s | 135s |
| 1:1 | 1080x1080 | 60 | 1800 | 30s | 90s | 270s |
| 4:5 | 1080x1350 | 30 | 900 | 15s | 45s | 135s |
| 4:5 | 1080x1350 | 60 | 1800 | 30s | 90s | 270s |
| 16:9 preview | 1280x720 | 30 | 900 | 15s | 45s | 135s |
| 16:9 preview | 1280x720 | 60 | 1800 | 30s | 90s | 270s |
| 21:9 | 2560x1080 | 30 | 900 | 15s | 45s | 135s |
| 21:9 | 2560x1080 | 60 | 1800 | 30s | 90s | 270s |
| 4:3 | 1440x1080 | 30 | 900 | 15s | 45s | 135s |
| 4:3 | 1440x1080 | 60 | 1800 | 30s | 90s | 270s |
| 9:16 small | 720x1280 | 30 | 900 | 15s | 45s | 135s |
| 9:16 small | 720x1280 | 60 | 1800 | 30s | 90s | 270s |


## Appendix C: QC gate checklists by stage and format

Run the gate for the stage you are leaving; a failed gate blocks the next stage.

### QC001 — beat sheet gate / 16:9 1920x1080 @ 30fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC002 — beat sheet gate / 16:9 1920x1080 @ 60fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC003 — beat sheet gate / 9:16 1080x1920 @ 30fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC004 — beat sheet gate / 9:16 1080x1920 @ 60fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC005 — beat sheet gate / 1:1 1080x1080 @ 30fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC006 — beat sheet gate / 1:1 1080x1080 @ 60fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC007 — beat sheet gate / 4:5 1080x1350 @ 30fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC008 — beat sheet gate / 4:5 1080x1350 @ 60fps
- [ ] seconds sum <= ceiling; verbatim text; hard cuts pre-listed (max 5)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC009 — animatic gate / 16:9 1920x1080 @ 30fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC010 — animatic gate / 16:9 1920x1080 @ 60fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC011 — animatic gate / 9:16 1080x1920 @ 30fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC012 — animatic gate / 9:16 1080x1920 @ 60fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC013 — animatic gate / 1:1 1080x1080 @ 30fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC014 — animatic gate / 1:1 1080x1080 @ 60fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC015 — animatic gate / 4:5 1080x1350 @ 30fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC016 — animatic gate / 4:5 1080x1350 @ 60fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC017 — animation gate / 16:9 1920x1080 @ 30fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC018 — animation gate / 16:9 1920x1080 @ 60fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC019 — animation gate / 9:16 1080x1920 @ 30fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC020 — animation gate / 9:16 1080x1920 @ 60fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC021 — animation gate / 1:1 1080x1080 @ 30fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC022 — animation gate / 1:1 1080x1080 @ 60fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC023 — animation gate / 4:5 1080x1350 @ 30fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC024 — animation gate / 4:5 1080x1350 @ 60fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC025 — sound gate / 16:9 1920x1080 @ 30fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC026 — sound gate / 16:9 1920x1080 @ 60fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC027 — sound gate / 9:16 1080x1920 @ 30fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC028 — sound gate / 9:16 1080x1920 @ 60fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC029 — sound gate / 1:1 1080x1080 @ 30fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC030 — sound gate / 1:1 1080x1080 @ 60fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC031 — sound gate / 4:5 1080x1350 @ 30fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC032 — sound gate / 4:5 1080x1350 @ 60fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC033 — master gate / 16:9 1920x1080 @ 30fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC034 — master gate / 16:9 1920x1080 @ 60fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC035 — master gate / 9:16 1080x1920 @ 30fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC036 — master gate / 9:16 1080x1920 @ 60fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC037 — master gate / 1:1 1080x1080 @ 30fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC038 — master gate / 1:1 1080x1080 @ 60fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC039 — master gate / 4:5 1080x1350 @ 30fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC040 — master gate / 4:5 1080x1350 @ 60fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC041 — delivery gate / 16:9 1920x1080 @ 30fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC042 — delivery gate / 16:9 1920x1080 @ 60fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC043 — delivery gate / 9:16 1080x1920 @ 30fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC044 — delivery gate / 9:16 1080x1920 @ 60fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC045 — delivery gate / 1:1 1080x1080 @ 30fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC046 — delivery gate / 1:1 1080x1080 @ 60fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC047 — delivery gate / 4:5 1080x1350 @ 30fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

### QC048 — delivery gate / 4:5 1080x1350 @ 60fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed
- [ ] Locked beats unchanged; diff list written for this version
- [ ] Approval gate: prepared only, not published/sent without explicit OK

## Appendix D: delivery manifest template

| Filename | Format | Version | Companion files |
|---|---|---|---|
| film_16x9_1920x1080_60_v01.mp4 | 16:9 | v01 | poster + loudness report + notes |
| film_16x9_1920x1080_60_v02.mp4 | 16:9 | v02 | poster + loudness report + notes |
| film_16x9_1920x1080_60_v03.mp4 | 16:9 | v03 | poster + loudness report + notes |
| film_16x9_1920x1080_60_v04.mp4 | 16:9 | v04 | poster + loudness report + notes |
| film_16x9_1920x1080_60_v05.mp4 | 16:9 | v05 | poster + loudness report + notes |
| film_16x9_1920x1080_60_v06.mp4 | 16:9 | v06 | poster + loudness report + notes |
| film_9x16_1080x1920_60_v01.mp4 | 9:16 | v01 | poster + loudness report + notes |
| film_9x16_1080x1920_60_v02.mp4 | 9:16 | v02 | poster + loudness report + notes |
| film_9x16_1080x1920_60_v03.mp4 | 9:16 | v03 | poster + loudness report + notes |
| film_9x16_1080x1920_60_v04.mp4 | 9:16 | v04 | poster + loudness report + notes |
| film_9x16_1080x1920_60_v05.mp4 | 9:16 | v05 | poster + loudness report + notes |
| film_9x16_1080x1920_60_v06.mp4 | 9:16 | v06 | poster + loudness report + notes |
| film_1x1_1080x1080_60_v01.mp4 | 1:1 | v01 | poster + loudness report + notes |
| film_1x1_1080x1080_60_v02.mp4 | 1:1 | v02 | poster + loudness report + notes |
| film_1x1_1080x1080_60_v03.mp4 | 1:1 | v03 | poster + loudness report + notes |
| film_1x1_1080x1080_60_v04.mp4 | 1:1 | v04 | poster + loudness report + notes |
| film_1x1_1080x1080_60_v05.mp4 | 1:1 | v05 | poster + loudness report + notes |
| film_1x1_1080x1080_60_v06.mp4 | 1:1 | v06 | poster + loudness report + notes |
| film_4x5_1080x1350_60_v01.mp4 | 4:5 | v01 | poster + loudness report + notes |
| film_4x5_1080x1350_60_v02.mp4 | 4:5 | v02 | poster + loudness report + notes |
| film_4x5_1080x1350_60_v03.mp4 | 4:5 | v03 | poster + loudness report + notes |
| film_4x5_1080x1350_60_v04.mp4 | 4:5 | v04 | poster + loudness report + notes |
| film_4x5_1080x1350_60_v05.mp4 | 4:5 | v05 | poster + loudness report + notes |
| film_4x5_1080x1350_60_v06.mp4 | 4:5 | v06 | poster + loudness report + notes |


## Appendix E: failure-recovery playbook

Stage-by-stage recovery that protects approved work.

### 001 — brief/truth pack / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: brief/truth pack. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 002 — brief/truth pack / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: brief/truth pack. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 003 — brief/truth pack / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: brief/truth pack. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 004 — brief/truth pack / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: brief/truth pack. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 005 — brief/truth pack / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: brief/truth pack. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 006 — brief/truth pack / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: brief/truth pack. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 007 — beat sheet / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: beat sheet. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 008 — beat sheet / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: beat sheet. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 009 — beat sheet / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: beat sheet. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 010 — beat sheet / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: beat sheet. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 011 — beat sheet / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: beat sheet. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 012 — beat sheet / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: beat sheet. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 013 — animatic / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: animatic. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 014 — animatic / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: animatic. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 015 — animatic / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: animatic. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 016 — animatic / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: animatic. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 017 — animatic / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: animatic. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 018 — animatic / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: animatic. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 019 — animation / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: animation. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 020 — animation / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: animation. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 021 — animation / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: animation. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 022 — animation / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: animation. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 023 — animation / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: animation. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 024 — animation / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: animation. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 025 — sound / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: sound. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 026 — sound / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: sound. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 027 — sound / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: sound. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 028 — sound / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: sound. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 029 — sound / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: sound. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 030 — sound / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: sound. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 031 — master render / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: master render. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 032 — master render / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: master render. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 033 — master render / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: master render. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 034 — master render / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: master render. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 035 — master render / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: master render. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 036 — master render / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: master render. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 037 — delivery encode / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: delivery encode. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 038 — delivery encode / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: delivery encode. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 039 — delivery encode / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: delivery encode. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 040 — delivery encode / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: delivery encode. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 041 — delivery encode / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: delivery encode. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 042 — delivery encode / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: delivery encode. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 043 — handover / ('missing asset/font', 'check paths and licences first; placeholder labelled, never invented')
Stage: handover. Symptom: missing asset/font. Recovery: check paths and licences first; placeholder labelled, never invented. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 044 — handover / ('render OOM / crash', 'reduce blur/backdrop stacks, split beats, lower preview res')
Stage: handover. Symptom: render OOM / crash. Recovery: reduce blur/backdrop stacks, split beats, lower preview res. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 045 — handover / ('determinism mismatch', 'hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline')
Stage: handover. Symptom: determinism mismatch. Recovery: hunt Date/random/CSS animation leakage; seeded PRNG, pure timeline. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 046 — handover / ('loudness fail', 'two-pass loudnorm from measured values; verify ebur128')
Stage: handover. Symptom: loudness fail. Recovery: two-pass loudnorm from measured values; verify ebur128. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 047 — handover / ('format rejected', 'dimensions/fps/codec vs placement spec; recompose, re-encode from master')
Stage: handover. Symptom: format rejected. Recovery: dimensions/fps/codec vs placement spec; recompose, re-encode from master. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.

### 048 — handover / ('approval confusion', 'written gate: who approves, what version, locked beats')
Stage: handover. Symptom: approval confusion. Recovery: written gate: who approves, what version, locked beats. Protect the last approved version (never overwrite reviewed files), log the failure and fix in qc/ notes, and re-run the stage gate checklist before proceeding. Nothing publishes or sends during recovery without explicit approval — urgency does not waive the gate.


## Appendix F: archive and handover manifests

What to keep so any film can be revised months later.

### 001 — master + source / 1 year
Archive level: master + source, retention: 1 year. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 002 — master + source / 2 years
Archive level: master + source, retention: 2 years. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 003 — master + source / duration of agreement
Archive level: master + source, retention: duration of agreement. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 004 — master + source / indefinite (priced)
Archive level: master + source, retention: indefinite (priced). Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 005 — master only / 1 year
Archive level: master only, retention: 1 year. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 006 — master only / 2 years
Archive level: master only, retention: 2 years. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 007 — master only / duration of agreement
Archive level: master only, retention: duration of agreement. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 008 — master only / indefinite (priced)
Archive level: master only, retention: indefinite (priced). Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 009 — source + assets / 1 year
Archive level: source + assets, retention: 1 year. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 010 — source + assets / 2 years
Archive level: source + assets, retention: 2 years. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 011 — source + assets / duration of agreement
Archive level: source + assets, retention: duration of agreement. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 012 — source + assets / indefinite (priced)
Archive level: source + assets, retention: indefinite (priced). Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 013 — full project archive / 1 year
Archive level: full project archive, retention: 1 year. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 014 — full project archive / 2 years
Archive level: full project archive, retention: 2 years. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 015 — full project archive / duration of agreement
Archive level: full project archive, retention: duration of agreement. Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.

### 016 — full project archive / indefinite (priced)
Archive level: full project archive, retention: indefinite (priced). Manifest: brief, beat sheet, truth pack, composition source, supplied assets with licences, fonts list, SFX cue list, master render, delivery files, poster, captions, loudness reports, contact sheets, critic notes, version log. State retention and retrieval terms in the agreement. Handover is prepared files plus notes — publishing remains a separate, explicitly approved act.


## Appendix G: versioning and review logistics

Versions people can actually review, approve, and roll back.

### 001 — internal review / contact sheet
Round: internal review, artefact: contact sheet. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 002 — internal review / 720p preview
Round: internal review, artefact: 720p preview. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 003 — internal review / full-res file
Round: internal review, artefact: full-res file. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 004 — internal review / master
Round: internal review, artefact: master. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 005 — stakeholder review / contact sheet
Round: stakeholder review, artefact: contact sheet. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 006 — stakeholder review / 720p preview
Round: stakeholder review, artefact: 720p preview. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 007 — stakeholder review / full-res file
Round: stakeholder review, artefact: full-res file. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 008 — stakeholder review / master
Round: stakeholder review, artefact: master. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 009 — final approval / contact sheet
Round: final approval, artefact: contact sheet. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 010 — final approval / 720p preview
Round: final approval, artefact: 720p preview. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 011 — final approval / full-res file
Round: final approval, artefact: full-res file. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 012 — final approval / master
Round: final approval, artefact: master. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 013 — post-delivery revision / contact sheet
Round: post-delivery revision, artefact: contact sheet. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 014 — post-delivery revision / 720p preview
Round: post-delivery revision, artefact: 720p preview. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 015 — post-delivery revision / full-res file
Round: post-delivery revision, artefact: full-res file. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 016 — post-delivery revision / master
Round: post-delivery revision, artefact: master. Filenames carry format, dimensions, fps, and version; reviewed files are never overwritten; each version ships with a diff list and locked-beat list. Approval is recorded in writing against a specific version. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.
