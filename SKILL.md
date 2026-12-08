# SKILL: SaaS Motion Graphics — Expanded Playbook v2.0

Production-ready creative and technical playbook for SaaS explainers, product
launches, feature demos, UI walkthroughs, and short-form product films.
Derived from a millisecond-level study of 14 professional SaaS films
(`examples/14-film-analysis.md`).

## 0. Core law
A SaaS film is a visual argument, not a pile of attractive scenes:
viewer recognises a problem → problem becomes visually understandable →
product enters as the mechanism that changes the situation → viewer watches
one complete use case → product proves its promise through visible UI states
→ quiet brand lockup.
**Chaos → order, shown not said.** Never let a headline claim simple/fast/
powerful when the interface can demonstrate it.

### Seven laws
1. **One protagonist** — one object/cursor/dot/file/pill carries continuity.
2. **One accent** — one principal colour; rest semantic only.
3. **One story** — one complete user journey beats a feature catalogue.
4. **Proof follows claim** — immediately, as a UI state.
5. **Morph before cut** — continuity over scene changes.
6. **Spike and hold** — energy, settle, time to understand.
7. **Restraint wins** — premium = timing + hierarchy + control, not effect count.

### Decision hierarchy (on conflict)
Comprehension > product truth/UI accuracy > narrative continuity >
timing/readability > brand consistency > visual novelty > decorative polish.
An effect that obscures the product is a failed effect. If removing an
effect makes the story clearer, remove it.

## 1. Brief first
Collect or infer only what exists; mark unknowns. Product + category,
audience, main problem, primary promise, one workflow to demonstrate,
verified UI/screenshots, brand colour/logo/type, destination, aspect ratios
+ duration, VO/captions or none, CTA, legal/claim restrictions.
**Never invent** features, metrics, testimonials, customer logos, or UI states.
One primary objective: Understand / Believe / Desire / Act / Learn.
Build a **promise-to-proof map** before animating (see `templates/`).

## 2. Colour
One accent = identity. Rest black/white/grey. Semantic: green success/money,
red alarm/decline, amber warning. A warm colour used once in a cool film is a
story event. Colour is a state change, not decoration: chaos saturated →
calm; arriving word tinted → settled; success colour only at real success.
Two worlds: **white canvas** (premium paper, soft sheen, never flat) or
**dark void** (near-black tinted, radial floor-glow/aurora, UI legible).
Dark/light alternation every 6-15s at narrative turns; hard cut only there,
at emotional shock, or final black. Consistent light direction (top-left →
deep bottom-right), glow under key elements, glass = translucent fill + 1px
rim + restrained bloom. Background is an actor: rings, grid, particle wave,
ghost type, glow pool — slow drift, never competing, never frozen.

## 3. Structure and pacing
Pain/promise 0-15% → product enters through headline ~25% → demo story
30-70% → payoff 70-85% → lockup/CTA 85-100%.
Claim beat 1.2-3.5s; demo beat 4-9s with internal motion every <=1.5s;
feature story = pain 1-2s → UI demo 2-3s → payoff 1s.
Hook element on screen in 33-200ms; no logo-first opening unless briefed.
Holds: claim 600-1400ms; single-word beat 1300-1700ms; logo 1500-5000ms
(longest). Micro-drift 1-2% during holds unless dead still is the point.
Rhythm: hook → recognition → tension → intervention → demonstration → proof
→ release → lockup. Alternate dense and quiet; never one energy level.

## 4. Millisecond timing (measured, ±1 frame)
Full table: `docs/05-timing-easing-ms-specs.md`. Essentials: typing
40-90ms/char; word stagger 150-300ms; card stagger 100-200ms; entrance
settle 350-800ms ease-out, overshoot <=3-5% small elements only; exit
50-250ms (always faster than entrance); whip ~270ms; morph 300-1000ms;
cursor dwell 200-500ms, click dip 70-150ms; count-up 560-2000ms ease-out;
next beat overlaps 100-400ms early so the frame is never empty.
Easing: entrances expo/power3.out; camera power2/3.inOut; exits power2/3.in;
back.out(1.3-1.7) only pills/pins/ticks. No bounce on type/dashboards.
Motion blur on fast type/camera only; UI and cursor stay crisp.
Motion hierarchy: primary (protagonist/main UI) readable first, secondary
supports, ambient never distracts.

