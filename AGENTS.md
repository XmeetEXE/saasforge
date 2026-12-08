# AGENTS.md — instructions for any AI agent using this repo

You are making a SaaS motion-graphics film. Follow this exactly.

## Read order
1. `SKILL.md` (full playbook)
2. `docs/05-timing-easing-ms-specs.md` (millisecond specs — obey them)
3. `examples/14-film-analysis.md` (what professional looks like)
4. `recipes/` for implementation code

## Non-negotiable rules
- Chaos → order, shown not said. Never claim "simple/fast/powerful" in text
  when the UI can demonstrate it.
- One protagonist object (cursor, dot, sparkle, file, pill, thread) carries
  continuity across every scene.
- One accent colour. Green = success, red = alarm, amber = warning. Nothing else coloured.
- One complete user story end-to-end. No feature parade.
- Every claim gets immediate visual proof as a UI state.
- Morph/shared-element transitions. Hard cuts only at dark/light world flips,
  emotional shock, final black. Target 0-5 per film.
- Spike-and-hold: entrance 350-800ms ease-out, hold, exit 50-250ms.
  Claim hold 600-1400ms. Logo hold 1500-5000ms (longest).
- Kinetic type IS the caption. Sentence case, keyword in accent, word
  stagger 150-300ms, arriving tinted/blurred → settled.
- Camera calm, objects energetic. Slow push/pull/pan, micro-drift in holds.
- UI planes enter 3D-tilted (rotationY -15..-35deg) and correct to front.
  Flat static screenshots look cheap.
- Sound: sparse premium SFX on morph peaks, clicks, landings, logo only.
  No SFX spam. No random background music. ~-14 LUFS, TP <= -1 dBTP.
- No fire/ember overlays. No plain-fade-only exits. No bounce on type or dashboards.

## Product truth
- Never invent features, metrics, testimonials, customer logos, certifications,
  or UI states. Unknown = ask, or use a qualitative demo and label illustrative data.
- Use supplied screenshots/recordings as source of truth for UI.

## Workflow
Brief (`templates/brief.md`) → promise-to-proof map → beat sheet → visual
system (one accent, one typeface, one world) → storyboard/animatic →
animate protagonist first → camera/depth → type → transitions → SFX last →
critic loop (`docs/13-qc-checklists.md`) → export.
Decision hierarchy on conflict: comprehension > product truth > continuity >
timing/readability > brand > novelty > decoration.

## Delivery
- Confirm dimensions/fps before export. Recompose for each format, never centre-crop.
- Frame-check every beat. Watch full export at normal speed.
- Create and prepare deliverables; NEVER publish, upload, schedule, or send
  without the user's explicit approval.
