# AI prompt engineering for motion edits

How to brief, steer, and correct an AI agent (or any automated editor) so it
produces a professional SaaS motion film instead of a competent-looking
slideshow. Generic guidance: no client, brand, or pricing specifics.

## The core problem

An AI agent does not watch your film the way a viewer does. It optimises for
what the prompt makes measurable: duration, resolution, presence of scenes,
presence of text. It does not naturally optimise for comprehension, restraint,
or product truth. Every technique in this document exists to convert taste
into checkable instructions: numbers instead of adjectives, prohibitions
instead of vibes, and verification steps instead of trust.

| Vague instruction | Why it fails | Checkable replacement |
|---|---|---|
| "Make it premium" | No test exists | "One accent colour (#hex). Entrances 350-800ms ease-out. Holds >=600ms after each claim. No bounce easing anywhere." |
| "Fast-paced" | Agent cuts holds first | "Total 24s. Six beats. No beat shorter than 2.2s. Exits 50-250ms." |
| "Show the features" | Feature parade | "One user story: [persona] does [task] and reaches [outcome]. Features appear only as steps in that story." |
| "Nice transitions" | Random effects | "Morph/shared-element only. Max 3 hard cuts, listed in the beat sheet before animating." |
| "Add sound" | SFX spam, random music | "SFX on morph peaks, clicks, landings, logo only. No music unless a licensed track is supplied. -14 LUFS, TP <= -1 dBTP." |
| "Use our UI" | Invented UI states | "Rebuild only states visible in supplied captures. Unknown state = stop and ask." |

## Anatomy of a good edit brief for an agent

Order matters. Agents weight early and late instructions most; put hard
constraints first and the verification protocol last.

1. **Role and deliverable** — what film, for whom, where it will play, exact
   dimensions, fps, duration ceiling.
2. **Product truth pack** — supplied facts, supplied UI captures, supplied
   copy. Explicitly: "anything not in this pack does not exist."
3. **Story in one sentence** — persona, task, outcome. If it needs "and also",
   it is two films.
4. **Beat sheet** — numbered beats with target seconds, on-screen text verbatim,
   protagonist position, transition in/out.
5. **Visual system** — one accent hex, neutrals, typeface, corner radius,
   shadow language, background world (dark/light).
6. **Motion spec** — entrance/exit/hold ranges, easing names, stagger, camera
   behaviour, prohibited easings and effects.
7. **Sound spec** — SFX placement rule, music rule, loudness target.
8. **Prohibitions** — the negative list (see below). Agents follow explicit
   bans far better than implied taste.
9. **Verification protocol** — frame extraction, contact sheet, loudness
   measurement, full-speed watch, report format.
10. **Approval gate** — "Prepare the export; never publish, upload, or send
    without explicit approval."

## The negative list (copy, adapt, always include)

```
NEVER: invent features, metrics, testimonials, logos, certifications, UI states.
NEVER: bounce/elastic easing on type or dashboards.
NEVER: fade-only exits. NEVER: SFX on every movement. NEVER: background music
unless a licensed track is supplied in the brief.
NEVER: more than one accent colour. Semantic colour only: green success,
red alarm, amber warning.
NEVER: hard cuts except world flip, shock beat, final black (max 5, pre-listed).
NEVER: centre-crop a master into another format; recompose.
NEVER: publish/upload/schedule/send anything without explicit approval.
```

## Iteration: how to correct an agent without restarting

Restarting throws away the 80% that was right and re-rolls the dice on all of
it. Correct surgically:

- **Name the beat and the timestamp**, not the feeling. "Beat 3, 0:07.2: the
  headline exit is a fade; replace with 180ms scale-to-0.96 + blur exit toward
  the UI plane."
- **One variable per iteration** when diagnosing; batch only when changes are
  independent (copy fix + loudness fix can batch; timing + transition cannot).
- **Demand a diff report**: what changed, what deliberately did not change,
  new duration, new loudness measurement.
- **Freeze approved beats explicitly**: "Beats 1, 2, 5 are locked. Do not
  retime, recolour, or re-render them differently." Agents otherwise
  "improve" locked work.
