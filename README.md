# SAASFORGE v1

![SAASFORGE logo](logo.png)

**Chaos to order, shown not said.** A production-ready SaaS motion graphics skill that teaches any AI agent or human editor to make professional product films: one protagonist object, one accent colour, kinetic type as caption, morph instead of cut, proof as UI state, spike-and-hold rhythm, quiet lockup.

A production-ready skill that teaches any AI agent (or human editor) to make
professional SaaS explainer, launch, and product-demo films: chaos → order,
shown not said.

Built from a frame-by-frame, millisecond-level study of 14 professional SaaS
films (see `examples/14-film-analysis.md`) plus an expanded production
playbook. Every timing number here was measured, not guessed (±1 frame).

## Who this is for
- **AI agents** asked to edit a SaaS/product video (HyperFrames, GSAP, Remotion, After Effects).
- **Human motion designers** who want the grammar, timing specs, and recipes.
- **Founders/marketers** briefing an editor or an AI.

## Quickstart — AI agent
1. Read `AGENTS.md` (or `CLAUDE.md`), then `SKILL.md` end to end.
2. Fill `templates/brief.md` from the user's request. Mark unknowns; never invent features, metrics, logos, or UI states.
3. Build the promise-to-proof map (`templates/promise-to-proof.md`).
4. Write a beat sheet (`templates/beat-sheet.md`) using the pacing in `docs/04-story-pacing.md`.
5. Animate with the millisecond specs in `docs/05-timing-easing-ms-specs.md` and code in `recipes/`.
6. Sound: sparse premium SFX only (`docs/10-sound-design.md`, `tools/sfx-synthesis.md`).
7. Run `templates/qc-checklist.md` frame by frame. Fix generic scenes; do not polish a scene that should be removed.
8. Export ~-14 LUFS, true peak <= -1 dBTP. Never publish/upload without explicit approval.

## Quickstart — human
Read `SKILL.md`, skim `examples/14-film-analysis.md` for the patterns, then
use `docs/` as reference while storyboarding. `examples/fictional-film-breakdown.md`
shows one complete film planned beat by beat.

## The seven laws
1. One protagonist object narrates the film.
2. One accent colour; everything else semantic.
3. One complete user story beats a feature catalogue.
4. Proof follows claim immediately, as a UI state.
5. Morph before cut (0-5 hard cuts per film).
6. Spike-and-hold rhythm; exits faster than entrances.
7. Restraint wins. If removing an effect makes it clearer, remove it.

## Structure map
| Path | What |
|---|---|
| `SKILL.md` | Main playbook (start here) |
| `AGENTS.md` / `CLAUDE.md` | Instant instructions for AI agents |
| `docs/01-15` | Deep chapters: laws, brief, colour, pacing, ms timing, grammar, transitions, camera, type, sound, UI truth, workflow, QC, formats, patterns |
| `docs/storytelling-frameworks.md` etc. | Frameworks, troubleshooting, decision trees, per-phase checklists, A-Z glossary, FAQ |
| `examples/` | 14-film analysis, beat sheet, promise-to-proof, fictional film breakdown |
| `examples/film-breakdowns/` | Expanded frame-by-frame breakdown per film (14; beat ms timelines, techniques, colour, camera, type, transitions, steals; reference links only) |
| `examples/case-studies/` | 3 fictional product films end-to-end (brief → beat sheet → scenes → QC) |
| `tools/` | HyperFrames+GSAP setup, ffmpeg, frame analysis, reference download, SFX synthesis |
| `recipes/` | Copy-paste GSAP snippets for every scene recipe |
| `templates/` | Brief, beat sheet, promise-to-proof, QC, AI prompt, project structure |
| `materials/` | Legal premium-materials guide + generated starter assets (CSS/SVG) |

## Honest limits
Timing measured ±1 frame; easing names are equivalents inferred from spacing
and blur. Audio in references was loudness-measured only. Colours were read
from compressed frames. 3D hero assets (glass phones, mascots, ribbons) need
real 3D or good fakes; CSS/GSAP gets close, not identical.

## License
MIT — see `LICENSE`. Reference videos are linked, not included; rights stay
with their owners. Learn the patterns, do not copy assets.