## 5. Animation grammar
Protagonist object narrates and changes meaning (chaotic dot → status →
logo). Pain made spatial — pills bury, chips swarm, invoices rain, deck
multiplies — then the same elements are removed/organised/transformed.
Headline splits, product walks in; sentence built live, words transform.
Proof as UI: check morph, verified counter, approved pill, status thread,
resolved task. Counters synced to chart/bar growth, last digits slow.
Motif reuse: sparkle = wipe + punctuation + logo; dot = chaos → order →
logo; selection box = set + demo + brand. "Many" without listing: card
multiply, conveyor, orbit ring, avatar wall, pill marquee.

## 6. Transitions
Priority: morph/shared element > scale-through > match-zoom > shape/sparkle/
bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit),
incoming starts 100-400ms early, direction matches, one element continuous.
0-5 hard cuts per film. Recipes in `docs/07-transitions.md` and `recipes/`.

## 7. Camera, depth, overlays
Calm camera, energetic objects: slow push/pull/pan/orbit/tracking, dive to
click target, pull back to reveal system. Whip is punctuation.
UI planes: perspective ~1200px, enter rotationY -15..-35deg / rotationX
8-18deg, correct to front during push, cards lift toward camera in
100-200ms stagger, exit past camera with blur.
Depth: background glow/rings/ghost type → UI → callouts/cursor → foreground;
parallax ~0.85/1/1.15. Overlays emerge from the element they annotate;
callout outline draws ~500ms; floating pills get soft tinted shadow/glow,
gentle bob ±6px.

## 8. Typography and captions
Type IS the caption. One typeface family, sentence case, one idea per line,
keyword in accent, pain word red/pink, brand word accent. Arriving text
tinted/blurred → settled white/black; colour sweep guides reading order.
Size oscillation = rhythm: giant cropped ↔ small centred ↔ pill caption.
Exits: blur+drift, tracking-out, shrink to corner, camera move — never plain
fade alone. Typing only when form = message/search/clarity claim, caret
visible. Scramble only if it belongs to the brand grammar (50-70ms/char).
Small type + generous negative space = confidence.

## 9. Sound
Premium SFX only, sparse, synchronised to meaningful motion: morph peaks,
cursor clicks, UI landings, state changes, logo reveal. No SFX spam, no
random background music, no fire/ember overlays. Silence and holds are sound
design. Target ~-14 LUFS integrated, true peak <= -1 dBTP.

## 10. UI accuracy
Supplied screenshots/recordings are source of truth. Reconstructed UI must
match hierarchy, labels, interaction logic; stay legible at delivery size;
no decorative controls implying fake functionality. Cursor moves with intent:
bezier path, hop 250-900ms, dwell 200-500ms, click dip 70-150ms.
Label illustrative data when it could pass for a real result.

## 11. Workflow
Understand → design narrative (beat sheet, protagonist, proof moment) →
visual system (one accent, one typeface, one world) → storyboard/animatic →
animate (protagonist first, SFX last) → critic loop (comprehension first;
fix highest-level problem; never polish a scene that should be removed) →
export (check first/last frame, loudness, full-speed watch, frame inspection).
Full detail: `docs/12-production-workflow.md`.

## 12. QC and final standard
Run `templates/qc-checklist.md`. Redesign if: template slideshow feel, every
object moves at once, every transition is a flashy wipe, type is decorative,
cursor has no intent, product is only a screenshot, no visible proof, ending
louder than story, effects hide weak storytelling.
Final standard: clear before clever, premium before loud, product-led not
effect-led, deliberate not busy, continuous not fragmented, confident not
over-explained. Viewer remembers the product's value, not the transitions.
**Chaos → order. Shown, not said.**
Never publish/upload/schedule/send without explicit approval.