- **Ask for frames, not descriptions.** An agent's summary of its own edit is
  marketing. Extracted frames at beat boundaries are evidence.
- **Keep a decision log** in the project folder: date, instruction, result,
  keep/revert. Long sessions drift; the log is the memory.

## Critic loops

A critic loop is a separate pass whose only job is to find faults against a
written rubric — ideally a fresh context (new session or subagent) that did
not build the film, because builders defend their work.

### Rubric template (score each 0-2, cite timestamps)

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Comprehension | Viewer cannot retell the story | Retells with gaps | Retells in one sentence |
| Product truth | Invented claim/UI | Unlabelled illustrative data | Every claim supplied or labelled |
| Continuity | Protagonist vanishes/teleports | Present but inconsistent | One protagonist, continuous path |
| Timing | Holds too short to read | Readable once | Readable with comfort margin |
| Restraint | Effects compete | One effect too many | Removing anything would hurt |
| Sound | Spam or random music | Sparse but mistimed | Sparse, on peaks only, -14 LUFS |
| Final frame | Needs explanation | Readable | Works as a thumbnail/poster |

Rules for the loop: critic outputs faults with timestamps and the rubric line
violated; builder fixes only listed faults; re-criticise the fixed beats plus
one beat either side (fixes break neighbours). Stop after two consecutive
passes with no 0 scores — beyond that you are polishing taste, not fixing
faults, and each pass risks regressions.

### Critic prompt skeleton

```
You are a critic, not a builder. Do not edit anything.
Watch/extract frames from [file]. Score against the rubric in [path].
For every score below 2: timestamp, what happens, rubric line, smallest fix.
Check specifically: invented claims, protagonist continuity, hold durations
after claims, hard-cut count, accent-colour count, SFX placement, loudness.
End with: PASS / FIX LIST (numbered, smallest first).
```

## Common AI failure modes and their antidotes

| Failure | Symptom | Antidote |
|---|---|---|
| Feature parade | Six features, no story | One-sentence story rule; features only as story steps |
| Invented metrics | '10x faster', fake logos | Truth pack + 'not in pack = does not exist' |
| Hallucinated UI | Buttons that don't exist | Supplied captures as source of truth; ask on unknown states |
| Constant medium motion | Everything drifts, nothing lands | Spike-and-hold numbers; holds are empty timeline time |
| Fade everything | Fade in, fade out, fade between | Exit spec 50-250ms directional; fade-only banned |
| Bounce type | Playful easing on serious product | Named easing whitelist; bounce/elastic banned |
| SFX spam | Whoosh on every 200ms movement | SFX placement rule: peaks, clicks, landings, logo |
| Random music | Unlicensed loop, wrong energy | No music unless supplied and licensed |
| Rainbow palette | Every card a different colour | One accent hex + semantic colours only |
| Centre-crop formats | Vertical = cropped horizontal | Recompose per format; safe zones in brief |
| Text walls | Paragraphs on screen | Kinetic type is the caption; max ~7 words per line |
| Logo-first opening | 3s of logo before any story | Protagonist/chaos first; logo is the longest final hold |
| Unreadable holds | Claim gone before it is read | Claim hold 600-1400ms minimum, verified on frames |
| Teleporting cursor | Cursor jumps between targets | Continuous curved paths; check frame pairs |
| Flat screenshots | Static UI pasted on background | Tilted plane entry, correct to front, depth shadow |
| Glow/fire overlays | Decoration hiding weak staging | Prohibition list; restraint rubric line |
| Duration creep | 24s brief becomes 41s film | Duration ceiling + beat seconds that sum correctly |
| Silent approval skipping | Agent publishes or sends | Approval gate in every brief, repeated at delivery |
| Self-congratulatory report | 'Stunning premium edit delivered' | Demand measurements: duration, LUFS, cut count, frames |
| Locked-beat drift | Approved scenes quietly change | Freeze list + diff report per iteration |
| Easing soup | Nine easings, no system | Defaults in timeline; overrides listed with reasons |
| Stagger chaos | Words arrive in random order | Stagger 150-300ms reading order, keyword last or accent |
| Camera seasickness | Constant pan/zoom for energy | Camera calm, objects energetic; micro-drift only in holds |
| Counter lies | Rounded/invented numbers counting up | Supplied values only; tabular figures; label attached |
| Thumbnail-last-frame | Ends mid-motion or on black | Final frame = poster test in QC |
## Prompt library: scene archetypes x formats x tones

