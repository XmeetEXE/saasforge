# SAASFORGE v1

<p align="center">
  <img src="logo.svg" alt="SAASFORGE logo" width="180" />
</p>

<h1 align="center">SAASFORGE</h1>

<p align="center">
  <strong>Chaos to order. Shown, not said.</strong><br />
  A production-minded motion-design system for SaaS films, product launches, and UI-led explainers.
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-1.0-fb7a18?style=flat-square" />
  <img alt="License" src="https://img.shields.io/badge/license-MIT-ffc42b?style=flat-square" />
  <img alt="Research" src="https://img.shields.io/badge/research-14%20films-222222?style=flat-square" />
  <img alt="Focus" src="https://img.shields.io/badge/focus-motion%20%2B%20storytelling-222222?style=flat-square" />
</p>

---

## What is SAASFORGE?

SAASFORGE is a creative and technical playbook that helps AI agents and human motion designers produce **premium, product-first SaaS videos**.

It turns vague directions like "make it feel premium" or "show how our product saves time" into a repeatable production process: a clear story, deliberate visual grammar, frame-aware motion timing, believable interface demonstrations, purposeful sound, and a strict quality-control pass.

This is **not a video editor or a one-click template pack**. It is the system behind the decisions that make a product film feel intentional instead of looking like a collection of effects.

**The central idea:** make the viewer feel the problem, watch the product change the situation, and see the promise proven on screen.

## What you can make

- SaaS explainers and product overview films
- Product launches and feature announcements
- UI walkthroughs and workflow demonstrations
- Short-form product promos and social cuts
- Brand-led motion identities and product teasers
- Storyboards, beat sheets, animation plans, and production briefs

Designed to guide work across tools and workflows such as **HyperFrames, GSAP, Remotion, and After Effects**. Implementation depends on the project and the available environment.

## The SAASFORGE visual laws

These are constraints, not optional decoration.

| Law | What it means |
|---|---|
| **One protagonist** | One object, cursor, dot, file, or pill carries continuity through the film. |
| **One accent** | A controlled accent colour creates identity. Other colours communicate meaning. |
| **One complete story** | Show one user journey from problem to outcome instead of listing every feature. |
| **Proof follows claim** | Every important promise is followed by a visible product or UI state. |
| **Morph before cut** | Prefer shared-element continuity and transformations over disconnected transitions. |
| **Spike and hold** | Motion creates energy, then gives the viewer time to understand. |
| **Restraint wins** | Remove effects that compete with comprehension or product truth. |

The decision order is simple:

**Comprehension → product truth → continuity → timing and readability → brand → novelty → decoration.**

## Quick start

### For an AI agent

Start with the repository's operating instructions. Do not jump straight into animation.

1. Read [AGENTS.md](AGENTS.md) and [SKILL.md](SKILL.md).
2. Read the measured timing reference in [docs/05-timing-easing-ms-specs.md](docs/05-timing-easing-ms-specs.md).
3. Study [examples/14-film-analysis.md](examples/14-film-analysis.md) to understand the visual patterns behind the system.
4. Complete [templates/brief.md](templates/brief.md). Mark missing information as unknown.
5. Build the promise-to-proof map using [templates/promise-to-proof.md](templates/promise-to-proof.md).
6. Write the beat sheet using [templates/beat-sheet.md](templates/beat-sheet.md).
7. Choose implementation recipes from [recipes/](recipes/) and the relevant chapters in [docs/](docs/).
8. Run the quality checks in [templates/qc-checklist.md](templates/qc-checklist.md).
9. Prepare the export and request approval before publishing or sending anything.

### For a human motion designer

Read [SKILL.md](SKILL.md), review the 14-film research, then use the templates to plan a real project. Treat the timing values as measured starting points, not universal laws. Adjust for frame rate, scale, readability, and the actual footage or interface.

## The production pipeline

