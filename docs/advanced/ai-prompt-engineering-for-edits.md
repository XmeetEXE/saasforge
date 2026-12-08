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

### P002 — Chaos opening / 16:9 master 1920x1080 / energetic launch

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P003 — Chaos opening / 16:9 master 1920x1080 / technical / developer

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P004 — Chaos opening / 16:9 master 1920x1080 / warm human

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P005 — Chaos opening / 9:16 vertical 1080x1920 / calm premium

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P006 — Chaos opening / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P007 — Chaos opening / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P008 — Chaos opening / 9:16 vertical 1080x1920 / warm human

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P009 — Chaos opening / 1:1 square 1080x1080 / calm premium

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P010 — Chaos opening / 1:1 square 1080x1080 / energetic launch

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P011 — Chaos opening / 1:1 square 1080x1080 / technical / developer

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P012 — Chaos opening / 1:1 square 1080x1080 / warm human

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P013 — Chaos opening / 4:5 portrait 1080x1350 / calm premium

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P014 — Chaos opening / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P015 — Chaos opening / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the mess is real but legible; no artefact carries a readable claim yet.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P016 — Chaos opening / 4:5 portrait 1080x1350 / warm human

- **Staging:** scattered artefacts (tabs, tickets, files, notifications) drifting with conflicting micro-motion.
- **Landing:** one artefact is selected and the rest recede; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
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
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P018 — Protagonist introduction / 16:9 master 1920x1080 / energetic launch

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P019 — Protagonist introduction / 16:9 master 1920x1080 / technical / developer

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P020 — Protagonist introduction / 16:9 master 1920x1080 / warm human

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P021 — Protagonist introduction / 9:16 vertical 1080x1920 / calm premium

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P022 — Protagonist introduction / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P023 — Protagonist introduction / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P024 — Protagonist introduction / 9:16 vertical 1080x1920 / warm human

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P025 — Protagonist introduction / 1:1 square 1080x1080 / calm premium

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P026 — Protagonist introduction / 1:1 square 1080x1080 / energetic launch

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P027 — Protagonist introduction / 1:1 square 1080x1080 / technical / developer

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P028 — Protagonist introduction / 1:1 square 1080x1080 / warm human

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P029 — Protagonist introduction / 4:5 portrait 1080x1350 / calm premium

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P030 — Protagonist introduction / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P031 — Protagonist introduction / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P032 — Protagonist introduction / 4:5 portrait 1080x1350 / warm human

- **Staging:** a single cursor, dot, file, pill, or thread enters on a clean field.
- **Landing:** it pauses, establishing itself as the thing to follow; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the protagonist is the only saturated/accent element in frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P033 — Claim headline / 16:9 master 1920x1080 / calm premium

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P034 — Claim headline / 16:9 master 1920x1080 / energetic launch

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P035 — Claim headline / 16:9 master 1920x1080 / technical / developer

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P036 — Claim headline / 16:9 master 1920x1080 / warm human

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P037 — Claim headline / 9:16 vertical 1080x1920 / calm premium

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P038 — Claim headline / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P039 — Claim headline / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P040 — Claim headline / 9:16 vertical 1080x1920 / warm human

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P041 — Claim headline / 1:1 square 1080x1080 / calm premium

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P042 — Claim headline / 1:1 square 1080x1080 / energetic launch

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P043 — Claim headline / 1:1 square 1080x1080 / technical / developer

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P044 — Claim headline / 1:1 square 1080x1080 / warm human

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P045 — Claim headline / 4:5 portrait 1080x1350 / calm premium

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P046 — Claim headline / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P047 — Claim headline / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P048 — Claim headline / 4:5 portrait 1080x1350 / warm human

- **Staging:** sentence-case kinetic type, keyword in accent, words arriving tinted and blurred then settling.
- **Landing:** the line holds long enough to be read twice; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** type is the caption; no separate subtitle duplicates it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P049 — UI plane reveal / 16:9 master 1920x1080 / calm premium

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P050 — UI plane reveal / 16:9 master 1920x1080 / energetic launch

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P051 — UI plane reveal / 16:9 master 1920x1080 / technical / developer

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P052 — UI plane reveal / 16:9 master 1920x1080 / warm human

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P053 — UI plane reveal / 9:16 vertical 1080x1920 / calm premium

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P054 — UI plane reveal / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P055 — UI plane reveal / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P056 — UI plane reveal / 9:16 vertical 1080x1920 / warm human

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P057 — UI plane reveal / 1:1 square 1080x1080 / calm premium

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P058 — UI plane reveal / 1:1 square 1080x1080 / energetic launch

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P059 — UI plane reveal / 1:1 square 1080x1080 / technical / developer

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P060 — UI plane reveal / 1:1 square 1080x1080 / warm human

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P061 — UI plane reveal / 4:5 portrait 1080x1350 / calm premium

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P062 — UI plane reveal / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P063 — UI plane reveal / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P064 — UI plane reveal / 4:5 portrait 1080x1350 / warm human

- **Staging:** a tilted product plane (rotationY -15 to -35 deg) correcting toward front as it scales up.
- **Landing:** the plane settles front-on and becomes the stage; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** UI is a faithful reconstruction or supplied capture, never invented states.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P065 — Cursor task / 16:9 master 1920x1080 / calm premium

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P066 — Cursor task / 16:9 master 1920x1080 / energetic launch

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P067 — Cursor task / 16:9 master 1920x1080 / technical / developer

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P068 — Cursor task / 16:9 master 1920x1080 / warm human

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P069 — Cursor task / 9:16 vertical 1080x1920 / calm premium

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P070 — Cursor task / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P071 — Cursor task / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P072 — Cursor task / 9:16 vertical 1080x1920 / warm human

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P073 — Cursor task / 1:1 square 1080x1080 / calm premium

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P074 — Cursor task / 1:1 square 1080x1080 / energetic launch

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P075 — Cursor task / 1:1 square 1080x1080 / technical / developer

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P076 — Cursor task / 1:1 square 1080x1080 / warm human

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P077 — Cursor task / 4:5 portrait 1080x1350 / calm premium

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P078 — Cursor task / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P079 — Cursor task / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P080 — Cursor task / 4:5 portrait 1080x1350 / warm human

- **Staging:** the cursor travels a curved path, hovers, clicks with a 60-120ms press.
- **Landing:** the clicked control changes state immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** cause and effect are within 150ms of each other.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P081 — Morph transition / 16:9 master 1920x1080 / calm premium

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P082 — Morph transition / 16:9 master 1920x1080 / energetic launch

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P083 — Morph transition / 16:9 master 1920x1080 / technical / developer

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P084 — Morph transition / 16:9 master 1920x1080 / warm human

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P085 — Morph transition / 9:16 vertical 1080x1920 / calm premium

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P086 — Morph transition / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P087 — Morph transition / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P088 — Morph transition / 9:16 vertical 1080x1920 / warm human

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P089 — Morph transition / 1:1 square 1080x1080 / calm premium

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P090 — Morph transition / 1:1 square 1080x1080 / energetic launch

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P091 — Morph transition / 1:1 square 1080x1080 / technical / developer

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P092 — Morph transition / 1:1 square 1080x1080 / warm human

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P093 — Morph transition / 4:5 portrait 1080x1350 / calm premium

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P094 — Morph transition / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P095 — Morph transition / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P096 — Morph transition / 4:5 portrait 1080x1350 / warm human

- **Staging:** the outgoing object shares geometry or colour with the incoming object and transforms into it.
- **Landing:** the new object inherits the old object's screen position; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no hard cut; continuity is visible frame to frame.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P097 — Counter proof / 16:9 master 1920x1080 / calm premium

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P098 — Counter proof / 16:9 master 1920x1080 / energetic launch

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P099 — Counter proof / 16:9 master 1920x1080 / technical / developer

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P100 — Counter proof / 16:9 master 1920x1080 / warm human

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P101 — Counter proof / 9:16 vertical 1080x1920 / calm premium

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P102 — Counter proof / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P103 — Counter proof / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P104 — Counter proof / 9:16 vertical 1080x1920 / warm human

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P105 — Counter proof / 1:1 square 1080x1080 / calm premium

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P106 — Counter proof / 1:1 square 1080x1080 / energetic launch

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P107 — Counter proof / 1:1 square 1080x1080 / technical / developer

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P108 — Counter proof / 1:1 square 1080x1080 / warm human

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P109 — Counter proof / 4:5 portrait 1080x1350 / calm premium

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P110 — Counter proof / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P111 — Counter proof / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P112 — Counter proof / 4:5 portrait 1080x1350 / warm human