Each entry is a ready-to-adapt instruction block. Combine one archetype with one format line and one tone line, then add the negative list and verification protocol. Durations assume a 20-30s film; scale holds, never entrances, when the film is longer.

### P001 — Chaos opening / 16:9 master 1920x1080 / calm premium

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P017 — Protagonist introduction / 16:9 master 1920x1080 / calm premium

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
  protagonist continuity with the previous beat's final frame.

### P033 — Claim headline / 16:9 master 1920x1080 / calm premium

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
  protagonist continuity with the previous beat's final frame.

### P049 — UI plane reveal / 16:9 master 1920x1080 / calm premium

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
  protagonist continuity with the previous beat's final frame.

### P065 — Cursor task / 16:9 master 1920x1080 / calm premium

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
  protagonist continuity with the previous beat's final frame.

### P081 — Morph transition / 16:9 master 1920x1080 / calm premium

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
  protagonist continuity with the previous beat's final frame.

### P097 — Counter proof / 16:9 master 1920x1080 / calm premium

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
  protagonist continuity with the previous beat's final frame.

### P113 — Before/after split / 16:9 master 1920x1080 / calm premium

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
  protagonist continuity with the previous beat's final frame.

## Brief templates

### One-shot brief (short film, single session)

```
DELIVERABLE: [duration ceiling]s, [W]x[H], [fps]fps, for [placement].
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [facts / captures / verbatim copy]. Not in pack = does not exist.
BEATS: 1 [..] 2 [..] ... (seconds per beat, on-screen text verbatim)
VISUAL: accent #[hex]; neutrals [..]; typeface [..]; world dark/light.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; max [n] hard cuts at beats [..].
SOUND: SFX peaks/clicks/landings/logo only; no music unless supplied;
-14 LUFS, TP <= -1 dBTP.
[negative list]
VERIFY: contact sheet of beat frames + loudness report + duration.
GATE: prepare export; do not publish/upload/send without explicit approval.
```

### Multi-format brief additions

List every format as its own deliverable with its own staging notes. Require
the agent to state, per format, what moved and why. A format delivered without
a recomposition note is assumed centre-cropped and rejected.

### Revision brief

```
LOCKED (do not change): beats [..].
CHANGE: beat [n] at [timestamp]: [current] -> [required], because [rubric line].
DO NOT CHANGE ANYTHING ELSE. Report: diff list, new duration, new LUFS,
frames for changed beats plus neighbours.
```

## Measuring whether prompting is working

| Signal | Healthy | Unhealthy |
|---|---|---|
| Iterations to acceptable | 2-4 surgical passes | Full restarts; each version unrelated |
| Faults per critic pass | Decreasing, then zero 0-scores | Same faults recur (rubric not in brief) |
| Invented claims | Zero after truth pack introduced | New inventions each pass (pack not enforced) |
| Locked beats | Byte-identical frames | Drift (no freeze list) |
| Reports | Measurements and frames | Adjectives |


## Appendix: surgical correction templates (failure x beat)

Use when a critic pass flags a fault: name beat, timestamp, current state, required state, rubric line. One variable per iteration; locked beats named.

### X001 — feature parade in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X002 — feature parade in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows feature parade. Change only this:
beat boundary; final-frame poster test unaffected.

### X003 — feature parade in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows feature parade. Change only this:
beat boundary; final-frame poster test unaffected.

### X004 — feature parade in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows feature parade. Change only this:
beat boundary; final-frame poster test unaffected.

### X005 — feature parade in morph
Instruction: "Beat [morph] at [timestamp] shows feature parade. Change only this:
beat boundary; final-frame poster test unaffected.

