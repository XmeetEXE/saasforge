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

### R003 — 16:9 1920x1080 @ 30fps / H.265/HEVC / delivery
Purpose: final placement file. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 62 MP/s.

### R004 — 16:9 1920x1080 @ 30fps / H.265/HEVC / review
Purpose: stakeholder approval copy. Encode: CRF 20, hvc1 tag, yuv420p, AAC 160k; verify player support. Pixel rate: 62 MP/s.

### R005 — 16:9 1920x1080 @ 30fps / VP9/WebM / delivery
Purpose: final placement file. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 62 MP/s.

### R006 — 16:9 1920x1080 @ 30fps / VP9/WebM / review
Purpose: stakeholder approval copy. Encode: CRF 24, b:v 0, row-mt 1, Opus 128k; alpha variant yuva420p. Pixel rate: 62 MP/s.

### R007 — 16:9 1920x1080 @ 30fps / ProRes 422 HQ / delivery
Purpose: final placement file. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.

### R008 — 16:9 1920x1080 @ 30fps / ProRes 422 HQ / review
Purpose: stakeholder approval copy. Encode: master/intermediate; PCM audio; large files. Pixel rate: 62 MP/s.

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

### QC009 — animatic gate / 16:9 1920x1080 @ 30fps
- [ ] story retellable from contact sheet; holds readable; protagonist continuous
- [ ] Contact sheet extracted for this format and reviewed

### QC017 — animation gate / 16:9 1920x1080 @ 30fps
- [ ] entrances 350-800ms; exits 50-250ms; one accent; morph transitions; no bounce type
- [ ] Contact sheet extracted for this format and reviewed

### QC025 — sound gate / 16:9 1920x1080 @ 30fps
- [ ] SFX peaks/clicks/landings/logo only; -14 LUFS; TP <= -1 dBTP; no unlicensed music
- [ ] Contact sheet extracted for this format and reviewed

### QC033 — master gate / 16:9 1920x1080 @ 30fps
- [ ] frame-checked beats; full-speed watch; determinism verified (two renders match)
- [ ] Contact sheet extracted for this format and reviewed

### QC041 — delivery gate / 16:9 1920x1080 @ 30fps
- [ ] recomposed staging; safe zones; poster frame; filenames carry format/fps/version
- [ ] Contact sheet extracted for this format and reviewed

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


> **Deduplicated (v1.1):** 234 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