- **Staging:** a number counts to a supplied, verified value with tabular figures.
- **Landing:** it lands, holds, and a label names what it counts; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the value, unit, and source were supplied; nothing is rounded into a lie.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P113 — Before/after split / 16:9 master 1920x1080 / calm premium

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P114 — Before/after split / 16:9 master 1920x1080 / energetic launch

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P115 — Before/after split / 16:9 master 1920x1080 / technical / developer

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P116 — Before/after split / 16:9 master 1920x1080 / warm human

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P117 — Before/after split / 9:16 vertical 1080x1920 / calm premium

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P118 — Before/after split / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P119 — Before/after split / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P120 — Before/after split / 9:16 vertical 1080x1920 / warm human

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P121 — Before/after split / 1:1 square 1080x1080 / calm premium

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P122 — Before/after split / 1:1 square 1080x1080 / energetic launch

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P123 — Before/after split / 1:1 square 1080x1080 / technical / developer

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P124 — Before/after split / 1:1 square 1080x1080 / warm human

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P125 — Before/after split / 4:5 portrait 1080x1350 / calm premium

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P126 — Before/after split / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P127 — Before/after split / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P128 — Before/after split / 4:5 portrait 1080x1350 / warm human

- **Staging:** the same scene shown in a disordered state, then reordered by one action.
- **Landing:** the ordered state holds longer than the disordered state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** only the mechanism changes between states, not the data.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P129 — Diagram build / 16:9 master 1920x1080 / calm premium

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P130 — Diagram build / 16:9 master 1920x1080 / energetic launch

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P131 — Diagram build / 16:9 master 1920x1080 / technical / developer

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P132 — Diagram build / 16:9 master 1920x1080 / warm human

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P133 — Diagram build / 9:16 vertical 1080x1920 / calm premium

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P134 — Diagram build / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P135 — Diagram build / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P136 — Diagram build / 9:16 vertical 1080x1920 / warm human

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P137 — Diagram build / 1:1 square 1080x1080 / calm premium

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P138 — Diagram build / 1:1 square 1080x1080 / energetic launch

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P139 — Diagram build / 1:1 square 1080x1080 / technical / developer

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P140 — Diagram build / 1:1 square 1080x1080 / warm human

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P141 — Diagram build / 4:5 portrait 1080x1350 / calm premium

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P142 — Diagram build / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P143 — Diagram build / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P144 — Diagram build / 4:5 portrait 1080x1350 / warm human

- **Staging:** nodes and connectors draw in reading order, one relationship at a time.
- **Landing:** the completed diagram holds with the protagonist resting on the outcome node; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** every connector that draws means something; no decorative wiring.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P145 — Logo lockup / 16:9 master 1920x1080 / calm premium

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P146 — Logo lockup / 16:9 master 1920x1080 / energetic launch

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P147 — Logo lockup / 16:9 master 1920x1080 / technical / developer

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P148 — Logo lockup / 16:9 master 1920x1080 / warm human

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P149 — Logo lockup / 9:16 vertical 1080x1920 / calm premium

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P150 — Logo lockup / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P151 — Logo lockup / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P152 — Logo lockup / 9:16 vertical 1080x1920 / warm human

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P153 — Logo lockup / 1:1 square 1080x1080 / calm premium

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P154 — Logo lockup / 1:1 square 1080x1080 / energetic launch

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P155 — Logo lockup / 1:1 square 1080x1080 / technical / developer

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P156 — Logo lockup / 1:1 square 1080x1080 / warm human

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P157 — Logo lockup / 4:5 portrait 1080x1350 / calm premium

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P158 — Logo lockup / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P159 — Logo lockup / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P160 — Logo lockup / 4:5 portrait 1080x1350 / warm human

- **Staging:** the mark assembles from the protagonist object or its accent colour.
- **Landing:** the lockup holds 1500-5000ms, the longest hold in the film; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** no new information appears during the lockup.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P161 — World flip / 16:9 master 1920x1080 / calm premium

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P162 — World flip / 16:9 master 1920x1080 / energetic launch

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P163 — World flip / 16:9 master 1920x1080 / technical / developer

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P164 — World flip / 16:9 master 1920x1080 / warm human

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P165 — World flip / 9:16 vertical 1080x1920 / calm premium

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P166 — World flip / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P167 — World flip / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P168 — World flip / 9:16 vertical 1080x1920 / warm human

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P169 — World flip / 1:1 square 1080x1080 / calm premium

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P170 — World flip / 1:1 square 1080x1080 / energetic launch

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P171 — World flip / 1:1 square 1080x1080 / technical / developer

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P172 — World flip / 1:1 square 1080x1080 / warm human

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P173 — World flip / 4:5 portrait 1080x1350 / calm premium

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P174 — World flip / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P175 — World flip / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P176 — World flip / 4:5 portrait 1080x1350 / warm human

- **Staging:** the background inverts dark to light (or reverse) on a beat.
- **Landing:** the protagonist survives the flip unchanged, proving continuity; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** this is one of at most 0-5 hard transitions in the film.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P177 — Notification stack / 16:9 master 1920x1080 / calm premium

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P178 — Notification stack / 16:9 master 1920x1080 / energetic launch

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P179 — Notification stack / 16:9 master 1920x1080 / technical / developer

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P180 — Notification stack / 16:9 master 1920x1080 / warm human

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P181 — Notification stack / 9:16 vertical 1080x1920 / calm premium

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P182 — Notification stack / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P183 — Notification stack / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P184 — Notification stack / 9:16 vertical 1080x1920 / warm human

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P185 — Notification stack / 1:1 square 1080x1080 / calm premium

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P186 — Notification stack / 1:1 square 1080x1080 / energetic launch

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P187 — Notification stack / 1:1 square 1080x1080 / technical / developer

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P188 — Notification stack / 1:1 square 1080x1080 / warm human

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P189 — Notification stack / 4:5 portrait 1080x1350 / calm premium

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P190 — Notification stack / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P191 — Notification stack / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P192 — Notification stack / 4:5 portrait 1080x1350 / warm human

- **Staging:** alerts arrive staggered, each smaller and quieter than the last.
- **Landing:** one alert is acted on and the stack collapses; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alerts are generic shapes unless real copy was supplied.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P193 — Search-to-result / 16:9 master 1920x1080 / calm premium

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P194 — Search-to-result / 16:9 master 1920x1080 / energetic launch

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P195 — Search-to-result / 16:9 master 1920x1080 / technical / developer

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P196 — Search-to-result / 16:9 master 1920x1080 / warm human

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P197 — Search-to-result / 9:16 vertical 1080x1920 / calm premium

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P198 — Search-to-result / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P199 — Search-to-result / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P200 — Search-to-result / 9:16 vertical 1080x1920 / warm human

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P201 — Search-to-result / 1:1 square 1080x1080 / calm premium

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P202 — Search-to-result / 1:1 square 1080x1080 / energetic launch

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P203 — Search-to-result / 1:1 square 1080x1080 / technical / developer

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P204 — Search-to-result / 1:1 square 1080x1080 / warm human

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P205 — Search-to-result / 4:5 portrait 1080x1350 / calm premium

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P206 — Search-to-result / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P207 — Search-to-result / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P208 — Search-to-result / 4:5 portrait 1080x1350 / warm human

- **Staging:** a query is typed or assembled, then results resolve in ranked order.
- **Landing:** the top result is selected by the protagonist; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** typing speed is readable, not a blur of characters.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P209 — Drag and drop / 16:9 master 1920x1080 / calm premium

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P210 — Drag and drop / 16:9 master 1920x1080 / energetic launch

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P211 — Drag and drop / 16:9 master 1920x1080 / technical / developer

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P212 — Drag and drop / 16:9 master 1920x1080 / warm human

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P213 — Drag and drop / 9:16 vertical 1080x1920 / calm premium

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P214 — Drag and drop / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P215 — Drag and drop / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P216 — Drag and drop / 9:16 vertical 1080x1920 / warm human

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P217 — Drag and drop / 1:1 square 1080x1080 / calm premium

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P218 — Drag and drop / 1:1 square 1080x1080 / energetic launch

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P219 — Drag and drop / 1:1 square 1080x1080 / technical / developer

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P220 — Drag and drop / 1:1 square 1080x1080 / warm human

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P221 — Drag and drop / 4:5 portrait 1080x1350 / calm premium

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P222 — Drag and drop / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P223 — Drag and drop / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P224 — Drag and drop / 4:5 portrait 1080x1350 / warm human