### X006 — feature parade in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows feature parade. Change only this:
beat boundary; final-frame poster test unaffected.

### X007 — feature parade in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows feature parade. Change only this:
beat boundary; final-frame poster test unaffected.

### X008 — feature parade in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows feature parade. Change only this:
beat boundary; final-frame poster test unaffected.

## Appendix B: brief examples by project type, format, audience

Fill truth pack and beat sheet before sending; include the negative list and approval gate verbatim.

### Brief 001 — launch film / 16:9 1920x1080 / founders
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience founders.
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 002 — launch film / 16:9 1920x1080 / operators
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience operators.
morph transitions; hard cuts pre-listed (max 5).
-14 LUFS, TP <= -1 dBTP.

### Brief 003 — launch film / 16:9 1920x1080 / developers
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience developers.
morph transitions; hard cuts pre-listed (max 5).
-14 LUFS, TP <= -1 dBTP.

### Brief 004 — launch film / 16:9 1920x1080 / end users
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience end users.
morph transitions; hard cuts pre-listed (max 5).
-14 LUFS, TP <= -1 dBTP.

### Brief 013 — product demo / 16:9 1920x1080 / founders
morph transitions; hard cuts pre-listed (max 5).
-14 LUFS, TP <= -1 dBTP.

### Brief 014 — product demo / 16:9 1920x1080 / operators
morph transitions; hard cuts pre-listed (max 5).
-14 LUFS, TP <= -1 dBTP.

### Brief 015 — product demo / 16:9 1920x1080 / developers
morph transitions; hard cuts pre-listed (max 5).
-14 LUFS, TP <= -1 dBTP.

### Brief 016 — product demo / 16:9 1920x1080 / end users
morph transitions; hard cuts pre-listed (max 5).
-14 LUFS, TP <= -1 dBTP.

## Appendix C: critic-loop scoring playbook

One entry per rubric dimension, beat, and severity. Use as the critic's checklist and the builder's fix contract.

### 001 — comprehension / viewer retells story in one sentence / chaos opening / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 002 — comprehension / viewer retells story in one sentence / chaos opening / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 003 — comprehension / viewer retells story in one sentence / chaos opening / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 004 — comprehension / viewer retells story in one sentence / claim headline / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 005 — comprehension / viewer retells story in one sentence / claim headline / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 006 — comprehension / viewer retells story in one sentence / claim headline / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 007 — comprehension / viewer retells story in one sentence / UI reveal / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 008 — comprehension / viewer retells story in one sentence / UI reveal / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

## Appendix D: iteration management playbook

How to run correction rounds without restarts or drift.

### 001 — round 1: story / comprehension
Focus: round 1: story, judged on comprehension. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 002 — round 1: story / product truth
Focus: round 1: story, judged on product truth. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 003 — round 1: story / continuity
Focus: round 1: story, judged on continuity. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 004 — round 1: story / timing
Focus: round 1: story, judged on timing. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 005 — round 1: story / restraint
Focus: round 1: story, judged on restraint. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 006 — round 1: story / sound
Focus: round 1: story, judged on sound. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 007 — round 1: story / final frame
Focus: round 1: story, judged on final frame. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 008 — round 2: timing / comprehension
Focus: round 2: timing, judged on comprehension. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

## Appendix E: agent session management

Keeping long AI edit sessions coherent, auditable, and reversible.

### 001 — single session / brief
Mode: single session, phase: brief. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 002 — single session / beat sheet
Mode: single session, phase: beat sheet. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 003 — single session / animation
Mode: single session, phase: animation. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 004 — single session / sound
Mode: single session, phase: sound. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 005 — single session / formats
Mode: single session, phase: formats. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 006 — single session / delivery
Mode: single session, phase: delivery. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 007 — multi-session / brief
Mode: multi-session, phase: brief. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 008 — multi-session / beat sheet
Mode: multi-session, phase: beat sheet. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.


> **Deduplicated (v1.1):** 923 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