\`\`\`text
Brief
  ↓
Promise → proof map
  ↓
Story + beat sheet
  ↓
Visual system
  ↓
Storyboard / animatic
  ↓
Animation + camera + typography
  ↓
Transitions + sound design
  ↓
Frame-by-frame QC
  ↓
Approved export
\`\`\`

Each stage has a purpose:

- **Brief:** establish the audience, problem, promise, real product workflow, constraints, and deliverable.
- **Promise → proof:** decide exactly what the viewer should believe and what on-screen evidence supports it.
- **Story:** build one complete journey with a beginning, transformation, and payoff.
- **Visual system:** define the protagonist, accent colour, typography, lighting, depth, and motion language.
- **Animation:** make the product and its interface the heroes, not the effects.
- **QC:** fix unclear storytelling before polishing small visual details.

## What's inside

| Path | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | The expanded creative and technical playbook |
| [AGENTS.md](AGENTS.md) | Operating contract and workflow for AI agents |
| [CLAUDE.md](CLAUDE.md) | Claude entry point; directs agents to the main instructions |
| [docs/](docs/) | Detailed chapters covering storytelling, timing, colour, transitions, camera, type, sound, UI truth, workflow, and QC |
| [examples/](examples/) | Research, film analysis, beat sheets, and end-to-end fictional case studies |
| [examples/film-breakdowns/](examples/film-breakdowns/) | Individual breakdowns of the 14 reference films |
| [examples/case-studies/](examples/case-studies/) | Three fictional product-film case studies |
| [recipes/](recipes/) | Reusable animation and implementation patterns |
| [templates/](templates/) | Brief, promise-to-proof map, beat sheet, QC checklist, and project prompts |
| [tools/](tools/) | Supporting production utilities and technical guides |
| [materials/](materials/) | Premium-materials guidance and generated starter assets |

## Measured motion reference

The system is informed by frame-level analysis of **14 professional SaaS and product films**. The repository documents the observations, references, and limitations in [examples/14-film-analysis.md](examples/14-film-analysis.md).

A few starting values from the timing reference:

| Motion | Starting range |
|---|---:|
| First visual element | 33–200 ms |
| Typing | 40–90 ms per character |
| Headline word stagger | 150–300 ms |
| Card stagger | 100–200 ms |
| Entrance settle | 350–800 ms |
| Exit | 50–250 ms |
| Morph transition | 300–1,000 ms |
| Cursor dwell | 200–500 ms |
| Claim hold | 600–1,400 ms |
| Logo hold | 1,500–5,000 ms |

These are **reference ranges, not rigid presets**. The full table, easing guidance, and motion hierarchy are in [docs/05-timing-easing-ms-specs.md](docs/05-timing-easing-ms-specs.md).

## Product truth is non-negotiable

SAASFORGE is built around showing real value, not manufacturing the appearance of value.

- Never invent product features, metrics, testimonials, customer logos, certifications, or interface states.
- Treat supplied screenshots and recordings as the source of truth.
- Mark illustrative data clearly when it could be mistaken for a real result.
- Keep interface labels, hierarchy, and interaction logic believable.
- Do not add decorative controls that imply functionality the product does not have.
- Do not publish, upload, schedule, or send a deliverable without explicit approval.

## Honest limitations

The research is useful, but it is not magic:

- Timing observations are measured to approximately ±1 frame in the analysed references.
- Some easing curves are inferred from observed motion rather than original project files.
- Audio analysis focuses on loudness; it does not establish the original sound-design workflow.
- Colours and small interface details are estimated from compressed reference footage.
- Complex 3D hero objects may require a real 3D workflow; CSS and GSAP can approximate some looks but will not reproduce every result.
- Recipes are implementation guidance, not a guarantee of identical output across tools.

Use the system as a disciplined starting point. Judge every result at its actual delivery size and frame rate.

## Contributing

Improvements are welcome when they make the system clearer, more accurate, or more useful in real production.

- Keep guidance actionable and specific.
- Separate measured observations from creative recommendations.
- Include references when adding research-based claims.
- Do not add invented product examples as if they were real case studies.
- Preserve the product-truth and approval rules.

## License

Released under the [MIT License](LICENSE).

Reference videos are linked for study and are not included in this repository. Their respective rights remain with their owners. Learn from the motion principles; do not copy protected assets, layouts, or creative work.

---

<p align="center">
  <strong>SAASFORGE v1</strong><br />
  Build the story. Prove the product. Forge the motion.
</p>

## Binary asset pack (not in git)

Backgrounds, overlays, UI-kit images, SFX audio, font files, demo films and
the PNG logo are **not stored in this git repository** — only their generator
scripts, licenses and documentation are. The full pack (~65 MB) is
distributed as a release zip; see [ASSETS.md](ASSETS.md) for contents and
how to rebuild everything locally from the included generators.