- **Staging:** an item lifts (scale 1.02-1.05, shadow deepens), travels, and lands in a target slot.
- **Landing:** the slot acknowledges with a colour or position settle; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the item never teleports; the path is continuous.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P225 — Approval flow / 16:9 master 1920x1080 / calm premium

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P226 — Approval flow / 16:9 master 1920x1080 / energetic launch

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P227 — Approval flow / 16:9 master 1920x1080 / technical / developer

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P228 — Approval flow / 16:9 master 1920x1080 / warm human

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P229 — Approval flow / 9:16 vertical 1080x1920 / calm premium

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P230 — Approval flow / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P231 — Approval flow / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P232 — Approval flow / 9:16 vertical 1080x1920 / warm human

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P233 — Approval flow / 1:1 square 1080x1080 / calm premium

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P234 — Approval flow / 1:1 square 1080x1080 / energetic launch

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P235 — Approval flow / 1:1 square 1080x1080 / technical / developer

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P236 — Approval flow / 1:1 square 1080x1080 / warm human

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P237 — Approval flow / 4:5 portrait 1080x1350 / calm premium

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P238 — Approval flow / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P239 — Approval flow / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P240 — Approval flow / 4:5 portrait 1080x1350 / warm human

- **Staging:** a request card travels from requester to approver, state changes to approved.
- **Landing:** the approved state propagates back to the origin card; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** both ends of the flow are shown; approval is a state, not a word.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P241 — Sync / propagation / 16:9 master 1920x1080 / calm premium

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P242 — Sync / propagation / 16:9 master 1920x1080 / energetic launch

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P243 — Sync / propagation / 16:9 master 1920x1080 / technical / developer

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P244 — Sync / propagation / 16:9 master 1920x1080 / warm human

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P245 — Sync / propagation / 9:16 vertical 1080x1920 / calm premium

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P246 — Sync / propagation / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P247 — Sync / propagation / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P248 — Sync / propagation / 9:16 vertical 1080x1920 / warm human

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P249 — Sync / propagation / 1:1 square 1080x1080 / calm premium

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P250 — Sync / propagation / 1:1 square 1080x1080 / energetic launch

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P251 — Sync / propagation / 1:1 square 1080x1080 / technical / developer

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P252 — Sync / propagation / 1:1 square 1080x1080 / warm human

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P253 — Sync / propagation / 4:5 portrait 1080x1350 / calm premium

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P254 — Sync / propagation / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P255 — Sync / propagation / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P256 — Sync / propagation / 4:5 portrait 1080x1350 / warm human

- **Staging:** one edit ripples to connected surfaces in sequence.
- **Landing:** all surfaces agree and the ripple stops; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** order of propagation matches the real product's behaviour.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P257 — Empty state to filled / 16:9 master 1920x1080 / calm premium

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P258 — Empty state to filled / 16:9 master 1920x1080 / energetic launch

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P259 — Empty state to filled / 16:9 master 1920x1080 / technical / developer

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P260 — Empty state to filled / 16:9 master 1920x1080 / warm human

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P261 — Empty state to filled / 9:16 vertical 1080x1920 / calm premium

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P262 — Empty state to filled / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P263 — Empty state to filled / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P264 — Empty state to filled / 9:16 vertical 1080x1920 / warm human

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P265 — Empty state to filled / 1:1 square 1080x1080 / calm premium

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P266 — Empty state to filled / 1:1 square 1080x1080 / energetic launch

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P267 — Empty state to filled / 1:1 square 1080x1080 / technical / developer

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P268 — Empty state to filled / 1:1 square 1080x1080 / warm human

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P269 — Empty state to filled / 4:5 portrait 1080x1350 / calm premium

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P270 — Empty state to filled / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P271 — Empty state to filled / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P272 — Empty state to filled / 4:5 portrait 1080x1350 / warm human

- **Staging:** an empty container with a quiet prompt receives its first real item.
- **Landing:** the item settles and the prompt disappears; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** emptiness is calm, not broken-looking.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P273 — Error to recovery / 16:9 master 1920x1080 / calm premium

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P274 — Error to recovery / 16:9 master 1920x1080 / energetic launch

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P275 — Error to recovery / 16:9 master 1920x1080 / technical / developer

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P276 — Error to recovery / 16:9 master 1920x1080 / warm human

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P277 — Error to recovery / 9:16 vertical 1080x1920 / calm premium

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P278 — Error to recovery / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P279 — Error to recovery / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P280 — Error to recovery / 9:16 vertical 1080x1920 / warm human

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P281 — Error to recovery / 1:1 square 1080x1080 / calm premium

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P282 — Error to recovery / 1:1 square 1080x1080 / energetic launch

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P283 — Error to recovery / 1:1 square 1080x1080 / technical / developer

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P284 — Error to recovery / 1:1 square 1080x1080 / warm human

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P285 — Error to recovery / 4:5 portrait 1080x1350 / calm premium

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P286 — Error to recovery / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P287 — Error to recovery / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P288 — Error to recovery / 4:5 portrait 1080x1350 / warm human

- **Staging:** a restrained amber/red state appears, then the mechanism resolves it.
- **Landing:** the recovered state is calmer than the pre-error state; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** alarm colour is semantic and brief; no fear theatre.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P289 — Scale-out / 16:9 master 1920x1080 / calm premium

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P290 — Scale-out / 16:9 master 1920x1080 / energetic launch

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P291 — Scale-out / 16:9 master 1920x1080 / technical / developer

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P292 — Scale-out / 16:9 master 1920x1080 / warm human

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P293 — Scale-out / 9:16 vertical 1080x1920 / calm premium

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P294 — Scale-out / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P295 — Scale-out / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P296 — Scale-out / 9:16 vertical 1080x1920 / warm human

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P297 — Scale-out / 1:1 square 1080x1080 / calm premium

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P298 — Scale-out / 1:1 square 1080x1080 / energetic launch

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P299 — Scale-out / 1:1 square 1080x1080 / technical / developer

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P300 — Scale-out / 1:1 square 1080x1080 / warm human

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P301 — Scale-out / 4:5 portrait 1080x1350 / calm premium

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P302 — Scale-out / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P303 — Scale-out / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P304 — Scale-out / 4:5 portrait 1080x1350 / warm human

- **Staging:** one card duplicates into a grid, then the grid pulls back to reveal volume.
- **Landing:** the camera rests on the full set for a beat; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** duplication implies real capacity, labelled illustrative if data is invented.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P305 — Timeline scrub / 16:9 master 1920x1080 / calm premium

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P306 — Timeline scrub / 16:9 master 1920x1080 / energetic launch

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P307 — Timeline scrub / 16:9 master 1920x1080 / technical / developer

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P308 — Timeline scrub / 16:9 master 1920x1080 / warm human

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P309 — Timeline scrub / 9:16 vertical 1080x1920 / calm premium

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P310 — Timeline scrub / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P311 — Timeline scrub / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P312 — Timeline scrub / 9:16 vertical 1080x1920 / warm human

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P313 — Timeline scrub / 1:1 square 1080x1080 / calm premium

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P314 — Timeline scrub / 1:1 square 1080x1080 / energetic launch

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P315 — Timeline scrub / 1:1 square 1080x1080 / technical / developer

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P316 — Timeline scrub / 1:1 square 1080x1080 / warm human

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P317 — Timeline scrub / 4:5 portrait 1080x1350 / calm premium

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P318 — Timeline scrub / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P319 — Timeline scrub / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P320 — Timeline scrub / 4:5 portrait 1080x1350 / warm human

- **Staging:** a playhead or date marker moves and the UI state follows it.
- **Landing:** the marker stops on the outcome date and holds; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** time moves in one direction only.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P321 — Comparison bars / 16:9 master 1920x1080 / calm premium

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P322 — Comparison bars / 16:9 master 1920x1080 / energetic launch

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P323 — Comparison bars / 16:9 master 1920x1080 / technical / developer

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P324 — Comparison bars / 16:9 master 1920x1080 / warm human

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P325 — Comparison bars / 9:16 vertical 1080x1920 / calm premium

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P326 — Comparison bars / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P327 — Comparison bars / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P328 — Comparison bars / 9:16 vertical 1080x1920 / warm human

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P329 — Comparison bars / 1:1 square 1080x1080 / calm premium

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P330 — Comparison bars / 1:1 square 1080x1080 / energetic launch

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P331 — Comparison bars / 1:1 square 1080x1080 / technical / developer

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P332 — Comparison bars / 1:1 square 1080x1080 / warm human

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P333 — Comparison bars / 4:5 portrait 1080x1350 / calm premium

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P334 — Comparison bars / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P335 — Comparison bars / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P336 — Comparison bars / 4:5 portrait 1080x1350 / warm human

- **Staging:** two bars grow to supplied values with labels attached to the bars themselves.
- **Landing:** the difference is readable without a legend hunt; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** axis starts at zero unless the chart type forbids it.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P337 — Checklist completion / 16:9 master 1920x1080 / calm premium

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P338 — Checklist completion / 16:9 master 1920x1080 / energetic launch

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P339 — Checklist completion / 16:9 master 1920x1080 / technical / developer

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P340 — Checklist completion / 16:9 master 1920x1080 / warm human

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P341 — Checklist completion / 9:16 vertical 1080x1920 / calm premium

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P342 — Checklist completion / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P343 — Checklist completion / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P344 — Checklist completion / 9:16 vertical 1080x1920 / warm human

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P345 — Checklist completion / 1:1 square 1080x1080 / calm premium

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P346 — Checklist completion / 1:1 square 1080x1080 / energetic launch

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P347 — Checklist completion / 1:1 square 1080x1080 / technical / developer

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P348 — Checklist completion / 1:1 square 1080x1080 / warm human

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P349 — Checklist completion / 4:5 portrait 1080x1350 / calm premium

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P350 — Checklist completion / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P351 — Checklist completion / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P352 — Checklist completion / 4:5 portrait 1080x1350 / warm human

- **Staging:** items check off in sequence, each check a small landing.
- **Landing:** the final item checks and the list exhales (spacing relaxes); hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** checks are earned by shown actions where possible.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P353 — Handoff / 16:9 master 1920x1080 / calm premium

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P354 — Handoff / 16:9 master 1920x1080 / energetic launch

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P355 — Handoff / 16:9 master 1920x1080 / technical / developer

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P356 — Handoff / 16:9 master 1920x1080 / warm human

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P357 — Handoff / 9:16 vertical 1080x1920 / calm premium

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P358 — Handoff / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P359 — Handoff / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P360 — Handoff / 9:16 vertical 1080x1920 / warm human

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P361 — Handoff / 1:1 square 1080x1080 / calm premium

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P362 — Handoff / 1:1 square 1080x1080 / energetic launch

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P363 — Handoff / 1:1 square 1080x1080 / technical / developer

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P364 — Handoff / 1:1 square 1080x1080 / warm human

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P365 — Handoff / 4:5 portrait 1080x1350 / calm premium

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P366 — Handoff / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P367 — Handoff / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P368 — Handoff / 4:5 portrait 1080x1350 / warm human

- **Staging:** the protagonist passes an object to a second character, avatar, or surface.
- **Landing:** the receiver acts on it immediately; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the pass is shown, not implied by a cut.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P369 — Quiet close / 16:9 master 1920x1080 / calm premium

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P370 — Quiet close / 16:9 master 1920x1080 / energetic launch

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P371 — Quiet close / 16:9 master 1920x1080 / technical / developer

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P372 — Quiet close / 16:9 master 1920x1080 / warm human

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 16:9 master 1920x1080 — wide staging, protagonist travels horizontally, type left or centre. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P373 — Quiet close / 9:16 vertical 1080x1920 / calm premium

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P374 — Quiet close / 9:16 vertical 1080x1920 / energetic launch

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P375 — Quiet close / 9:16 vertical 1080x1920 / technical / developer

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P376 — Quiet close / 9:16 vertical 1080x1920 / warm human

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 9:16 vertical 1080x1920 — stack vertically, type in upper third, UI plane narrower and taller, safe zones top/bottom. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P377 — Quiet close / 1:1 square 1080x1080 / calm premium

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P378 — Quiet close / 1:1 square 1080x1080 / energetic launch

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P379 — Quiet close / 1:1 square 1080x1080 / technical / developer

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P380 — Quiet close / 1:1 square 1080x1080 / warm human

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 1:1 square 1080x1080 — centre-weighted composition, shorter travel distances, larger type relative to frame. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P381 — Quiet close / 4:5 portrait 1080x1350 / calm premium

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** calm premium — slow push-ins, 500-800ms entrances, generous holds, sparse SFX.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P382 — Quiet close / 4:5 portrait 1080x1350 / energetic launch

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** energetic launch — 350-500ms entrances, tighter holds, more frequent morph peaks, still no bounce on type.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P383 — Quiet close / 4:5 portrait 1080x1350 / technical / developer

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** technical / developer — monospace accents, diagram-forward, precise grid, minimal glow.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
  protagonist continuity with the previous beat's final frame.

### P384 — Quiet close / 4:5 portrait 1080x1350 / warm human

- **Staging:** motion decays to micro-drift, accent colour remains, everything else dims.
- **Landing:** final frame is a poster: readable frozen; hold 600-1400ms (logo/close beats hold longest).
- **Format:** 4:5 portrait 1080x1350 — near-square staging, type above UI, protagonist path mostly vertical. Recompose; never centre-crop another format into this one.
- **Tone:** warm human — rounder shapes, slightly slower settles, warmer neutrals, one accent still.
- **Motion:** entrance 350-800ms ease-out (power3.out default), exit 50-250ms
  directional toward the next beat's focus; morph/shared-element into the next
  beat unless this is a pre-listed hard cut.
- **Truth check:** the last frame works as a thumbnail without explanation.
- **Sound:** at most one SFX, on the landing/morph peak; silence is acceptable.
- **Verify:** extract frames at entrance start, landing, and hold end; confirm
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
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X003 — feature parade in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X004 — feature parade in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X005 — feature parade in morph
Instruction: "Beat [morph] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X006 — feature parade in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X007 — feature parade in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X008 — feature parade in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X009 — feature parade in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X010 — feature parade in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X011 — feature parade in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X012 — feature parade in world flip
Instruction: "Beat [world flip] at [timestamp] shows feature parade. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for feature parade; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X013 — invented metric in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X014 — invented metric in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X015 — invented metric in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X016 — invented metric in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X017 — invented metric in morph
Instruction: "Beat [morph] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X018 — invented metric in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X019 — invented metric in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X020 — invented metric in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X021 — invented metric in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X022 — invented metric in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X023 — invented metric in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X024 — invented metric in world flip
Instruction: "Beat [world flip] at [timestamp] shows invented metric. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for invented metric; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X025 — hallucinated UI in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X026 — hallucinated UI in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X027 — hallucinated UI in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X028 — hallucinated UI in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X029 — hallucinated UI in morph
Instruction: "Beat [morph] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X030 — hallucinated UI in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X031 — hallucinated UI in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X032 — hallucinated UI in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X033 — hallucinated UI in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X034 — hallucinated UI in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X035 — hallucinated UI in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X036 — hallucinated UI in world flip
Instruction: "Beat [world flip] at [timestamp] shows hallucinated UI. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for hallucinated UI; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X037 — constant medium motion in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X038 — constant medium motion in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X039 — constant medium motion in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X040 — constant medium motion in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X041 — constant medium motion in morph
Instruction: "Beat [morph] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X042 — constant medium motion in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X043 — constant medium motion in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X044 — constant medium motion in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X045 — constant medium motion in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X046 — constant medium motion in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X047 — constant medium motion in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X048 — constant medium motion in world flip
Instruction: "Beat [world flip] at [timestamp] shows constant medium motion. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for constant medium motion; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X049 — fade-only exits in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X050 — fade-only exits in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X051 — fade-only exits in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X052 — fade-only exits in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X053 — fade-only exits in morph
Instruction: "Beat [morph] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X054 — fade-only exits in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X055 — fade-only exits in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X056 — fade-only exits in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X057 — fade-only exits in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X058 — fade-only exits in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X059 — fade-only exits in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X060 — fade-only exits in world flip
Instruction: "Beat [world flip] at [timestamp] shows fade-only exits. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for fade-only exits; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X061 — bounce type in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X062 — bounce type in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X063 — bounce type in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X064 — bounce type in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X065 — bounce type in morph
Instruction: "Beat [morph] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X066 — bounce type in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X067 — bounce type in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X068 — bounce type in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X069 — bounce type in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X070 — bounce type in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X071 — bounce type in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X072 — bounce type in world flip
Instruction: "Beat [world flip] at [timestamp] shows bounce type. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for bounce type; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X073 — SFX spam in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X074 — SFX spam in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X075 — SFX spam in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X076 — SFX spam in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X077 — SFX spam in morph
Instruction: "Beat [morph] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X078 — SFX spam in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X079 — SFX spam in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X080 — SFX spam in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X081 — SFX spam in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X082 — SFX spam in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X083 — SFX spam in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X084 — SFX spam in world flip
Instruction: "Beat [world flip] at [timestamp] shows SFX spam. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for SFX spam; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X085 — random music in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X086 — random music in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X087 — random music in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X088 — random music in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X089 — random music in morph
Instruction: "Beat [morph] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X090 — random music in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X091 — random music in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X092 — random music in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X093 — random music in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X094 — random music in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X095 — random music in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X096 — random music in world flip
Instruction: "Beat [world flip] at [timestamp] shows random music. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for random music; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X097 — rainbow palette in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X098 — rainbow palette in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X099 — rainbow palette in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X100 — rainbow palette in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X101 — rainbow palette in morph
Instruction: "Beat [morph] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X102 — rainbow palette in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X103 — rainbow palette in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X104 — rainbow palette in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X105 — rainbow palette in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X106 — rainbow palette in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X107 — rainbow palette in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X108 — rainbow palette in world flip
Instruction: "Beat [world flip] at [timestamp] shows rainbow palette. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for rainbow palette; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X109 — centre-cropped format in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X110 — centre-cropped format in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X111 — centre-cropped format in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X112 — centre-cropped format in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X113 — centre-cropped format in morph
Instruction: "Beat [morph] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X114 — centre-cropped format in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X115 — centre-cropped format in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X116 — centre-cropped format in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X117 — centre-cropped format in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X118 — centre-cropped format in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X119 — centre-cropped format in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X120 — centre-cropped format in world flip
Instruction: "Beat [world flip] at [timestamp] shows centre-cropped format. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for centre-cropped format; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X121 — text wall in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X122 — text wall in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X123 — text wall in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X124 — text wall in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X125 — text wall in morph
Instruction: "Beat [morph] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X126 — text wall in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X127 — text wall in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X128 — text wall in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X129 — text wall in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X130 — text wall in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X131 — text wall in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X132 — text wall in world flip
Instruction: "Beat [world flip] at [timestamp] shows text wall. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for text wall; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X133 — logo-first opening in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X134 — logo-first opening in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X135 — logo-first opening in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X136 — logo-first opening in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X137 — logo-first opening in morph
Instruction: "Beat [morph] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X138 — logo-first opening in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X139 — logo-first opening in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X140 — logo-first opening in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X141 — logo-first opening in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X142 — logo-first opening in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X143 — logo-first opening in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X144 — logo-first opening in world flip
Instruction: "Beat [world flip] at [timestamp] shows logo-first opening. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for logo-first opening; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X145 — unreadable hold in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X146 — unreadable hold in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X147 — unreadable hold in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X148 — unreadable hold in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X149 — unreadable hold in morph
Instruction: "Beat [morph] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X150 — unreadable hold in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X151 — unreadable hold in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X152 — unreadable hold in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X153 — unreadable hold in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X154 — unreadable hold in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X155 — unreadable hold in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X156 — unreadable hold in world flip
Instruction: "Beat [world flip] at [timestamp] shows unreadable hold. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for unreadable hold; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X157 — teleporting cursor in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X158 — teleporting cursor in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X159 — teleporting cursor in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X160 — teleporting cursor in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X161 — teleporting cursor in morph
Instruction: "Beat [morph] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X162 — teleporting cursor in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X163 — teleporting cursor in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X164 — teleporting cursor in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X165 — teleporting cursor in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X166 — teleporting cursor in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X167 — teleporting cursor in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X168 — teleporting cursor in world flip
Instruction: "Beat [world flip] at [timestamp] shows teleporting cursor. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for teleporting cursor; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X169 — flat screenshot in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X170 — flat screenshot in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X171 — flat screenshot in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X172 — flat screenshot in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X173 — flat screenshot in morph
Instruction: "Beat [morph] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X174 — flat screenshot in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X175 — flat screenshot in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X176 — flat screenshot in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X177 — flat screenshot in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X178 — flat screenshot in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X179 — flat screenshot in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X180 — flat screenshot in world flip
Instruction: "Beat [world flip] at [timestamp] shows flat screenshot. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for flat screenshot; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X181 — glow overlay in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X182 — glow overlay in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X183 — glow overlay in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X184 — glow overlay in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X185 — glow overlay in morph
Instruction: "Beat [morph] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X186 — glow overlay in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X187 — glow overlay in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X188 — glow overlay in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X189 — glow overlay in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X190 — glow overlay in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X191 — glow overlay in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X192 — glow overlay in world flip
Instruction: "Beat [world flip] at [timestamp] shows glow overlay. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for glow overlay; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X193 — duration creep in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X194 — duration creep in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X195 — duration creep in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X196 — duration creep in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X197 — duration creep in morph
Instruction: "Beat [morph] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X198 — duration creep in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X199 — duration creep in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X200 — duration creep in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X201 — duration creep in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X202 — duration creep in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X203 — duration creep in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X204 — duration creep in world flip
Instruction: "Beat [world flip] at [timestamp] shows duration creep. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for duration creep; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X205 — locked-beat drift in chaos opening
Instruction: "Beat [chaos opening] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X206 — locked-beat drift in claim headline
Instruction: "Beat [claim headline] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X207 — locked-beat drift in UI reveal
Instruction: "Beat [UI reveal] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X208 — locked-beat drift in cursor task
Instruction: "Beat [cursor task] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X209 — locked-beat drift in morph
Instruction: "Beat [morph] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X210 — locked-beat drift in counter proof
Instruction: "Beat [counter proof] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X211 — locked-beat drift in diagram build
Instruction: "Beat [diagram build] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X212 — locked-beat drift in approval flow
Instruction: "Beat [approval flow] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X213 — locked-beat drift in scale-out
Instruction: "Beat [scale-out] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X214 — locked-beat drift in logo lockup
Instruction: "Beat [logo lockup] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X215 — locked-beat drift in quiet close
Instruction: "Beat [quiet close] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.

### X216 — locked-beat drift in world flip
Instruction: "Beat [world flip] at [timestamp] shows locked-beat drift. Change only this:
[state the required staging/timing in numbers — entrance 350-800ms ease-out,
exit 50-250ms directional, claim hold >=600ms, one accent, morph transition].
Locked beats unchanged. Report diff list, new duration, loudness if audio
touched, and frames for this beat plus neighbours. Do not publish/send."
Critic re-check: rubric line for locked-beat drift; protagonist continuity across the
beat boundary; final-frame poster test unaffected.


## Appendix B: brief examples by project type, format, audience

Fill truth pack and beat sheet before sending; include the negative list and approval gate verbatim.

### Brief 001 — launch film / 16:9 1920x1080 / founders
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 002 — launch film / 16:9 1920x1080 / operators
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 003 — launch film / 16:9 1920x1080 / developers
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 004 — launch film / 16:9 1920x1080 / end users
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 005 — launch film / 9:16 1080x1920 / founders
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 006 — launch film / 9:16 1080x1920 / operators
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 007 — launch film / 9:16 1080x1920 / developers
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 008 — launch film / 9:16 1080x1920 / end users
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 009 — launch film / 1:1 1080x1080 / founders
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 010 — launch film / 1:1 1080x1080 / operators
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 011 — launch film / 1:1 1080x1080 / developers
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 012 — launch film / 1:1 1080x1080 / end users
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 013 — product demo / 16:9 1920x1080 / founders
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 014 — product demo / 16:9 1920x1080 / operators
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 015 — product demo / 16:9 1920x1080 / developers
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 016 — product demo / 16:9 1920x1080 / end users
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 017 — product demo / 9:16 1080x1920 / founders
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 018 — product demo / 9:16 1080x1920 / operators
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 019 — product demo / 9:16 1080x1920 / developers
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 020 — product demo / 9:16 1080x1920 / end users
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 021 — product demo / 1:1 1080x1080 / founders
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 022 — product demo / 1:1 1080x1080 / operators
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 023 — product demo / 1:1 1080x1080 / developers
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 024 — product demo / 1:1 1080x1080 / end users
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 025 — hero loop / 16:9 1920x1080 / founders
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 026 — hero loop / 16:9 1920x1080 / operators
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 027 — hero loop / 16:9 1920x1080 / developers
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 028 — hero loop / 16:9 1920x1080 / end users
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 029 — hero loop / 9:16 1080x1920 / founders
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 030 — hero loop / 9:16 1080x1920 / operators
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 031 — hero loop / 9:16 1080x1920 / developers
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 032 — hero loop / 9:16 1080x1920 / end users
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 033 — hero loop / 1:1 1080x1080 / founders
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 034 — hero loop / 1:1 1080x1080 / operators
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 035 — hero loop / 1:1 1080x1080 / developers
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 036 — hero loop / 1:1 1080x1080 / end users
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 037 — explainer / 16:9 1920x1080 / founders
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 038 — explainer / 16:9 1920x1080 / operators
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 039 — explainer / 16:9 1920x1080 / developers
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 040 — explainer / 16:9 1920x1080 / end users
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 041 — explainer / 9:16 1080x1920 / founders
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 042 — explainer / 9:16 1080x1920 / operators
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 043 — explainer / 9:16 1080x1920 / developers
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 044 — explainer / 9:16 1080x1920 / end users
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 045 — explainer / 1:1 1080x1080 / founders
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 046 — explainer / 1:1 1080x1080 / operators
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 047 — explainer / 1:1 1080x1080 / developers
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 048 — explainer / 1:1 1080x1080 / end users
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 049 — social cut-down / 16:9 1920x1080 / founders
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 050 — social cut-down / 16:9 1920x1080 / operators
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 051 — social cut-down / 16:9 1920x1080 / developers
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 052 — social cut-down / 16:9 1920x1080 / end users
DELIVERABLE: [duration ceiling]s, 16:9 1920x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 053 — social cut-down / 9:16 1080x1920 / founders
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 054 — social cut-down / 9:16 1080x1920 / operators
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 055 — social cut-down / 9:16 1080x1920 / developers
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 056 — social cut-down / 9:16 1080x1920 / end users
DELIVERABLE: [duration ceiling]s, 9:16 1080x1920, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 057 — social cut-down / 1:1 1080x1080 / founders
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience founders.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 058 — social cut-down / 1:1 1080x1080 / operators
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience operators.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 059 — social cut-down / 1:1 1080x1080 / developers
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience developers.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.

### Brief 060 — social cut-down / 1:1 1080x1080 / end users
DELIVERABLE: [duration ceiling]s, 1:1 1080x1080, [fps]fps, placement [..], audience end users.
STORY (one sentence): [persona] does [task] and reaches [outcome].
TRUTH PACK: [verified claims, UI captures, verbatim copy]. Not in pack = does not exist.
BEATS: numbered, seconds per beat, on-screen text verbatim, protagonist path.
VISUAL: one accent hex, neutrals, typeface, dark/light world.
MOTION: entrances 350-800ms ease-out; exits 50-250ms; claim holds >=600ms;
morph transitions; hard cuts pre-listed (max 5).
SOUND: SFX peaks/clicks/landings/logo only; no music unless licensed+supplied;
-14 LUFS, TP <= -1 dBTP.
VERIFY: contact sheet + loudness + duration + critic rubric pass.
GATE: prepare export; never publish/upload/send without explicit approval.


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

### 009 — comprehension / viewer retells story in one sentence / UI reveal / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 010 — comprehension / viewer retells story in one sentence / cursor task / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 011 — comprehension / viewer retells story in one sentence / cursor task / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 012 — comprehension / viewer retells story in one sentence / cursor task / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 013 — comprehension / viewer retells story in one sentence / morph / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 014 — comprehension / viewer retells story in one sentence / morph / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 015 — comprehension / viewer retells story in one sentence / morph / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 016 — comprehension / viewer retells story in one sentence / counter proof / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 017 — comprehension / viewer retells story in one sentence / counter proof / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 018 — comprehension / viewer retells story in one sentence / counter proof / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 019 — comprehension / viewer retells story in one sentence / diagram build / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 020 — comprehension / viewer retells story in one sentence / diagram build / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 021 — comprehension / viewer retells story in one sentence / diagram build / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 022 — comprehension / viewer retells story in one sentence / approval flow / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 023 — comprehension / viewer retells story in one sentence / approval flow / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 024 — comprehension / viewer retells story in one sentence / approval flow / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 025 — comprehension / viewer retells story in one sentence / scale-out / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 026 — comprehension / viewer retells story in one sentence / scale-out / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 027 — comprehension / viewer retells story in one sentence / scale-out / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 028 — comprehension / viewer retells story in one sentence / logo lockup / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 029 — comprehension / viewer retells story in one sentence / logo lockup / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 030 — comprehension / viewer retells story in one sentence / logo lockup / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 031 — comprehension / viewer retells story in one sentence / quiet close / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 032 — comprehension / viewer retells story in one sentence / quiet close / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 033 — comprehension / viewer retells story in one sentence / quiet close / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 034 — comprehension / viewer retells story in one sentence / world flip / zero score
Rubric: comprehension — viewer retells story in one sentence. Severity: zero score. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 035 — comprehension / viewer retells story in one sentence / world flip / partial
Rubric: comprehension — viewer retells story in one sentence. Severity: partial. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 036 — comprehension / viewer retells story in one sentence / world flip / pass
Rubric: comprehension — viewer retells story in one sentence. Severity: pass. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 037 — product truth / every claim supplied or labelled illustrative / chaos opening / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 038 — product truth / every claim supplied or labelled illustrative / chaos opening / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 039 — product truth / every claim supplied or labelled illustrative / chaos opening / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 040 — product truth / every claim supplied or labelled illustrative / claim headline / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 041 — product truth / every claim supplied or labelled illustrative / claim headline / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 042 — product truth / every claim supplied or labelled illustrative / claim headline / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 043 — product truth / every claim supplied or labelled illustrative / UI reveal / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 044 — product truth / every claim supplied or labelled illustrative / UI reveal / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 045 — product truth / every claim supplied or labelled illustrative / UI reveal / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 046 — product truth / every claim supplied or labelled illustrative / cursor task / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 047 — product truth / every claim supplied or labelled illustrative / cursor task / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 048 — product truth / every claim supplied or labelled illustrative / cursor task / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 049 — product truth / every claim supplied or labelled illustrative / morph / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 050 — product truth / every claim supplied or labelled illustrative / morph / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 051 — product truth / every claim supplied or labelled illustrative / morph / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 052 — product truth / every claim supplied or labelled illustrative / counter proof / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 053 — product truth / every claim supplied or labelled illustrative / counter proof / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 054 — product truth / every claim supplied or labelled illustrative / counter proof / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 055 — product truth / every claim supplied or labelled illustrative / diagram build / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 056 — product truth / every claim supplied or labelled illustrative / diagram build / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 057 — product truth / every claim supplied or labelled illustrative / diagram build / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 058 — product truth / every claim supplied or labelled illustrative / approval flow / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 059 — product truth / every claim supplied or labelled illustrative / approval flow / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 060 — product truth / every claim supplied or labelled illustrative / approval flow / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 061 — product truth / every claim supplied or labelled illustrative / scale-out / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 062 — product truth / every claim supplied or labelled illustrative / scale-out / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 063 — product truth / every claim supplied or labelled illustrative / scale-out / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 064 — product truth / every claim supplied or labelled illustrative / logo lockup / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 065 — product truth / every claim supplied or labelled illustrative / logo lockup / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 066 — product truth / every claim supplied or labelled illustrative / logo lockup / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 067 — product truth / every claim supplied or labelled illustrative / quiet close / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 068 — product truth / every claim supplied or labelled illustrative / quiet close / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 069 — product truth / every claim supplied or labelled illustrative / quiet close / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 070 — product truth / every claim supplied or labelled illustrative / world flip / zero score
Rubric: product truth — every claim supplied or labelled illustrative. Severity: zero score. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 071 — product truth / every claim supplied or labelled illustrative / world flip / partial
Rubric: product truth — every claim supplied or labelled illustrative. Severity: partial. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 072 — product truth / every claim supplied or labelled illustrative / world flip / pass
Rubric: product truth — every claim supplied or labelled illustrative. Severity: pass. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 073 — continuity / one protagonist, continuous path, no teleports / chaos opening / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 074 — continuity / one protagonist, continuous path, no teleports / chaos opening / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 075 — continuity / one protagonist, continuous path, no teleports / chaos opening / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 076 — continuity / one protagonist, continuous path, no teleports / claim headline / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 077 — continuity / one protagonist, continuous path, no teleports / claim headline / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 078 — continuity / one protagonist, continuous path, no teleports / claim headline / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 079 — continuity / one protagonist, continuous path, no teleports / UI reveal / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 080 — continuity / one protagonist, continuous path, no teleports / UI reveal / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 081 — continuity / one protagonist, continuous path, no teleports / UI reveal / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 082 — continuity / one protagonist, continuous path, no teleports / cursor task / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 083 — continuity / one protagonist, continuous path, no teleports / cursor task / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 084 — continuity / one protagonist, continuous path, no teleports / cursor task / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 085 — continuity / one protagonist, continuous path, no teleports / morph / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 086 — continuity / one protagonist, continuous path, no teleports / morph / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 087 — continuity / one protagonist, continuous path, no teleports / morph / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 088 — continuity / one protagonist, continuous path, no teleports / counter proof / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 089 — continuity / one protagonist, continuous path, no teleports / counter proof / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 090 — continuity / one protagonist, continuous path, no teleports / counter proof / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 091 — continuity / one protagonist, continuous path, no teleports / diagram build / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 092 — continuity / one protagonist, continuous path, no teleports / diagram build / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 093 — continuity / one protagonist, continuous path, no teleports / diagram build / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 094 — continuity / one protagonist, continuous path, no teleports / approval flow / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 095 — continuity / one protagonist, continuous path, no teleports / approval flow / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 096 — continuity / one protagonist, continuous path, no teleports / approval flow / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 097 — continuity / one protagonist, continuous path, no teleports / scale-out / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 098 — continuity / one protagonist, continuous path, no teleports / scale-out / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 099 — continuity / one protagonist, continuous path, no teleports / scale-out / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 100 — continuity / one protagonist, continuous path, no teleports / logo lockup / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 101 — continuity / one protagonist, continuous path, no teleports / logo lockup / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 102 — continuity / one protagonist, continuous path, no teleports / logo lockup / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 103 — continuity / one protagonist, continuous path, no teleports / quiet close / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 104 — continuity / one protagonist, continuous path, no teleports / quiet close / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 105 — continuity / one protagonist, continuous path, no teleports / quiet close / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 106 — continuity / one protagonist, continuous path, no teleports / world flip / zero score
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: zero score. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 107 — continuity / one protagonist, continuous path, no teleports / world flip / partial
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: partial. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 108 — continuity / one protagonist, continuous path, no teleports / world flip / pass
Rubric: continuity — one protagonist, continuous path, no teleports. Severity: pass. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 109 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / chaos opening / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 110 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / chaos opening / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 111 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / chaos opening / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 112 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / claim headline / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 113 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / claim headline / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 114 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / claim headline / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 115 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / UI reveal / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 116 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / UI reveal / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 117 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / UI reveal / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 118 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / cursor task / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 119 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / cursor task / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 120 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / cursor task / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 121 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / morph / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 122 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / morph / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 123 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / morph / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 124 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / counter proof / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 125 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / counter proof / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 126 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / counter proof / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 127 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / diagram build / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 128 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / diagram build / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 129 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / diagram build / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 130 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / approval flow / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 131 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / approval flow / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 132 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / approval flow / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 133 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / scale-out / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 134 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / scale-out / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 135 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / scale-out / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 136 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / logo lockup / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 137 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / logo lockup / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 138 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / logo lockup / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 139 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / quiet close / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 140 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / quiet close / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 141 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / quiet close / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 142 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / world flip / zero score
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: zero score. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 143 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / world flip / partial
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: partial. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 144 — timing / claim holds >=600ms, exits 50-250ms, entrances 350-800ms / world flip / pass
Rubric: timing — claim holds >=600ms, exits 50-250ms, entrances 350-800ms. Severity: pass. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 145 — restraint / removing any effect would hurt clarity / chaos opening / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 146 — restraint / removing any effect would hurt clarity / chaos opening / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 147 — restraint / removing any effect would hurt clarity / chaos opening / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 148 — restraint / removing any effect would hurt clarity / claim headline / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 149 — restraint / removing any effect would hurt clarity / claim headline / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 150 — restraint / removing any effect would hurt clarity / claim headline / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 151 — restraint / removing any effect would hurt clarity / UI reveal / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 152 — restraint / removing any effect would hurt clarity / UI reveal / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 153 — restraint / removing any effect would hurt clarity / UI reveal / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 154 — restraint / removing any effect would hurt clarity / cursor task / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 155 — restraint / removing any effect would hurt clarity / cursor task / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 156 — restraint / removing any effect would hurt clarity / cursor task / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 157 — restraint / removing any effect would hurt clarity / morph / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 158 — restraint / removing any effect would hurt clarity / morph / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 159 — restraint / removing any effect would hurt clarity / morph / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 160 — restraint / removing any effect would hurt clarity / counter proof / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 161 — restraint / removing any effect would hurt clarity / counter proof / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 162 — restraint / removing any effect would hurt clarity / counter proof / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 163 — restraint / removing any effect would hurt clarity / diagram build / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 164 — restraint / removing any effect would hurt clarity / diagram build / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 165 — restraint / removing any effect would hurt clarity / diagram build / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 166 — restraint / removing any effect would hurt clarity / approval flow / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 167 — restraint / removing any effect would hurt clarity / approval flow / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 168 — restraint / removing any effect would hurt clarity / approval flow / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 169 — restraint / removing any effect would hurt clarity / scale-out / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 170 — restraint / removing any effect would hurt clarity / scale-out / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 171 — restraint / removing any effect would hurt clarity / scale-out / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 172 — restraint / removing any effect would hurt clarity / logo lockup / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 173 — restraint / removing any effect would hurt clarity / logo lockup / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 174 — restraint / removing any effect would hurt clarity / logo lockup / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 175 — restraint / removing any effect would hurt clarity / quiet close / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 176 — restraint / removing any effect would hurt clarity / quiet close / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 177 — restraint / removing any effect would hurt clarity / quiet close / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 178 — restraint / removing any effect would hurt clarity / world flip / zero score
Rubric: restraint — removing any effect would hurt clarity. Severity: zero score. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 179 — restraint / removing any effect would hurt clarity / world flip / partial
Rubric: restraint — removing any effect would hurt clarity. Severity: partial. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 180 — restraint / removing any effect would hurt clarity / world flip / pass
Rubric: restraint — removing any effect would hurt clarity. Severity: pass. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 181 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / chaos opening / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 182 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / chaos opening / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 183 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / chaos opening / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 184 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / claim headline / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 185 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / claim headline / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 186 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / claim headline / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 187 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / UI reveal / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 188 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / UI reveal / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 189 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / UI reveal / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 190 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / cursor task / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 191 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / cursor task / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 192 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / cursor task / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 193 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / morph / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 194 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / morph / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 195 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / morph / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 196 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / counter proof / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 197 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / counter proof / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 198 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / counter proof / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 199 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / diagram build / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 200 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / diagram build / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 201 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / diagram build / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 202 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / approval flow / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 203 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / approval flow / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 204 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / approval flow / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 205 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / scale-out / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 206 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / scale-out / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 207 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / scale-out / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 208 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / logo lockup / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 209 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / logo lockup / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 210 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / logo lockup / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 211 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / quiet close / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 212 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / quiet close / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 213 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / quiet close / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 214 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / world flip / zero score
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: zero score. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 215 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / world flip / partial
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: partial. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 216 — sound / SFX on peaks only, -14 LUFS, TP <= -1 dBTP / world flip / pass
Rubric: sound — SFX on peaks only, -14 LUFS, TP <= -1 dBTP. Severity: pass. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 217 — final frame / poster/thumbnail readable frozen / chaos opening / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 218 — final frame / poster/thumbnail readable frozen / chaos opening / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 219 — final frame / poster/thumbnail readable frozen / chaos opening / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the chaos opening beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 220 — final frame / poster/thumbnail readable frozen / claim headline / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 221 — final frame / poster/thumbnail readable frozen / claim headline / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 222 — final frame / poster/thumbnail readable frozen / claim headline / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the claim headline beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 223 — final frame / poster/thumbnail readable frozen / UI reveal / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 224 — final frame / poster/thumbnail readable frozen / UI reveal / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 225 — final frame / poster/thumbnail readable frozen / UI reveal / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the UI reveal beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 226 — final frame / poster/thumbnail readable frozen / cursor task / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 227 — final frame / poster/thumbnail readable frozen / cursor task / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 228 — final frame / poster/thumbnail readable frozen / cursor task / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the cursor task beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 229 — final frame / poster/thumbnail readable frozen / morph / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 230 — final frame / poster/thumbnail readable frozen / morph / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 231 — final frame / poster/thumbnail readable frozen / morph / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the morph beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 232 — final frame / poster/thumbnail readable frozen / counter proof / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 233 — final frame / poster/thumbnail readable frozen / counter proof / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 234 — final frame / poster/thumbnail readable frozen / counter proof / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the counter proof beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 235 — final frame / poster/thumbnail readable frozen / diagram build / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 236 — final frame / poster/thumbnail readable frozen / diagram build / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 237 — final frame / poster/thumbnail readable frozen / diagram build / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the diagram build beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 238 — final frame / poster/thumbnail readable frozen / approval flow / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 239 — final frame / poster/thumbnail readable frozen / approval flow / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 240 — final frame / poster/thumbnail readable frozen / approval flow / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the approval flow beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 241 — final frame / poster/thumbnail readable frozen / scale-out / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 242 — final frame / poster/thumbnail readable frozen / scale-out / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 243 — final frame / poster/thumbnail readable frozen / scale-out / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the scale-out beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 244 — final frame / poster/thumbnail readable frozen / logo lockup / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 245 — final frame / poster/thumbnail readable frozen / logo lockup / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 246 — final frame / poster/thumbnail readable frozen / logo lockup / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the logo lockup beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 247 — final frame / poster/thumbnail readable frozen / quiet close / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 248 — final frame / poster/thumbnail readable frozen / quiet close / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 249 — final frame / poster/thumbnail readable frozen / quiet close / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the quiet close beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 250 — final frame / poster/thumbnail readable frozen / world flip / zero score
Rubric: final frame — poster/thumbnail readable frozen. Severity: zero score. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 251 — final frame / poster/thumbnail readable frozen / world flip / partial
Rubric: final frame — poster/thumbnail readable frozen. Severity: partial. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.

### 252 — final frame / poster/thumbnail readable frozen / world flip / pass
Rubric: final frame — poster/thumbnail readable frozen. Severity: pass. Critic output must cite the timestamp in the world flip beat, quote the rubric line, and propose the smallest fix (one variable). Builder fixes only listed faults, names locked beats, and returns frames for this beat plus neighbours, new duration, and loudness if audio changed. Re-criticise after the fix; two consecutive passes with no zero scores ends the loop. Never let the builder grade its own work in the same context, and never accept adjectives ('premium', 'stunning') in place of measurements.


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

### 009 — round 2: timing / product truth
Focus: round 2: timing, judged on product truth. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 010 — round 2: timing / continuity
Focus: round 2: timing, judged on continuity. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 011 — round 2: timing / timing
Focus: round 2: timing, judged on timing. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 012 — round 2: timing / restraint
Focus: round 2: timing, judged on restraint. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 013 — round 2: timing / sound
Focus: round 2: timing, judged on sound. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 014 — round 2: timing / final frame
Focus: round 2: timing, judged on final frame. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 015 — round 3: polish / comprehension
Focus: round 3: polish, judged on comprehension. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 016 — round 3: polish / product truth
Focus: round 3: polish, judged on product truth. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 017 — round 3: polish / continuity
Focus: round 3: polish, judged on continuity. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 018 — round 3: polish / timing
Focus: round 3: polish, judged on timing. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 019 — round 3: polish / restraint
Focus: round 3: polish, judged on restraint. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 020 — round 3: polish / sound
Focus: round 3: polish, judged on sound. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 021 — round 3: polish / final frame
Focus: round 3: polish, judged on final frame. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 022 — round 4: formats / comprehension
Focus: round 4: formats, judged on comprehension. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 023 — round 4: formats / product truth
Focus: round 4: formats, judged on product truth. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 024 — round 4: formats / continuity
Focus: round 4: formats, judged on continuity. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 025 — round 4: formats / timing
Focus: round 4: formats, judged on timing. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 026 — round 4: formats / restraint
Focus: round 4: formats, judged on restraint. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 027 — round 4: formats / sound
Focus: round 4: formats, judged on sound. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 028 — round 4: formats / final frame
Focus: round 4: formats, judged on final frame. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 029 — final: sound+QC / comprehension
Focus: final: sound+QC, judged on comprehension. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 030 — final: sound+QC / product truth
Focus: final: sound+QC, judged on product truth. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 031 — final: sound+QC / continuity
Focus: final: sound+QC, judged on continuity. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 032 — final: sound+QC / timing
Focus: final: sound+QC, judged on timing. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 033 — final: sound+QC / restraint
Focus: final: sound+QC, judged on restraint. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 034 — final: sound+QC / sound
Focus: final: sound+QC, judged on sound. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.

### 035 — final: sound+QC / final frame
Focus: final: sound+QC, judged on final frame. Send surgical instructions: beat, timestamp, current state, required state in numbers, rubric line. Name locked beats explicitly. Demand a diff report with measurements and frames, not adjectives. Batch only independent changes. If the same fault recurs, the rubric line belongs in the original brief — fix the brief template, not just the film. Approval gate holds every round.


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

### 009 — multi-session / animation
Mode: multi-session, phase: animation. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 010 — multi-session / sound
Mode: multi-session, phase: sound. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 011 — multi-session / formats
Mode: multi-session, phase: formats. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 012 — multi-session / delivery
Mode: multi-session, phase: delivery. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 013 — builder+critic agents / brief
Mode: builder+critic agents, phase: brief. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 014 — builder+critic agents / beat sheet
Mode: builder+critic agents, phase: beat sheet. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 015 — builder+critic agents / animation
Mode: builder+critic agents, phase: animation. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 016 — builder+critic agents / sound
Mode: builder+critic agents, phase: sound. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 017 — builder+critic agents / formats
Mode: builder+critic agents, phase: formats. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 018 — builder+critic agents / delivery
Mode: builder+critic agents, phase: delivery. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 019 — human+agent pair / brief
Mode: human+agent pair, phase: brief. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 020 — human+agent pair / beat sheet
Mode: human+agent pair, phase: beat sheet. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 021 — human+agent pair / animation
Mode: human+agent pair, phase: animation. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 022 — human+agent pair / sound
Mode: human+agent pair, phase: sound. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 023 — human+agent pair / formats
Mode: human+agent pair, phase: formats. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 024 — human+agent pair / delivery
Mode: human+agent pair, phase: delivery. Keep a decision log in the project folder (date, instruction, result, keep/revert), freeze approved beats in writing, and hand over context as files (brief, beat sheet, truth pack, rubric) rather than chat history. Fresh-context critics grade; builders fix listed faults only. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.
