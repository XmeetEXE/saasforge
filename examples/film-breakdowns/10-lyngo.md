# Film breakdown — Lyngo (73.7s, 30fps)

Reference (link only, video not included; rights stay with owners): https://www.youtube.com/watch?v=DvvOLP174v8

Learn the patterns; never copy assets, layouts, copy, logos or UI. Timings are measured from frame analysis at native fps, ±1 frame. Easing names are equivalents inferred from spacing/blur, not project files. Colours read from compressed frames. Audio loudness only where stated; VO/SFX sync unverified unless noted.

- **World:** violet glass, bloom to pale lilac/white
- **Protagonist:** glowing conversation thread + status pills
- **Accent discipline:** violet/indigo glass; red decline / green accept / green slots semantic only
- **Duration / frames:** 73700 ms / ~2211 frames at 30fps (33.3 ms/frame)
- **Beats:** 8 measured beats below

## Essence

Invisible voice product sold by typeset dialogue: 35 seconds of one complete call (identify caller, understand request, check calendar, negotiate Friday 3PM, book, confirm) before brand reveal, then feature montage, trust pills, search-pill CTA, lockup. Proof, brand, features, trust, CTA. Dialogue is typeset as cinema.

## Colour system

Saturated violet/indigo field (deep purple vignette + faint grid) for call act; glassmorphism pills/cards translucent lavender, 1px bright rim, soft outer glow. Semantic only: red decline, green accept, green slot chips/tags, white type. Act change = world inversion dark violet to pale lilac/white via light-bloom wipe (white orb grows from last word). Glow is depth cue; no drop shadows in dark act, light emits.

Rules to extract: one accent owns identity; semantic colour only for state (success/alarm/warning); a warm colour used once in a cool film is a plot event; colour change = state change, never decoration; consistent light direction; glow/glass/gradient is the depth system; background is an actor with slow drift, never frozen, never competing.

## Typography

Dialogue captions word-by-word blur to sharp, 150-250 ms/word paced to speech; speaker label small above; light streak underlines text block. Giant verb type in feature act. No subtitle bar.

General law: kinetic type is the caption. Sentence case, one idea per line, keyword in accent, pain word warm, brand word accent. Arriving text tinted/blurred, settled neutral. Exits blur+drift, tracking-out, shrink-to-corner or camera move, never plain fade alone. Small type + generous negative space = confidence.

## Camera

Slow dolly/pan following the thread: push toward captions, pan right along light-line to next pill, tilt with cards. No shake, no whip except bloom wipe. Calm film (motion-energy mean low); biggest peaks are act changes. Zero holds >=800 ms at near-zero diff: something always drifts (glow pulse, grid light, slow push); stillness faked with micro-motion.

General law: calm camera, energetic objects. Slow push/pull/pan/orbit/tracking, dive to click target, pull back to reveal system. Whip is punctuation. UI planes enter 3D-tilted (perspective ~1200px, rotationY -15..-35deg, rotationX 8-18deg) and correct to front; cards lift toward camera 100-200 ms stagger; exit past camera with blur.

## Sound

Measured -14.18 LUFS, TP -0.40 dBTP: exemplary level. VO/SFX sync not verified from frames, caption pacing assumed speech-synced. Sparse cues: call ring (diegetic, once), status ticks, slot highlight, booking check, bloom riser, CTA click.

## Beat timeline (ms)

| # | Start ms | End ms | Dur ms | % of film | Beat | Visual | Technique (measured) | Typography | Camera | Transition in |
|---|---|---|---|---|---|---|---|---|---|---|

| 1 | 0 | 3500 | 3500 | 4.7% | Incoming call pill + first line | Glass call pill flies in, recedes in 3D, light-line draws out; patient line typesets word by word | Capsule scale/rotate 70-200 ms, name fade ~200 ms, decline pop ~270 ms, avatar+accept ~330 ms, recede rotationY + scale down + drift 400-800 ms settle ~1000 ms; thread line draws ~1300 ms; dialogue 150-250 ms/word, first line ~2000-3500 ms; call-timer HUD pill top-centre sells live call | Dialogue word reveal + speaker label | Push toward caption, thread leads | Pill recede becomes thread origin |
| 2 | 3500 | 12000 | 8500 | 11.5% | Identify + understand status thread | Status pills expand from glowing dot on vertical thread: Identifying Caller to Caller Identified to Understanding Request to Request Understood; calendar card rises, slot chips stagger | Each state 600-900 ms; pill expands from dot, text wipes left to right, check swaps in; calendar blur-rise, chips stagger 100-150 ms, one slot highlights; glass tilted, glow rim | Status pill text; dialogue captions | Pan along thread to next pill | Thread continuity, camera follows line |
| 3 | 12000 | 24000 | 12000 | 16.3% | Negotiation loop repeats grammar | Question caption, Finding Available Slots pill, card, answer caption; Friday 3PM negotiated | Exact grammar repeat: second pass reads faster because system taught; overlap blur 200-400 ms outgoing/incoming | Dialogue + status pills | Dolly/pan thread | Repetition as transition |
| 4 | 24000 | 35300 | 11299 | 15.3% | Booking stack + all set | Booking pills stack on thread (Appointment Booked, Sending Confirmation to Confirmation Sent), checks morph; final line | Pills ~700 ms apart, check morphs; timer HUD completes arc | Status stack + final dialogue | Slow push to final pill | Stack continuity to bloom source |
| 5 | 35300 | 39000 | 3700 | 5.0% | Bloom wipe + brand reveal | White orb grows from last word, whites out frame; 'Meet' blur-rise; giant logo mark scales down from oversize/blur to lockup; wordmark stagger | Bloom 35200-35600 ms (~400 ms); 'Meet' ~350 ms, hold ~700 ms; mark oversize at 36600 ms to lockup ~700 ms ease-out; oversize-to-small = premium confidence | Meet, then wordmark | Locked through bloom | Bloom-orb wipe world inversion |
| 6 | 39000 | 53000 | 14000 | 19.0% | Feature montage giant verbs | BOOKS / CALENDAR / QUERIES / DASHBOARD giant verb type, UI plane flies 3D-tilted, corrects front, exits past camera; labelled cursor drags appointment card | Each feature 3000-4000 ms; plane rotationY -20..-35deg correct to front, cards lift, exit past camera blur; cursor labelled as AI drags card 42000-45000 ms; dashboard fly-in peak 48500 ms | Giant verb + support line | Push/tilt with planes | Plane fly-past continuity |
| 7 | 53000 | 61000 | 8000 | 10.9% | Trust pills brick wall | Three rows empty pill outlines brick pattern; Accurate/Compliant/Secure fill violet one at a time | Fills ~800 ms apart 57500-60500 ms; loading-the-values rhythm; scarcity makes three words a system | Three trust words only | Slow pull to wall | Fill sequence |
| 8 | 61000 | 73700 | 12700 | 17.2% | Focus line + search CTA + lockup | 'Focus on patients, not calls'; search pill morphs magnifier to pill to URL, cursor clicks; logo lockup ~4000 ms dead still | Search morph 64500-66500 ms: magnifier expands, text types, click, content flips to URL magnifier moves right; lockup hold 69500-73700 ms | Claim line, search pill text, wordmark | Locked; pill transforms | Object morph CTA to lockup |

## Beat-by-beat deep notes

### Beat 1: Incoming call pill + first line (0-3500 ms, 3500 ms)

- **What is on screen:** Glass call pill flies in, recedes in 3D, light-line draws out; patient line typesets word by word.
- **Technique / measured timing:** Capsule scale/rotate 70-200 ms, name fade ~200 ms, decline pop ~270 ms, avatar+accept ~330 ms, recede rotationY + scale down + drift 400-800 ms settle ~1000 ms; thread line draws ~1300 ms; dialogue 150-250 ms/word, first line ~2000-3500 ms; call-timer HUD pill top-centre sells live call.
- **Typography role:** Dialogue word reveal + speaker label.
- **Camera:** Push toward caption, thread leads.
- **Transition in:** Pill recede becomes thread origin.
- **Narrative job:** hook/recognition at 0-5% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 2: Identify + understand status thread (3500-12000 ms, 8500 ms)

- **What is on screen:** Status pills expand from glowing dot on vertical thread: Identifying Caller to Caller Identified to Understanding Request to Request Understood; calendar card rises, slot chips stagger.
- **Technique / measured timing:** Each state 600-900 ms; pill expands from dot, text wipes left to right, check swaps in; calendar blur-rise, chips stagger 100-150 ms, one slot highlights; glass tilted, glow rim.
- **Typography role:** Status pill text; dialogue captions.
- **Camera:** Pan along thread to next pill.
- **Transition in:** Thread continuity, camera follows line.
- **Narrative job:** claim, demonstration or proof at 5-16% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 3: Negotiation loop repeats grammar (12000-24000 ms, 12000 ms)

- **What is on screen:** Question caption, Finding Available Slots pill, card, answer caption; Friday 3PM negotiated.
- **Technique / measured timing:** Exact grammar repeat: second pass reads faster because system taught; overlap blur 200-400 ms outgoing/incoming.
- **Typography role:** Dialogue + status pills.
- **Camera:** Dolly/pan thread.
- **Transition in:** Repetition as transition.
- **Narrative job:** claim, demonstration or proof at 16-33% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 4: Booking stack + all set (24000-35300 ms, 11300 ms)

- **What is on screen:** Booking pills stack on thread (Appointment Booked, Sending Confirmation to Confirmation Sent), checks morph; final line.
- **Technique / measured timing:** Pills ~700 ms apart, check morphs; timer HUD completes arc.
- **Typography role:** Status stack + final dialogue.
- **Camera:** Slow push to final pill.
- **Transition in:** Stack continuity to bloom source.
- **Narrative job:** claim, demonstration or proof at 33-48% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 5: Bloom wipe + brand reveal (35300-39000 ms, 3700 ms)

- **What is on screen:** White orb grows from last word, whites out frame; 'Meet' blur-rise; giant logo mark scales down from oversize/blur to lockup; wordmark stagger.
- **Technique / measured timing:** Bloom 35200-35600 ms (~400 ms); 'Meet' ~350 ms, hold ~700 ms; mark oversize at 36600 ms to lockup ~700 ms ease-out; oversize-to-small = premium confidence.
- **Typography role:** Meet, then wordmark.
- **Camera:** Locked through bloom.
- **Transition in:** Bloom-orb wipe world inversion.
- **Narrative job:** claim, demonstration or proof at 48-53% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 6: Feature montage giant verbs (39000-53000 ms, 14000 ms)

- **What is on screen:** BOOKS / CALENDAR / QUERIES / DASHBOARD giant verb type, UI plane flies 3D-tilted, corrects front, exits past camera; labelled cursor drags appointment card.
- **Technique / measured timing:** Each feature 3000-4000 ms; plane rotationY -20..-35deg correct to front, cards lift, exit past camera blur; cursor labelled as AI drags card 42000-45000 ms; dashboard fly-in peak 48500 ms.
- **Typography role:** Giant verb + support line.
- **Camera:** Push/tilt with planes.
- **Transition in:** Plane fly-past continuity.
- **Narrative job:** claim, demonstration or proof at 53-72% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 7: Trust pills brick wall (53000-61000 ms, 8000 ms)

- **What is on screen:** Three rows empty pill outlines brick pattern; Accurate/Compliant/Secure fill violet one at a time.
- **Technique / measured timing:** Fills ~800 ms apart 57500-60500 ms; loading-the-values rhythm; scarcity makes three words a system.
- **Typography role:** Three trust words only.
- **Camera:** Slow pull to wall.
- **Transition in:** Fill sequence.
- **Narrative job:** claim, demonstration or proof at 72-83% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 8: Focus line + search CTA + lockup (61000-73700 ms, 12700 ms)

- **What is on screen:** 'Focus on patients, not calls'; search pill morphs magnifier to pill to URL, cursor clicks; logo lockup ~4000 ms dead still.
- **Technique / measured timing:** Search morph 64500-66500 ms: magnifier expands, text types, click, content flips to URL magnifier moves right; lockup hold 69500-73700 ms.
- **Typography role:** Claim line, search pill text, wordmark.
- **Camera:** Locked; pill transforms.
- **Transition in:** Object morph CTA to lockup.
- **Narrative job:** lockup/memory at 83-100% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

## Transitions catalogue (this film)

- Beat 1 in: Pill recede becomes thread origin. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 2 in: Thread continuity, camera follows line. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 3 in: Repetition as transition. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 4 in: Stack continuity to bloom source. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 5 in: Bloom-orb wipe world inversion. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 6 in: Plane fly-past continuity. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 7 in: Fill sequence. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 8 in: Object morph CTA to lockup. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.

## Steals (patterns, adapted — never assets)

1. **Sell invisible product by typesetting its output; UI is supporting cast.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
2. **Status-pill thread: AI thinking as vertical checklist on glowing line; each check = dopamine.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
3. **Brand reveal after 35 s of proof; oversize mark shrinks to lockup.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
4. **Bloom-orb wipe from last spoken word into brand act.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
5. **Search-pill CTA physically transforms (magnifier to pill to URL to click).**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
6. **Trust values as filling pills in brick wall of empties.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.

## Anti-steals / honest limits

- Do not copy exact layouts, copy lines, logo forms, UI screens, or 3D hero assets; CSS/GSAP equivalents get close, not identical, for glass phones/mascots/ribbons.
- Timing ±1 frame; easing inferred; small UI text approximate; colours from compressed frames.
- Loudness of references ranged hot in several films; never copy hot peaks. Export ~-14 LUFS, TP ≤ -1 dBTP.
- A pattern that worked for this product category may fail for yours: check protagonist, proof object and audience knowledge before transplanting.

## Frame-by-frame index (derived)

Every native frame, generated by interpolating the measured beat boundaries above. This is a navigation/QC index, **not** per-frame observation: beat assignment is measured ±1 frame, phase/progress inside a beat is derived (entrance <18%, develop/hold 18-78%, payoff/settle 78-92%, exit/overlap >92%). Use it to jump to a frame, plan overlaps, and check spike-and-hold rhythm; verify any single frame against the reference link before claiming it as measured.

| Frame | Time ms | Beat | Phase | Beat progress | Motion class | Continuity element |
|---|---|---|---|---|---|---|

| 0 | 0 | 1. Incoming call pill + first line | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1 | 33 | 1. Incoming call pill + first line | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 2 | 67 | 1. Incoming call pill + first line | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 3 | 100 | 1. Incoming call pill + first line | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 4 | 133 | 1. Incoming call pill + first line | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 5 | 167 | 1. Incoming call pill + first line | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 6 | 200 | 1. Incoming call pill + first line | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 7 | 233 | 1. Incoming call pill + first line | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 8 | 267 | 1. Incoming call pill + first line | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 9 | 300 | 1. Incoming call pill + first line | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 10 | 333 | 1. Incoming call pill + first line | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 11 | 367 | 1. Incoming call pill + first line | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 12 | 400 | 1. Incoming call pill + first line | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 13 | 433 | 1. Incoming call pill + first line | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 14 | 467 | 1. Incoming call pill + first line | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 15 | 500 | 1. Incoming call pill + first line | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 16 | 533 | 1. Incoming call pill + first line | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 17 | 567 | 1. Incoming call pill + first line | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 18 | 600 | 1. Incoming call pill + first line | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 19 | 633 | 1. Incoming call pill + first line | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 20 | 667 | 1. Incoming call pill + first line | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 21 | 700 | 1. Incoming call pill + first line | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 22 | 733 | 1. Incoming call pill + first line | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 23 | 767 | 1. Incoming call pill + first line | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 24 | 800 | 1. Incoming call pill + first line | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 25 | 833 | 1. Incoming call pill + first line | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 26 | 867 | 1. Incoming call pill + first line | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 27 | 900 | 1. Incoming call pill + first line | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 28 | 933 | 1. Incoming call pill + first line | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 29 | 967 | 1. Incoming call pill + first line | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 30 | 1000 | 1. Incoming call pill + first line | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 31 | 1033 | 1. Incoming call pill + first line | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 32 | 1067 | 1. Incoming call pill + first line | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 33 | 1100 | 1. Incoming call pill + first line | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 34 | 1133 | 1. Incoming call pill + first line | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 35 | 1167 | 1. Incoming call pill + first line | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 36 | 1200 | 1. Incoming call pill + first line | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 37 | 1233 | 1. Incoming call pill + first line | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 38 | 1267 | 1. Incoming call pill + first line | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 39 | 1300 | 1. Incoming call pill + first line | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 40 | 1333 | 1. Incoming call pill + first line | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 41 | 1367 | 1. Incoming call pill + first line | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 42 | 1400 | 1. Incoming call pill + first line | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 43 | 1433 | 1. Incoming call pill + first line | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 44 | 1467 | 1. Incoming call pill + first line | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 45 | 1500 | 1. Incoming call pill + first line | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 46 | 1533 | 1. Incoming call pill + first line | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 47 | 1567 | 1. Incoming call pill + first line | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 48 | 1600 | 1. Incoming call pill + first line | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 49 | 1633 | 1. Incoming call pill + first line | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 50 | 1667 | 1. Incoming call pill + first line | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 51 | 1700 | 1. Incoming call pill + first line | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 52 | 1733 | 1. Incoming call pill + first line | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 53 | 1767 | 1. Incoming call pill + first line | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 54 | 1800 | 1. Incoming call pill + first line | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 55 | 1833 | 1. Incoming call pill + first line | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 56 | 1867 | 1. Incoming call pill + first line | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 57 | 1900 | 1. Incoming call pill + first line | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 58 | 1933 | 1. Incoming call pill + first line | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 59 | 1967 | 1. Incoming call pill + first line | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 60 | 2000 | 1. Incoming call pill + first line | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 61 | 2033 | 1. Incoming call pill + first line | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 62 | 2067 | 1. Incoming call pill + first line | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 63 | 2100 | 1. Incoming call pill + first line | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 64 | 2133 | 1. Incoming call pill + first line | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 65 | 2167 | 1. Incoming call pill + first line | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 66 | 2200 | 1. Incoming call pill + first line | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 67 | 2233 | 1. Incoming call pill + first line | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 68 | 2267 | 1. Incoming call pill + first line | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 69 | 2300 | 1. Incoming call pill + first line | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 70 | 2333 | 1. Incoming call pill + first line | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 71 | 2367 | 1. Incoming call pill + first line | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 72 | 2400 | 1. Incoming call pill + first line | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 73 | 2433 | 1. Incoming call pill + first line | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 74 | 2467 | 1. Incoming call pill + first line | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 75 | 2500 | 1. Incoming call pill + first line | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 76 | 2533 | 1. Incoming call pill + first line | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 77 | 2567 | 1. Incoming call pill + first line | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 78 | 2600 | 1. Incoming call pill + first line | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 79 | 2633 | 1. Incoming call pill + first line | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 80 | 2667 | 1. Incoming call pill + first line | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 81 | 2700 | 1. Incoming call pill + first line | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 82 | 2733 | 1. Incoming call pill + first line | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 83 | 2767 | 1. Incoming call pill + first line | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 84 | 2800 | 1. Incoming call pill + first line | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 85 | 2833 | 1. Incoming call pill + first line | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 86 | 2867 | 1. Incoming call pill + first line | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 87 | 2900 | 1. Incoming call pill + first line | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 88 | 2933 | 1. Incoming call pill + first line | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 89 | 2967 | 1. Incoming call pill + first line | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 90 | 3000 | 1. Incoming call pill + first line | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 91 | 3033 | 1. Incoming call pill + first line | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 92 | 3067 | 1. Incoming call pill + first line | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 93 | 3100 | 1. Incoming call pill + first line | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 94 | 3133 | 1. Incoming call pill + first line | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 95 | 3167 | 1. Incoming call pill + first line | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 96 | 3200 | 1. Incoming call pill + first line | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 97 | 3233 | 1. Incoming call pill + first line | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 98 | 3267 | 1. Incoming call pill + first line | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 99 | 3300 | 1. Incoming call pill + first line | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 100 | 3333 | 1. Incoming call pill + first line | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 101 | 3367 | 1. Incoming call pill + first line | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 102 | 3400 | 1. Incoming call pill + first line | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 103 | 3433 | 1. Incoming call pill + first line | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 104 | 3467 | 1. Incoming call pill + first line | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 105 | 3500 | 2. Identify + understand status thread | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 106 | 3533 | 2. Identify + understand status thread | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 107 | 3567 | 2. Identify + understand status thread | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 108 | 3600 | 2. Identify + understand status thread | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 109 | 3633 | 2. Identify + understand status thread | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 110 | 3667 | 2. Identify + understand status thread | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 111 | 3700 | 2. Identify + understand status thread | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 112 | 3733 | 2. Identify + understand status thread | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 113 | 3767 | 2. Identify + understand status thread | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 114 | 3800 | 2. Identify + understand status thread | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 115 | 3833 | 2. Identify + understand status thread | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 116 | 3867 | 2. Identify + understand status thread | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 117 | 3900 | 2. Identify + understand status thread | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 118 | 3933 | 2. Identify + understand status thread | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 119 | 3967 | 2. Identify + understand status thread | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 120 | 4000 | 2. Identify + understand status thread | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 121 | 4033 | 2. Identify + understand status thread | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 122 | 4067 | 2. Identify + understand status thread | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 123 | 4100 | 2. Identify + understand status thread | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 124 | 4133 | 2. Identify + understand status thread | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 125 | 4167 | 2. Identify + understand status thread | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 126 | 4200 | 2. Identify + understand status thread | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 127 | 4233 | 2. Identify + understand status thread | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 128 | 4267 | 2. Identify + understand status thread | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 129 | 4300 | 2. Identify + understand status thread | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 130 | 4333 | 2. Identify + understand status thread | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 131 | 4367 | 2. Identify + understand status thread | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 132 | 4400 | 2. Identify + understand status thread | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 133 | 4433 | 2. Identify + understand status thread | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 134 | 4467 | 2. Identify + understand status thread | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 135 | 4500 | 2. Identify + understand status thread | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 136 | 4533 | 2. Identify + understand status thread | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 137 | 4567 | 2. Identify + understand status thread | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 138 | 4600 | 2. Identify + understand status thread | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 139 | 4633 | 2. Identify + understand status thread | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 140 | 4667 | 2. Identify + understand status thread | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 141 | 4700 | 2. Identify + understand status thread | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 142 | 4733 | 2. Identify + understand status thread | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 143 | 4767 | 2. Identify + understand status thread | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 144 | 4800 | 2. Identify + understand status thread | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 145 | 4833 | 2. Identify + understand status thread | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 146 | 4867 | 2. Identify + understand status thread | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 147 | 4900 | 2. Identify + understand status thread | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 148 | 4933 | 2. Identify + understand status thread | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 149 | 4967 | 2. Identify + understand status thread | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 150 | 5000 | 2. Identify + understand status thread | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 151 | 5033 | 2. Identify + understand status thread | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 152 | 5067 | 2. Identify + understand status thread | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 153 | 5100 | 2. Identify + understand status thread | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 154 | 5133 | 2. Identify + understand status thread | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 155 | 5167 | 2. Identify + understand status thread | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 156 | 5200 | 2. Identify + understand status thread | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 157 | 5233 | 2. Identify + understand status thread | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 158 | 5267 | 2. Identify + understand status thread | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 159 | 5300 | 2. Identify + understand status thread | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 160 | 5333 | 2. Identify + understand status thread | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 161 | 5367 | 2. Identify + understand status thread | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 162 | 5400 | 2. Identify + understand status thread | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 163 | 5433 | 2. Identify + understand status thread | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 164 | 5467 | 2. Identify + understand status thread | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 165 | 5500 | 2. Identify + understand status thread | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 166 | 5533 | 2. Identify + understand status thread | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 167 | 5567 | 2. Identify + understand status thread | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 168 | 5600 | 2. Identify + understand status thread | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 169 | 5633 | 2. Identify + understand status thread | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 170 | 5667 | 2. Identify + understand status thread | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 171 | 5700 | 2. Identify + understand status thread | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 172 | 5733 | 2. Identify + understand status thread | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 173 | 5767 | 2. Identify + understand status thread | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 174 | 5800 | 2. Identify + understand status thread | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 175 | 5833 | 2. Identify + understand status thread | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 176 | 5867 | 2. Identify + understand status thread | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 177 | 5900 | 2. Identify + understand status thread | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 178 | 5933 | 2. Identify + understand status thread | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 179 | 5967 | 2. Identify + understand status thread | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 180 | 6000 | 2. Identify + understand status thread | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 181 | 6033 | 2. Identify + understand status thread | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 182 | 6067 | 2. Identify + understand status thread | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 183 | 6100 | 2. Identify + understand status thread | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 184 | 6133 | 2. Identify + understand status thread | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 185 | 6167 | 2. Identify + understand status thread | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 186 | 6200 | 2. Identify + understand status thread | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 187 | 6233 | 2. Identify + understand status thread | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 188 | 6267 | 2. Identify + understand status thread | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 189 | 6300 | 2. Identify + understand status thread | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 190 | 6333 | 2. Identify + understand status thread | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 191 | 6367 | 2. Identify + understand status thread | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 192 | 6400 | 2. Identify + understand status thread | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 193 | 6433 | 2. Identify + understand status thread | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 194 | 6467 | 2. Identify + understand status thread | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 195 | 6500 | 2. Identify + understand status thread | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 196 | 6533 | 2. Identify + understand status thread | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 197 | 6567 | 2. Identify + understand status thread | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 198 | 6600 | 2. Identify + understand status thread | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 199 | 6633 | 2. Identify + understand status thread | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 200 | 6667 | 2. Identify + understand status thread | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 201 | 6700 | 2. Identify + understand status thread | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 202 | 6733 | 2. Identify + understand status thread | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 203 | 6767 | 2. Identify + understand status thread | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 204 | 6800 | 2. Identify + understand status thread | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 205 | 6833 | 2. Identify + understand status thread | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 206 | 6867 | 2. Identify + understand status thread | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 207 | 6900 | 2. Identify + understand status thread | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 208 | 6933 | 2. Identify + understand status thread | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 209 | 6967 | 2. Identify + understand status thread | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 210 | 7000 | 2. Identify + understand status thread | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 211 | 7033 | 2. Identify + understand status thread | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 212 | 7067 | 2. Identify + understand status thread | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 213 | 7100 | 2. Identify + understand status thread | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 214 | 7133 | 2. Identify + understand status thread | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 215 | 7167 | 2. Identify + understand status thread | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 216 | 7200 | 2. Identify + understand status thread | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 217 | 7233 | 2. Identify + understand status thread | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 218 | 7267 | 2. Identify + understand status thread | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 219 | 7300 | 2. Identify + understand status thread | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 220 | 7333 | 2. Identify + understand status thread | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 221 | 7367 | 2. Identify + understand status thread | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 222 | 7400 | 2. Identify + understand status thread | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 223 | 7433 | 2. Identify + understand status thread | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 224 | 7467 | 2. Identify + understand status thread | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 225 | 7500 | 2. Identify + understand status thread | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 226 | 7533 | 2. Identify + understand status thread | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 227 | 7567 | 2. Identify + understand status thread | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 228 | 7600 | 2. Identify + understand status thread | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 229 | 7633 | 2. Identify + understand status thread | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 230 | 7667 | 2. Identify + understand status thread | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 231 | 7700 | 2. Identify + understand status thread | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 232 | 7733 | 2. Identify + understand status thread | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 233 | 7767 | 2. Identify + understand status thread | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 234 | 7800 | 2. Identify + understand status thread | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 235 | 7833 | 2. Identify + understand status thread | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 236 | 7867 | 2. Identify + understand status thread | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 237 | 7900 | 2. Identify + understand status thread | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 238 | 7933 | 2. Identify + understand status thread | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 239 | 7967 | 2. Identify + understand status thread | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 240 | 8000 | 2. Identify + understand status thread | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 241 | 8033 | 2. Identify + understand status thread | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 242 | 8067 | 2. Identify + understand status thread | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 243 | 8100 | 2. Identify + understand status thread | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 244 | 8133 | 2. Identify + understand status thread | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 245 | 8167 | 2. Identify + understand status thread | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 246 | 8200 | 2. Identify + understand status thread | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 247 | 8233 | 2. Identify + understand status thread | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 248 | 8267 | 2. Identify + understand status thread | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 249 | 8300 | 2. Identify + understand status thread | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 250 | 8333 | 2. Identify + understand status thread | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 251 | 8367 | 2. Identify + understand status thread | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 252 | 8400 | 2. Identify + understand status thread | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 253 | 8433 | 2. Identify + understand status thread | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 254 | 8467 | 2. Identify + understand status thread | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 255 | 8500 | 2. Identify + understand status thread | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 256 | 8533 | 2. Identify + understand status thread | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 257 | 8567 | 2. Identify + understand status thread | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 258 | 8600 | 2. Identify + understand status thread | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 259 | 8633 | 2. Identify + understand status thread | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 260 | 8667 | 2. Identify + understand status thread | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 261 | 8700 | 2. Identify + understand status thread | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 262 | 8733 | 2. Identify + understand status thread | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 263 | 8767 | 2. Identify + understand status thread | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 264 | 8800 | 2. Identify + understand status thread | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 265 | 8833 | 2. Identify + understand status thread | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 266 | 8867 | 2. Identify + understand status thread | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 267 | 8900 | 2. Identify + understand status thread | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 268 | 8933 | 2. Identify + understand status thread | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 269 | 8967 | 2. Identify + understand status thread | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 270 | 9000 | 2. Identify + understand status thread | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 271 | 9033 | 2. Identify + understand status thread | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 272 | 9067 | 2. Identify + understand status thread | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 273 | 9100 | 2. Identify + understand status thread | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 274 | 9133 | 2. Identify + understand status thread | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 275 | 9167 | 2. Identify + understand status thread | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 276 | 9200 | 2. Identify + understand status thread | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 277 | 9233 | 2. Identify + understand status thread | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 278 | 9267 | 2. Identify + understand status thread | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 279 | 9300 | 2. Identify + understand status thread | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 280 | 9333 | 2. Identify + understand status thread | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 281 | 9367 | 2. Identify + understand status thread | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 282 | 9400 | 2. Identify + understand status thread | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 283 | 9433 | 2. Identify + understand status thread | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 284 | 9467 | 2. Identify + understand status thread | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 285 | 9500 | 2. Identify + understand status thread | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 286 | 9533 | 2. Identify + understand status thread | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 287 | 9567 | 2. Identify + understand status thread | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 288 | 9600 | 2. Identify + understand status thread | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 289 | 9633 | 2. Identify + understand status thread | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 290 | 9667 | 2. Identify + understand status thread | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 291 | 9700 | 2. Identify + understand status thread | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 292 | 9733 | 2. Identify + understand status thread | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 293 | 9767 | 2. Identify + understand status thread | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 294 | 9800 | 2. Identify + understand status thread | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 295 | 9833 | 2. Identify + understand status thread | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 296 | 9867 | 2. Identify + understand status thread | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 297 | 9900 | 2. Identify + understand status thread | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 298 | 9933 | 2. Identify + understand status thread | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 299 | 9967 | 2. Identify + understand status thread | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 300 | 10000 | 2. Identify + understand status thread | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 301 | 10033 | 2. Identify + understand status thread | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 302 | 10067 | 2. Identify + understand status thread | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 303 | 10100 | 2. Identify + understand status thread | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 304 | 10133 | 2. Identify + understand status thread | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 305 | 10167 | 2. Identify + understand status thread | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 306 | 10200 | 2. Identify + understand status thread | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 307 | 10233 | 2. Identify + understand status thread | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 308 | 10267 | 2. Identify + understand status thread | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 309 | 10300 | 2. Identify + understand status thread | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 310 | 10333 | 2. Identify + understand status thread | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 311 | 10367 | 2. Identify + understand status thread | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 312 | 10400 | 2. Identify + understand status thread | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 313 | 10433 | 2. Identify + understand status thread | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 314 | 10467 | 2. Identify + understand status thread | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 315 | 10500 | 2. Identify + understand status thread | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 316 | 10533 | 2. Identify + understand status thread | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 317 | 10567 | 2. Identify + understand status thread | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 318 | 10600 | 2. Identify + understand status thread | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 319 | 10633 | 2. Identify + understand status thread | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 320 | 10667 | 2. Identify + understand status thread | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 321 | 10700 | 2. Identify + understand status thread | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 322 | 10733 | 2. Identify + understand status thread | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 323 | 10767 | 2. Identify + understand status thread | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 324 | 10800 | 2. Identify + understand status thread | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 325 | 10833 | 2. Identify + understand status thread | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 326 | 10867 | 2. Identify + understand status thread | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 327 | 10900 | 2. Identify + understand status thread | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 328 | 10933 | 2. Identify + understand status thread | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 329 | 10967 | 2. Identify + understand status thread | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 330 | 11000 | 2. Identify + understand status thread | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 331 | 11033 | 2. Identify + understand status thread | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 332 | 11067 | 2. Identify + understand status thread | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 333 | 11100 | 2. Identify + understand status thread | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 334 | 11133 | 2. Identify + understand status thread | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 335 | 11167 | 2. Identify + understand status thread | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 336 | 11200 | 2. Identify + understand status thread | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 337 | 11233 | 2. Identify + understand status thread | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 338 | 11267 | 2. Identify + understand status thread | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 339 | 11300 | 2. Identify + understand status thread | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 340 | 11333 | 2. Identify + understand status thread | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 341 | 11367 | 2. Identify + understand status thread | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 342 | 11400 | 2. Identify + understand status thread | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 343 | 11433 | 2. Identify + understand status thread | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 344 | 11467 | 2. Identify + understand status thread | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 345 | 11500 | 2. Identify + understand status thread | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 346 | 11533 | 2. Identify + understand status thread | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 347 | 11567 | 2. Identify + understand status thread | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 348 | 11600 | 2. Identify + understand status thread | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 349 | 11633 | 2. Identify + understand status thread | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 350 | 11667 | 2. Identify + understand status thread | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 351 | 11700 | 2. Identify + understand status thread | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 352 | 11733 | 2. Identify + understand status thread | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 353 | 11767 | 2. Identify + understand status thread | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 354 | 11800 | 2. Identify + understand status thread | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 355 | 11833 | 2. Identify + understand status thread | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 356 | 11867 | 2. Identify + understand status thread | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 357 | 11900 | 2. Identify + understand status thread | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 358 | 11933 | 2. Identify + understand status thread | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 359 | 11967 | 2. Identify + understand status thread | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |
| 360 | 12000 | 3. Negotiation loop repeats grammar | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 361 | 12033 | 3. Negotiation loop repeats grammar | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 362 | 12067 | 3. Negotiation loop repeats grammar | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 363 | 12100 | 3. Negotiation loop repeats grammar | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 364 | 12133 | 3. Negotiation loop repeats grammar | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 365 | 12167 | 3. Negotiation loop repeats grammar | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 366 | 12200 | 3. Negotiation loop repeats grammar | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 367 | 12233 | 3. Negotiation loop repeats grammar | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 368 | 12267 | 3. Negotiation loop repeats grammar | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 369 | 12300 | 3. Negotiation loop repeats grammar | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 370 | 12333 | 3. Negotiation loop repeats grammar | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 371 | 12367 | 3. Negotiation loop repeats grammar | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 372 | 12400 | 3. Negotiation loop repeats grammar | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 373 | 12433 | 3. Negotiation loop repeats grammar | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 374 | 12467 | 3. Negotiation loop repeats grammar | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 375 | 12500 | 3. Negotiation loop repeats grammar | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 376 | 12533 | 3. Negotiation loop repeats grammar | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 377 | 12567 | 3. Negotiation loop repeats grammar | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 378 | 12600 | 3. Negotiation loop repeats grammar | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 379 | 12633 | 3. Negotiation loop repeats grammar | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 380 | 12667 | 3. Negotiation loop repeats grammar | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 381 | 12700 | 3. Negotiation loop repeats grammar | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 382 | 12733 | 3. Negotiation loop repeats grammar | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 383 | 12767 | 3. Negotiation loop repeats grammar | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 384 | 12800 | 3. Negotiation loop repeats grammar | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 385 | 12833 | 3. Negotiation loop repeats grammar | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 386 | 12867 | 3. Negotiation loop repeats grammar | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 387 | 12900 | 3. Negotiation loop repeats grammar | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 388 | 12933 | 3. Negotiation loop repeats grammar | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 389 | 12967 | 3. Negotiation loop repeats grammar | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 390 | 13000 | 3. Negotiation loop repeats grammar | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 391 | 13033 | 3. Negotiation loop repeats grammar | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 392 | 13067 | 3. Negotiation loop repeats grammar | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 393 | 13100 | 3. Negotiation loop repeats grammar | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 394 | 13133 | 3. Negotiation loop repeats grammar | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 395 | 13167 | 3. Negotiation loop repeats grammar | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 396 | 13200 | 3. Negotiation loop repeats grammar | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 397 | 13233 | 3. Negotiation loop repeats grammar | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 398 | 13267 | 3. Negotiation loop repeats grammar | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 399 | 13300 | 3. Negotiation loop repeats grammar | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 400 | 13333 | 3. Negotiation loop repeats grammar | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 401 | 13367 | 3. Negotiation loop repeats grammar | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 402 | 13400 | 3. Negotiation loop repeats grammar | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 403 | 13433 | 3. Negotiation loop repeats grammar | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 404 | 13467 | 3. Negotiation loop repeats grammar | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 405 | 13500 | 3. Negotiation loop repeats grammar | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 406 | 13533 | 3. Negotiation loop repeats grammar | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 407 | 13567 | 3. Negotiation loop repeats grammar | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 408 | 13600 | 3. Negotiation loop repeats grammar | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 409 | 13633 | 3. Negotiation loop repeats grammar | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 410 | 13667 | 3. Negotiation loop repeats grammar | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 411 | 13700 | 3. Negotiation loop repeats grammar | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 412 | 13733 | 3. Negotiation loop repeats grammar | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 413 | 13767 | 3. Negotiation loop repeats grammar | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 414 | 13800 | 3. Negotiation loop repeats grammar | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 415 | 13833 | 3. Negotiation loop repeats grammar | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 416 | 13867 | 3. Negotiation loop repeats grammar | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 417 | 13900 | 3. Negotiation loop repeats grammar | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 418 | 13933 | 3. Negotiation loop repeats grammar | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 419 | 13967 | 3. Negotiation loop repeats grammar | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 420 | 14000 | 3. Negotiation loop repeats grammar | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 421 | 14033 | 3. Negotiation loop repeats grammar | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 422 | 14067 | 3. Negotiation loop repeats grammar | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 423 | 14100 | 3. Negotiation loop repeats grammar | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 424 | 14133 | 3. Negotiation loop repeats grammar | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 425 | 14167 | 3. Negotiation loop repeats grammar | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 426 | 14200 | 3. Negotiation loop repeats grammar | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 427 | 14233 | 3. Negotiation loop repeats grammar | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 428 | 14267 | 3. Negotiation loop repeats grammar | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 429 | 14300 | 3. Negotiation loop repeats grammar | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 430 | 14333 | 3. Negotiation loop repeats grammar | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 431 | 14367 | 3. Negotiation loop repeats grammar | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 432 | 14400 | 3. Negotiation loop repeats grammar | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 433 | 14433 | 3. Negotiation loop repeats grammar | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 434 | 14467 | 3. Negotiation loop repeats grammar | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 435 | 14500 | 3. Negotiation loop repeats grammar | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 436 | 14533 | 3. Negotiation loop repeats grammar | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 437 | 14567 | 3. Negotiation loop repeats grammar | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 438 | 14600 | 3. Negotiation loop repeats grammar | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 439 | 14633 | 3. Negotiation loop repeats grammar | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 440 | 14667 | 3. Negotiation loop repeats grammar | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 441 | 14700 | 3. Negotiation loop repeats grammar | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 442 | 14733 | 3. Negotiation loop repeats grammar | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 443 | 14767 | 3. Negotiation loop repeats grammar | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 444 | 14800 | 3. Negotiation loop repeats grammar | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 445 | 14833 | 3. Negotiation loop repeats grammar | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 446 | 14867 | 3. Negotiation loop repeats grammar | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 447 | 14900 | 3. Negotiation loop repeats grammar | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 448 | 14933 | 3. Negotiation loop repeats grammar | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 449 | 14967 | 3. Negotiation loop repeats grammar | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 450 | 15000 | 3. Negotiation loop repeats grammar | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 451 | 15033 | 3. Negotiation loop repeats grammar | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 452 | 15067 | 3. Negotiation loop repeats grammar | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 453 | 15100 | 3. Negotiation loop repeats grammar | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 454 | 15133 | 3. Negotiation loop repeats grammar | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 455 | 15167 | 3. Negotiation loop repeats grammar | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 456 | 15200 | 3. Negotiation loop repeats grammar | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 457 | 15233 | 3. Negotiation loop repeats grammar | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 458 | 15267 | 3. Negotiation loop repeats grammar | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 459 | 15300 | 3. Negotiation loop repeats grammar | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 460 | 15333 | 3. Negotiation loop repeats grammar | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 461 | 15367 | 3. Negotiation loop repeats grammar | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 462 | 15400 | 3. Negotiation loop repeats grammar | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 463 | 15433 | 3. Negotiation loop repeats grammar | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 464 | 15467 | 3. Negotiation loop repeats grammar | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 465 | 15500 | 3. Negotiation loop repeats grammar | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 466 | 15533 | 3. Negotiation loop repeats grammar | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 467 | 15567 | 3. Negotiation loop repeats grammar | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 468 | 15600 | 3. Negotiation loop repeats grammar | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 469 | 15633 | 3. Negotiation loop repeats grammar | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 470 | 15667 | 3. Negotiation loop repeats grammar | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 471 | 15700 | 3. Negotiation loop repeats grammar | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 472 | 15733 | 3. Negotiation loop repeats grammar | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 473 | 15767 | 3. Negotiation loop repeats grammar | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 474 | 15800 | 3. Negotiation loop repeats grammar | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 475 | 15833 | 3. Negotiation loop repeats grammar | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 476 | 15867 | 3. Negotiation loop repeats grammar | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 477 | 15900 | 3. Negotiation loop repeats grammar | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 478 | 15933 | 3. Negotiation loop repeats grammar | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 479 | 15967 | 3. Negotiation loop repeats grammar | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 480 | 16000 | 3. Negotiation loop repeats grammar | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 481 | 16033 | 3. Negotiation loop repeats grammar | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 482 | 16067 | 3. Negotiation loop repeats grammar | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 483 | 16100 | 3. Negotiation loop repeats grammar | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 484 | 16133 | 3. Negotiation loop repeats grammar | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 485 | 16167 | 3. Negotiation loop repeats grammar | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 486 | 16200 | 3. Negotiation loop repeats grammar | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 487 | 16233 | 3. Negotiation loop repeats grammar | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 488 | 16267 | 3. Negotiation loop repeats grammar | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 489 | 16300 | 3. Negotiation loop repeats grammar | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 490 | 16333 | 3. Negotiation loop repeats grammar | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 491 | 16367 | 3. Negotiation loop repeats grammar | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 492 | 16400 | 3. Negotiation loop repeats grammar | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 493 | 16433 | 3. Negotiation loop repeats grammar | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 494 | 16467 | 3. Negotiation loop repeats grammar | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 495 | 16500 | 3. Negotiation loop repeats grammar | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 496 | 16533 | 3. Negotiation loop repeats grammar | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 497 | 16567 | 3. Negotiation loop repeats grammar | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 498 | 16600 | 3. Negotiation loop repeats grammar | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 499 | 16633 | 3. Negotiation loop repeats grammar | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 500 | 16667 | 3. Negotiation loop repeats grammar | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 501 | 16700 | 3. Negotiation loop repeats grammar | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 502 | 16733 | 3. Negotiation loop repeats grammar | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 503 | 16767 | 3. Negotiation loop repeats grammar | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 504 | 16800 | 3. Negotiation loop repeats grammar | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 505 | 16833 | 3. Negotiation loop repeats grammar | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 506 | 16867 | 3. Negotiation loop repeats grammar | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 507 | 16900 | 3. Negotiation loop repeats grammar | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 508 | 16933 | 3. Negotiation loop repeats grammar | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 509 | 16967 | 3. Negotiation loop repeats grammar | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 510 | 17000 | 3. Negotiation loop repeats grammar | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 511 | 17033 | 3. Negotiation loop repeats grammar | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 512 | 17067 | 3. Negotiation loop repeats grammar | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 513 | 17100 | 3. Negotiation loop repeats grammar | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 514 | 17133 | 3. Negotiation loop repeats grammar | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 515 | 17167 | 3. Negotiation loop repeats grammar | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 516 | 17200 | 3. Negotiation loop repeats grammar | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 517 | 17233 | 3. Negotiation loop repeats grammar | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 518 | 17267 | 3. Negotiation loop repeats grammar | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 519 | 17300 | 3. Negotiation loop repeats grammar | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 520 | 17333 | 3. Negotiation loop repeats grammar | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 521 | 17367 | 3. Negotiation loop repeats grammar | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 522 | 17400 | 3. Negotiation loop repeats grammar | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 523 | 17433 | 3. Negotiation loop repeats grammar | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 524 | 17467 | 3. Negotiation loop repeats grammar | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 525 | 17500 | 3. Negotiation loop repeats grammar | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 526 | 17533 | 3. Negotiation loop repeats grammar | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 527 | 17567 | 3. Negotiation loop repeats grammar | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 528 | 17600 | 3. Negotiation loop repeats grammar | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 529 | 17633 | 3. Negotiation loop repeats grammar | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 530 | 17667 | 3. Negotiation loop repeats grammar | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 531 | 17700 | 3. Negotiation loop repeats grammar | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 532 | 17733 | 3. Negotiation loop repeats grammar | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 533 | 17767 | 3. Negotiation loop repeats grammar | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 534 | 17800 | 3. Negotiation loop repeats grammar | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 535 | 17833 | 3. Negotiation loop repeats grammar | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 536 | 17867 | 3. Negotiation loop repeats grammar | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 537 | 17900 | 3. Negotiation loop repeats grammar | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 538 | 17933 | 3. Negotiation loop repeats grammar | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 539 | 17967 | 3. Negotiation loop repeats grammar | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 540 | 18000 | 3. Negotiation loop repeats grammar | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 541 | 18033 | 3. Negotiation loop repeats grammar | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 542 | 18067 | 3. Negotiation loop repeats grammar | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 543 | 18100 | 3. Negotiation loop repeats grammar | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 544 | 18133 | 3. Negotiation loop repeats grammar | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 545 | 18167 | 3. Negotiation loop repeats grammar | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 546 | 18200 | 3. Negotiation loop repeats grammar | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 547 | 18233 | 3. Negotiation loop repeats grammar | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 548 | 18267 | 3. Negotiation loop repeats grammar | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 549 | 18300 | 3. Negotiation loop repeats grammar | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 550 | 18333 | 3. Negotiation loop repeats grammar | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 551 | 18367 | 3. Negotiation loop repeats grammar | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 552 | 18400 | 3. Negotiation loop repeats grammar | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 553 | 18433 | 3. Negotiation loop repeats grammar | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 554 | 18467 | 3. Negotiation loop repeats grammar | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 555 | 18500 | 3. Negotiation loop repeats grammar | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 556 | 18533 | 3. Negotiation loop repeats grammar | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 557 | 18567 | 3. Negotiation loop repeats grammar | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 558 | 18600 | 3. Negotiation loop repeats grammar | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 559 | 18633 | 3. Negotiation loop repeats grammar | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 560 | 18667 | 3. Negotiation loop repeats grammar | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 561 | 18700 | 3. Negotiation loop repeats grammar | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 562 | 18733 | 3. Negotiation loop repeats grammar | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 563 | 18767 | 3. Negotiation loop repeats grammar | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 564 | 18800 | 3. Negotiation loop repeats grammar | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 565 | 18833 | 3. Negotiation loop repeats grammar | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 566 | 18867 | 3. Negotiation loop repeats grammar | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 567 | 18900 | 3. Negotiation loop repeats grammar | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 568 | 18933 | 3. Negotiation loop repeats grammar | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 569 | 18967 | 3. Negotiation loop repeats grammar | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 570 | 19000 | 3. Negotiation loop repeats grammar | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 571 | 19033 | 3. Negotiation loop repeats grammar | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 572 | 19067 | 3. Negotiation loop repeats grammar | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 573 | 19100 | 3. Negotiation loop repeats grammar | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 574 | 19133 | 3. Negotiation loop repeats grammar | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 575 | 19167 | 3. Negotiation loop repeats grammar | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 576 | 19200 | 3. Negotiation loop repeats grammar | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 577 | 19233 | 3. Negotiation loop repeats grammar | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 578 | 19267 | 3. Negotiation loop repeats grammar | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 579 | 19300 | 3. Negotiation loop repeats grammar | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 580 | 19333 | 3. Negotiation loop repeats grammar | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 581 | 19367 | 3. Negotiation loop repeats grammar | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 582 | 19400 | 3. Negotiation loop repeats grammar | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 583 | 19433 | 3. Negotiation loop repeats grammar | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 584 | 19467 | 3. Negotiation loop repeats grammar | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 585 | 19500 | 3. Negotiation loop repeats grammar | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 586 | 19533 | 3. Negotiation loop repeats grammar | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 587 | 19567 | 3. Negotiation loop repeats grammar | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 588 | 19600 | 3. Negotiation loop repeats grammar | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 589 | 19633 | 3. Negotiation loop repeats grammar | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 590 | 19667 | 3. Negotiation loop repeats grammar | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 591 | 19700 | 3. Negotiation loop repeats grammar | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 592 | 19733 | 3. Negotiation loop repeats grammar | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 593 | 19767 | 3. Negotiation loop repeats grammar | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 594 | 19800 | 3. Negotiation loop repeats grammar | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 595 | 19833 | 3. Negotiation loop repeats grammar | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 596 | 19867 | 3. Negotiation loop repeats grammar | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 597 | 19900 | 3. Negotiation loop repeats grammar | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 598 | 19933 | 3. Negotiation loop repeats grammar | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 599 | 19967 | 3. Negotiation loop repeats grammar | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 600 | 20000 | 3. Negotiation loop repeats grammar | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 601 | 20033 | 3. Negotiation loop repeats grammar | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 602 | 20067 | 3. Negotiation loop repeats grammar | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 603 | 20100 | 3. Negotiation loop repeats grammar | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 604 | 20133 | 3. Negotiation loop repeats grammar | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 605 | 20167 | 3. Negotiation loop repeats grammar | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 606 | 20200 | 3. Negotiation loop repeats grammar | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 607 | 20233 | 3. Negotiation loop repeats grammar | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 608 | 20267 | 3. Negotiation loop repeats grammar | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 609 | 20300 | 3. Negotiation loop repeats grammar | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 610 | 20333 | 3. Negotiation loop repeats grammar | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 611 | 20367 | 3. Negotiation loop repeats grammar | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 612 | 20400 | 3. Negotiation loop repeats grammar | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 613 | 20433 | 3. Negotiation loop repeats grammar | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 614 | 20467 | 3. Negotiation loop repeats grammar | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 615 | 20500 | 3. Negotiation loop repeats grammar | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 616 | 20533 | 3. Negotiation loop repeats grammar | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 617 | 20567 | 3. Negotiation loop repeats grammar | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 618 | 20600 | 3. Negotiation loop repeats grammar | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 619 | 20633 | 3. Negotiation loop repeats grammar | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 620 | 20667 | 3. Negotiation loop repeats grammar | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 621 | 20700 | 3. Negotiation loop repeats grammar | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 622 | 20733 | 3. Negotiation loop repeats grammar | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 623 | 20767 | 3. Negotiation loop repeats grammar | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 624 | 20800 | 3. Negotiation loop repeats grammar | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 625 | 20833 | 3. Negotiation loop repeats grammar | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 626 | 20867 | 3. Negotiation loop repeats grammar | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 627 | 20900 | 3. Negotiation loop repeats grammar | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 628 | 20933 | 3. Negotiation loop repeats grammar | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 629 | 20967 | 3. Negotiation loop repeats grammar | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 630 | 21000 | 3. Negotiation loop repeats grammar | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 631 | 21033 | 3. Negotiation loop repeats grammar | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 632 | 21067 | 3. Negotiation loop repeats grammar | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 633 | 21100 | 3. Negotiation loop repeats grammar | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 634 | 21133 | 3. Negotiation loop repeats grammar | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 635 | 21167 | 3. Negotiation loop repeats grammar | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 636 | 21200 | 3. Negotiation loop repeats grammar | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 637 | 21233 | 3. Negotiation loop repeats grammar | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 638 | 21267 | 3. Negotiation loop repeats grammar | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 639 | 21300 | 3. Negotiation loop repeats grammar | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 640 | 21333 | 3. Negotiation loop repeats grammar | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 641 | 21367 | 3. Negotiation loop repeats grammar | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 642 | 21400 | 3. Negotiation loop repeats grammar | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 643 | 21433 | 3. Negotiation loop repeats grammar | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 644 | 21467 | 3. Negotiation loop repeats grammar | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 645 | 21500 | 3. Negotiation loop repeats grammar | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 646 | 21533 | 3. Negotiation loop repeats grammar | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 647 | 21567 | 3. Negotiation loop repeats grammar | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 648 | 21600 | 3. Negotiation loop repeats grammar | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 649 | 21633 | 3. Negotiation loop repeats grammar | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 650 | 21667 | 3. Negotiation loop repeats grammar | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 651 | 21700 | 3. Negotiation loop repeats grammar | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 652 | 21733 | 3. Negotiation loop repeats grammar | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 653 | 21767 | 3. Negotiation loop repeats grammar | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 654 | 21800 | 3. Negotiation loop repeats grammar | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 655 | 21833 | 3. Negotiation loop repeats grammar | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 656 | 21867 | 3. Negotiation loop repeats grammar | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 657 | 21900 | 3. Negotiation loop repeats grammar | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 658 | 21933 | 3. Negotiation loop repeats grammar | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 659 | 21967 | 3. Negotiation loop repeats grammar | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 660 | 22000 | 3. Negotiation loop repeats grammar | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 661 | 22033 | 3. Negotiation loop repeats grammar | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 662 | 22067 | 3. Negotiation loop repeats grammar | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 663 | 22100 | 3. Negotiation loop repeats grammar | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 664 | 22133 | 3. Negotiation loop repeats grammar | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 665 | 22167 | 3. Negotiation loop repeats grammar | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 666 | 22200 | 3. Negotiation loop repeats grammar | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 667 | 22233 | 3. Negotiation loop repeats grammar | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 668 | 22267 | 3. Negotiation loop repeats grammar | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 669 | 22300 | 3. Negotiation loop repeats grammar | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 670 | 22333 | 3. Negotiation loop repeats grammar | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 671 | 22367 | 3. Negotiation loop repeats grammar | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 672 | 22400 | 3. Negotiation loop repeats grammar | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 673 | 22433 | 3. Negotiation loop repeats grammar | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 674 | 22467 | 3. Negotiation loop repeats grammar | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 675 | 22500 | 3. Negotiation loop repeats grammar | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 676 | 22533 | 3. Negotiation loop repeats grammar | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 677 | 22567 | 3. Negotiation loop repeats grammar | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 678 | 22600 | 3. Negotiation loop repeats grammar | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 679 | 22633 | 3. Negotiation loop repeats grammar | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 680 | 22667 | 3. Negotiation loop repeats grammar | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 681 | 22700 | 3. Negotiation loop repeats grammar | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 682 | 22733 | 3. Negotiation loop repeats grammar | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 683 | 22767 | 3. Negotiation loop repeats grammar | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 684 | 22800 | 3. Negotiation loop repeats grammar | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 685 | 22833 | 3. Negotiation loop repeats grammar | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 686 | 22867 | 3. Negotiation loop repeats grammar | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 687 | 22900 | 3. Negotiation loop repeats grammar | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 688 | 22933 | 3. Negotiation loop repeats grammar | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 689 | 22967 | 3. Negotiation loop repeats grammar | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 690 | 23000 | 3. Negotiation loop repeats grammar | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 691 | 23033 | 3. Negotiation loop repeats grammar | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 692 | 23067 | 3. Negotiation loop repeats grammar | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 693 | 23100 | 3. Negotiation loop repeats grammar | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 694 | 23133 | 3. Negotiation loop repeats grammar | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 695 | 23167 | 3. Negotiation loop repeats grammar | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 696 | 23200 | 3. Negotiation loop repeats grammar | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 697 | 23233 | 3. Negotiation loop repeats grammar | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 698 | 23267 | 3. Negotiation loop repeats grammar | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 699 | 23300 | 3. Negotiation loop repeats grammar | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 700 | 23333 | 3. Negotiation loop repeats grammar | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 701 | 23367 | 3. Negotiation loop repeats grammar | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 702 | 23400 | 3. Negotiation loop repeats grammar | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 703 | 23433 | 3. Negotiation loop repeats grammar | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 704 | 23467 | 3. Negotiation loop repeats grammar | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 705 | 23500 | 3. Negotiation loop repeats grammar | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 706 | 23533 | 3. Negotiation loop repeats grammar | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 707 | 23567 | 3. Negotiation loop repeats grammar | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 708 | 23600 | 3. Negotiation loop repeats grammar | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 709 | 23633 | 3. Negotiation loop repeats grammar | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 710 | 23667 | 3. Negotiation loop repeats grammar | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 711 | 23700 | 3. Negotiation loop repeats grammar | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 712 | 23733 | 3. Negotiation loop repeats grammar | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 713 | 23767 | 3. Negotiation loop repeats grammar | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 714 | 23800 | 3. Negotiation loop repeats grammar | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 715 | 23833 | 3. Negotiation loop repeats grammar | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 716 | 23867 | 3. Negotiation loop repeats grammar | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 717 | 23900 | 3. Negotiation loop repeats grammar | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 718 | 23933 | 3. Negotiation loop repeats grammar | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 719 | 23967 | 3. Negotiation loop repeats grammar | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |
| 720 | 24000 | 4. Booking stack + all set | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 721 | 24033 | 4. Booking stack + all set | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 722 | 24067 | 4. Booking stack + all set | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 723 | 24100 | 4. Booking stack + all set | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 724 | 24133 | 4. Booking stack + all set | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 725 | 24167 | 4. Booking stack + all set | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 726 | 24200 | 4. Booking stack + all set | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 727 | 24233 | 4. Booking stack + all set | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 728 | 24267 | 4. Booking stack + all set | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 729 | 24300 | 4. Booking stack + all set | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 730 | 24333 | 4. Booking stack + all set | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 731 | 24367 | 4. Booking stack + all set | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 732 | 24400 | 4. Booking stack + all set | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 733 | 24433 | 4. Booking stack + all set | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 734 | 24467 | 4. Booking stack + all set | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 735 | 24500 | 4. Booking stack + all set | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 736 | 24533 | 4. Booking stack + all set | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 737 | 24567 | 4. Booking stack + all set | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 738 | 24600 | 4. Booking stack + all set | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 739 | 24633 | 4. Booking stack + all set | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 740 | 24667 | 4. Booking stack + all set | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 741 | 24700 | 4. Booking stack + all set | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 742 | 24733 | 4. Booking stack + all set | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 743 | 24767 | 4. Booking stack + all set | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 744 | 24800 | 4. Booking stack + all set | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 745 | 24833 | 4. Booking stack + all set | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 746 | 24867 | 4. Booking stack + all set | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 747 | 24900 | 4. Booking stack + all set | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 748 | 24933 | 4. Booking stack + all set | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 749 | 24967 | 4. Booking stack + all set | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 750 | 25000 | 4. Booking stack + all set | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 751 | 25033 | 4. Booking stack + all set | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 752 | 25067 | 4. Booking stack + all set | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 753 | 25100 | 4. Booking stack + all set | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 754 | 25133 | 4. Booking stack + all set | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 755 | 25167 | 4. Booking stack + all set | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 756 | 25200 | 4. Booking stack + all set | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 757 | 25233 | 4. Booking stack + all set | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 758 | 25267 | 4. Booking stack + all set | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 759 | 25300 | 4. Booking stack + all set | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 760 | 25333 | 4. Booking stack + all set | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 761 | 25367 | 4. Booking stack + all set | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 762 | 25400 | 4. Booking stack + all set | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 763 | 25433 | 4. Booking stack + all set | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 764 | 25467 | 4. Booking stack + all set | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 765 | 25500 | 4. Booking stack + all set | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 766 | 25533 | 4. Booking stack + all set | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 767 | 25567 | 4. Booking stack + all set | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 768 | 25600 | 4. Booking stack + all set | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 769 | 25633 | 4. Booking stack + all set | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 770 | 25667 | 4. Booking stack + all set | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 771 | 25700 | 4. Booking stack + all set | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 772 | 25733 | 4. Booking stack + all set | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 773 | 25767 | 4. Booking stack + all set | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 774 | 25800 | 4. Booking stack + all set | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 775 | 25833 | 4. Booking stack + all set | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 776 | 25867 | 4. Booking stack + all set | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 777 | 25900 | 4. Booking stack + all set | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 778 | 25933 | 4. Booking stack + all set | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 779 | 25967 | 4. Booking stack + all set | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 780 | 26000 | 4. Booking stack + all set | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 781 | 26033 | 4. Booking stack + all set | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 782 | 26067 | 4. Booking stack + all set | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 783 | 26100 | 4. Booking stack + all set | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 784 | 26133 | 4. Booking stack + all set | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 785 | 26167 | 4. Booking stack + all set | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 786 | 26200 | 4. Booking stack + all set | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 787 | 26233 | 4. Booking stack + all set | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 788 | 26267 | 4. Booking stack + all set | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 789 | 26300 | 4. Booking stack + all set | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 790 | 26333 | 4. Booking stack + all set | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 791 | 26367 | 4. Booking stack + all set | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 792 | 26400 | 4. Booking stack + all set | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 793 | 26433 | 4. Booking stack + all set | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 794 | 26467 | 4. Booking stack + all set | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 795 | 26500 | 4. Booking stack + all set | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 796 | 26533 | 4. Booking stack + all set | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 797 | 26567 | 4. Booking stack + all set | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 798 | 26600 | 4. Booking stack + all set | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 799 | 26633 | 4. Booking stack + all set | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 800 | 26667 | 4. Booking stack + all set | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 801 | 26700 | 4. Booking stack + all set | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 802 | 26733 | 4. Booking stack + all set | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 803 | 26767 | 4. Booking stack + all set | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 804 | 26800 | 4. Booking stack + all set | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 805 | 26833 | 4. Booking stack + all set | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 806 | 26867 | 4. Booking stack + all set | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 807 | 26900 | 4. Booking stack + all set | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 808 | 26933 | 4. Booking stack + all set | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 809 | 26967 | 4. Booking stack + all set | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 810 | 27000 | 4. Booking stack + all set | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 811 | 27033 | 4. Booking stack + all set | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 812 | 27067 | 4. Booking stack + all set | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 813 | 27100 | 4. Booking stack + all set | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 814 | 27133 | 4. Booking stack + all set | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 815 | 27167 | 4. Booking stack + all set | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 816 | 27200 | 4. Booking stack + all set | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 817 | 27233 | 4. Booking stack + all set | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 818 | 27267 | 4. Booking stack + all set | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 819 | 27300 | 4. Booking stack + all set | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 820 | 27333 | 4. Booking stack + all set | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 821 | 27367 | 4. Booking stack + all set | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 822 | 27400 | 4. Booking stack + all set | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 823 | 27433 | 4. Booking stack + all set | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 824 | 27467 | 4. Booking stack + all set | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 825 | 27500 | 4. Booking stack + all set | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 826 | 27533 | 4. Booking stack + all set | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 827 | 27567 | 4. Booking stack + all set | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 828 | 27600 | 4. Booking stack + all set | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 829 | 27633 | 4. Booking stack + all set | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 830 | 27667 | 4. Booking stack + all set | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 831 | 27700 | 4. Booking stack + all set | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 832 | 27733 | 4. Booking stack + all set | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 833 | 27767 | 4. Booking stack + all set | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 834 | 27800 | 4. Booking stack + all set | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 835 | 27833 | 4. Booking stack + all set | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 836 | 27867 | 4. Booking stack + all set | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 837 | 27900 | 4. Booking stack + all set | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 838 | 27933 | 4. Booking stack + all set | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 839 | 27967 | 4. Booking stack + all set | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 840 | 28000 | 4. Booking stack + all set | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 841 | 28033 | 4. Booking stack + all set | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 842 | 28067 | 4. Booking stack + all set | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 843 | 28100 | 4. Booking stack + all set | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 844 | 28133 | 4. Booking stack + all set | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 845 | 28167 | 4. Booking stack + all set | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 846 | 28200 | 4. Booking stack + all set | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 847 | 28233 | 4. Booking stack + all set | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 848 | 28267 | 4. Booking stack + all set | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 849 | 28300 | 4. Booking stack + all set | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 850 | 28333 | 4. Booking stack + all set | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 851 | 28367 | 4. Booking stack + all set | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 852 | 28400 | 4. Booking stack + all set | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 853 | 28433 | 4. Booking stack + all set | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 854 | 28467 | 4. Booking stack + all set | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 855 | 28500 | 4. Booking stack + all set | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 856 | 28533 | 4. Booking stack + all set | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 857 | 28567 | 4. Booking stack + all set | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 858 | 28600 | 4. Booking stack + all set | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 859 | 28633 | 4. Booking stack + all set | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 860 | 28667 | 4. Booking stack + all set | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 861 | 28700 | 4. Booking stack + all set | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 862 | 28733 | 4. Booking stack + all set | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 863 | 28767 | 4. Booking stack + all set | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 864 | 28800 | 4. Booking stack + all set | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 865 | 28833 | 4. Booking stack + all set | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 866 | 28867 | 4. Booking stack + all set | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 867 | 28900 | 4. Booking stack + all set | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 868 | 28933 | 4. Booking stack + all set | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 869 | 28967 | 4. Booking stack + all set | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 870 | 29000 | 4. Booking stack + all set | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 871 | 29033 | 4. Booking stack + all set | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 872 | 29067 | 4. Booking stack + all set | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 873 | 29100 | 4. Booking stack + all set | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 874 | 29133 | 4. Booking stack + all set | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 875 | 29167 | 4. Booking stack + all set | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 876 | 29200 | 4. Booking stack + all set | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 877 | 29233 | 4. Booking stack + all set | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 878 | 29267 | 4. Booking stack + all set | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 879 | 29300 | 4. Booking stack + all set | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 880 | 29333 | 4. Booking stack + all set | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 881 | 29367 | 4. Booking stack + all set | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 882 | 29400 | 4. Booking stack + all set | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 883 | 29433 | 4. Booking stack + all set | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 884 | 29467 | 4. Booking stack + all set | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 885 | 29500 | 4. Booking stack + all set | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 886 | 29533 | 4. Booking stack + all set | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 887 | 29567 | 4. Booking stack + all set | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 888 | 29600 | 4. Booking stack + all set | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 889 | 29633 | 4. Booking stack + all set | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 890 | 29667 | 4. Booking stack + all set | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 891 | 29700 | 4. Booking stack + all set | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 892 | 29733 | 4. Booking stack + all set | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 893 | 29767 | 4. Booking stack + all set | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 894 | 29800 | 4. Booking stack + all set | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 895 | 29833 | 4. Booking stack + all set | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 896 | 29867 | 4. Booking stack + all set | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 897 | 29900 | 4. Booking stack + all set | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 898 | 29933 | 4. Booking stack + all set | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 899 | 29967 | 4. Booking stack + all set | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 900 | 30000 | 4. Booking stack + all set | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 901 | 30033 | 4. Booking stack + all set | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 902 | 30067 | 4. Booking stack + all set | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 903 | 30100 | 4. Booking stack + all set | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 904 | 30133 | 4. Booking stack + all set | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 905 | 30167 | 4. Booking stack + all set | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 906 | 30200 | 4. Booking stack + all set | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 907 | 30233 | 4. Booking stack + all set | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 908 | 30267 | 4. Booking stack + all set | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 909 | 30300 | 4. Booking stack + all set | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 910 | 30333 | 4. Booking stack + all set | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 911 | 30367 | 4. Booking stack + all set | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 912 | 30400 | 4. Booking stack + all set | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 913 | 30433 | 4. Booking stack + all set | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 914 | 30467 | 4. Booking stack + all set | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 915 | 30500 | 4. Booking stack + all set | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 916 | 30533 | 4. Booking stack + all set | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 917 | 30567 | 4. Booking stack + all set | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 918 | 30600 | 4. Booking stack + all set | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 919 | 30633 | 4. Booking stack + all set | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 920 | 30667 | 4. Booking stack + all set | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 921 | 30700 | 4. Booking stack + all set | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 922 | 30733 | 4. Booking stack + all set | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 923 | 30767 | 4. Booking stack + all set | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 924 | 30800 | 4. Booking stack + all set | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 925 | 30833 | 4. Booking stack + all set | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 926 | 30867 | 4. Booking stack + all set | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 927 | 30900 | 4. Booking stack + all set | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 928 | 30933 | 4. Booking stack + all set | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 929 | 30967 | 4. Booking stack + all set | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 930 | 31000 | 4. Booking stack + all set | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 931 | 31033 | 4. Booking stack + all set | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 932 | 31067 | 4. Booking stack + all set | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 933 | 31100 | 4. Booking stack + all set | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 934 | 31133 | 4. Booking stack + all set | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 935 | 31167 | 4. Booking stack + all set | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 936 | 31200 | 4. Booking stack + all set | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 937 | 31233 | 4. Booking stack + all set | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 938 | 31267 | 4. Booking stack + all set | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 939 | 31300 | 4. Booking stack + all set | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 940 | 31333 | 4. Booking stack + all set | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 941 | 31367 | 4. Booking stack + all set | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 942 | 31400 | 4. Booking stack + all set | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 943 | 31433 | 4. Booking stack + all set | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 944 | 31467 | 4. Booking stack + all set | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 945 | 31500 | 4. Booking stack + all set | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 946 | 31533 | 4. Booking stack + all set | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 947 | 31567 | 4. Booking stack + all set | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 948 | 31600 | 4. Booking stack + all set | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 949 | 31633 | 4. Booking stack + all set | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 950 | 31667 | 4. Booking stack + all set | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 951 | 31700 | 4. Booking stack + all set | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 952 | 31733 | 4. Booking stack + all set | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 953 | 31767 | 4. Booking stack + all set | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 954 | 31800 | 4. Booking stack + all set | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 955 | 31833 | 4. Booking stack + all set | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 956 | 31867 | 4. Booking stack + all set | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 957 | 31900 | 4. Booking stack + all set | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 958 | 31933 | 4. Booking stack + all set | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 959 | 31967 | 4. Booking stack + all set | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 960 | 32000 | 4. Booking stack + all set | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 961 | 32033 | 4. Booking stack + all set | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 962 | 32067 | 4. Booking stack + all set | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 963 | 32100 | 4. Booking stack + all set | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 964 | 32133 | 4. Booking stack + all set | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 965 | 32167 | 4. Booking stack + all set | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 966 | 32200 | 4. Booking stack + all set | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 967 | 32233 | 4. Booking stack + all set | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 968 | 32267 | 4. Booking stack + all set | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 969 | 32300 | 4. Booking stack + all set | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 970 | 32333 | 4. Booking stack + all set | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 971 | 32367 | 4. Booking stack + all set | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 972 | 32400 | 4. Booking stack + all set | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 973 | 32433 | 4. Booking stack + all set | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 974 | 32467 | 4. Booking stack + all set | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 975 | 32500 | 4. Booking stack + all set | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 976 | 32533 | 4. Booking stack + all set | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 977 | 32567 | 4. Booking stack + all set | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 978 | 32600 | 4. Booking stack + all set | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 979 | 32633 | 4. Booking stack + all set | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 980 | 32667 | 4. Booking stack + all set | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 981 | 32700 | 4. Booking stack + all set | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 982 | 32733 | 4. Booking stack + all set | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 983 | 32767 | 4. Booking stack + all set | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 984 | 32800 | 4. Booking stack + all set | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 985 | 32833 | 4. Booking stack + all set | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 986 | 32867 | 4. Booking stack + all set | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 987 | 32900 | 4. Booking stack + all set | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 988 | 32933 | 4. Booking stack + all set | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 989 | 32967 | 4. Booking stack + all set | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 990 | 33000 | 4. Booking stack + all set | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 991 | 33033 | 4. Booking stack + all set | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 992 | 33067 | 4. Booking stack + all set | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 993 | 33100 | 4. Booking stack + all set | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 994 | 33133 | 4. Booking stack + all set | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 995 | 33167 | 4. Booking stack + all set | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 996 | 33200 | 4. Booking stack + all set | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 997 | 33233 | 4. Booking stack + all set | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 998 | 33267 | 4. Booking stack + all set | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 999 | 33300 | 4. Booking stack + all set | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1000 | 33333 | 4. Booking stack + all set | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1001 | 33367 | 4. Booking stack + all set | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1002 | 33400 | 4. Booking stack + all set | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1003 | 33433 | 4. Booking stack + all set | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1004 | 33467 | 4. Booking stack + all set | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1005 | 33500 | 4. Booking stack + all set | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1006 | 33533 | 4. Booking stack + all set | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1007 | 33567 | 4. Booking stack + all set | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1008 | 33600 | 4. Booking stack + all set | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1009 | 33633 | 4. Booking stack + all set | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1010 | 33667 | 4. Booking stack + all set | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1011 | 33700 | 4. Booking stack + all set | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1012 | 33733 | 4. Booking stack + all set | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1013 | 33767 | 4. Booking stack + all set | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1014 | 33800 | 4. Booking stack + all set | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1015 | 33833 | 4. Booking stack + all set | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1016 | 33867 | 4. Booking stack + all set | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1017 | 33900 | 4. Booking stack + all set | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1018 | 33933 | 4. Booking stack + all set | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1019 | 33967 | 4. Booking stack + all set | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1020 | 34000 | 4. Booking stack + all set | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1021 | 34033 | 4. Booking stack + all set | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1022 | 34067 | 4. Booking stack + all set | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1023 | 34100 | 4. Booking stack + all set | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1024 | 34133 | 4. Booking stack + all set | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1025 | 34167 | 4. Booking stack + all set | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1026 | 34200 | 4. Booking stack + all set | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1027 | 34233 | 4. Booking stack + all set | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1028 | 34267 | 4. Booking stack + all set | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1029 | 34300 | 4. Booking stack + all set | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1030 | 34333 | 4. Booking stack + all set | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1031 | 34367 | 4. Booking stack + all set | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 1032 | 34400 | 4. Booking stack + all set | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 1033 | 34433 | 4. Booking stack + all set | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 1034 | 34467 | 4. Booking stack + all set | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1035 | 34500 | 4. Booking stack + all set | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1036 | 34533 | 4. Booking stack + all set | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1037 | 34567 | 4. Booking stack + all set | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1038 | 34600 | 4. Booking stack + all set | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1039 | 34633 | 4. Booking stack + all set | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1040 | 34667 | 4. Booking stack + all set | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1041 | 34700 | 4. Booking stack + all set | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1042 | 34733 | 4. Booking stack + all set | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1043 | 34767 | 4. Booking stack + all set | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1044 | 34800 | 4. Booking stack + all set | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1045 | 34833 | 4. Booking stack + all set | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1046 | 34867 | 4. Booking stack + all set | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1047 | 34900 | 4. Booking stack + all set | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1048 | 34933 | 4. Booking stack + all set | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1049 | 34967 | 4. Booking stack + all set | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1050 | 35000 | 4. Booking stack + all set | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1051 | 35033 | 4. Booking stack + all set | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1052 | 35067 | 4. Booking stack + all set | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1053 | 35100 | 4. Booking stack + all set | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1054 | 35133 | 4. Booking stack + all set | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1055 | 35167 | 4. Booking stack + all set | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1056 | 35200 | 4. Booking stack + all set | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1057 | 35233 | 4. Booking stack + all set | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1058 | 35267 | 4. Booking stack + all set | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |
| 1059 | 35300 | 5. Bloom wipe + brand reveal | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1060 | 35333 | 5. Bloom wipe + brand reveal | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1061 | 35367 | 5. Bloom wipe + brand reveal | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1062 | 35400 | 5. Bloom wipe + brand reveal | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1063 | 35433 | 5. Bloom wipe + brand reveal | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1064 | 35467 | 5. Bloom wipe + brand reveal | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1065 | 35500 | 5. Bloom wipe + brand reveal | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1066 | 35533 | 5. Bloom wipe + brand reveal | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1067 | 35567 | 5. Bloom wipe + brand reveal | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1068 | 35600 | 5. Bloom wipe + brand reveal | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1069 | 35633 | 5. Bloom wipe + brand reveal | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1070 | 35667 | 5. Bloom wipe + brand reveal | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1071 | 35700 | 5. Bloom wipe + brand reveal | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1072 | 35733 | 5. Bloom wipe + brand reveal | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1073 | 35767 | 5. Bloom wipe + brand reveal | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1074 | 35800 | 5. Bloom wipe + brand reveal | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1075 | 35833 | 5. Bloom wipe + brand reveal | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1076 | 35867 | 5. Bloom wipe + brand reveal | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1077 | 35900 | 5. Bloom wipe + brand reveal | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1078 | 35933 | 5. Bloom wipe + brand reveal | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1079 | 35967 | 5. Bloom wipe + brand reveal | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 1080 | 36000 | 5. Bloom wipe + brand reveal | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1081 | 36033 | 5. Bloom wipe + brand reveal | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1082 | 36067 | 5. Bloom wipe + brand reveal | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1083 | 36100 | 5. Bloom wipe + brand reveal | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1084 | 36133 | 5. Bloom wipe + brand reveal | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1085 | 36167 | 5. Bloom wipe + brand reveal | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1086 | 36200 | 5. Bloom wipe + brand reveal | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1087 | 36233 | 5. Bloom wipe + brand reveal | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1088 | 36267 | 5. Bloom wipe + brand reveal | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1089 | 36300 | 5. Bloom wipe + brand reveal | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1090 | 36333 | 5. Bloom wipe + brand reveal | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1091 | 36367 | 5. Bloom wipe + brand reveal | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1092 | 36400 | 5. Bloom wipe + brand reveal | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1093 | 36433 | 5. Bloom wipe + brand reveal | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1094 | 36467 | 5. Bloom wipe + brand reveal | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1095 | 36500 | 5. Bloom wipe + brand reveal | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1096 | 36533 | 5. Bloom wipe + brand reveal | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1097 | 36567 | 5. Bloom wipe + brand reveal | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1098 | 36600 | 5. Bloom wipe + brand reveal | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1099 | 36633 | 5. Bloom wipe + brand reveal | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1100 | 36667 | 5. Bloom wipe + brand reveal | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1101 | 36700 | 5. Bloom wipe + brand reveal | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1102 | 36733 | 5. Bloom wipe + brand reveal | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1103 | 36767 | 5. Bloom wipe + brand reveal | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1104 | 36800 | 5. Bloom wipe + brand reveal | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1105 | 36833 | 5. Bloom wipe + brand reveal | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1106 | 36867 | 5. Bloom wipe + brand reveal | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1107 | 36900 | 5. Bloom wipe + brand reveal | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1108 | 36933 | 5. Bloom wipe + brand reveal | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1109 | 36967 | 5. Bloom wipe + brand reveal | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1110 | 37000 | 5. Bloom wipe + brand reveal | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 1111 | 37033 | 5. Bloom wipe + brand reveal | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1112 | 37067 | 5. Bloom wipe + brand reveal | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 1113 | 37100 | 5. Bloom wipe + brand reveal | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 1114 | 37133 | 5. Bloom wipe + brand reveal | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1115 | 37167 | 5. Bloom wipe + brand reveal | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1116 | 37200 | 5. Bloom wipe + brand reveal | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 1117 | 37233 | 5. Bloom wipe + brand reveal | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 1118 | 37267 | 5. Bloom wipe + brand reveal | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1119 | 37300 | 5. Bloom wipe + brand reveal | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 1120 | 37333 | 5. Bloom wipe + brand reveal | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1121 | 37367 | 5. Bloom wipe + brand reveal | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 1122 | 37400 | 5. Bloom wipe + brand reveal | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 1123 | 37433 | 5. Bloom wipe + brand reveal | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1124 | 37467 | 5. Bloom wipe + brand reveal | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1125 | 37500 | 5. Bloom wipe + brand reveal | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1126 | 37533 | 5. Bloom wipe + brand reveal | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1127 | 37567 | 5. Bloom wipe + brand reveal | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 1128 | 37600 | 5. Bloom wipe + brand reveal | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1129 | 37633 | 5. Bloom wipe + brand reveal | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 1130 | 37667 | 5. Bloom wipe + brand reveal | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 1131 | 37700 | 5. Bloom wipe + brand reveal | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1132 | 37733 | 5. Bloom wipe + brand reveal | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 1133 | 37767 | 5. Bloom wipe + brand reveal | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1134 | 37800 | 5. Bloom wipe + brand reveal | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1135 | 37833 | 5. Bloom wipe + brand reveal | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1136 | 37867 | 5. Bloom wipe + brand reveal | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 1137 | 37900 | 5. Bloom wipe + brand reveal | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1138 | 37933 | 5. Bloom wipe + brand reveal | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 1139 | 37967 | 5. Bloom wipe + brand reveal | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1140 | 38000 | 5. Bloom wipe + brand reveal | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 1141 | 38033 | 5. Bloom wipe + brand reveal | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 1142 | 38067 | 5. Bloom wipe + brand reveal | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1143 | 38100 | 5. Bloom wipe + brand reveal | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 1144 | 38133 | 5. Bloom wipe + brand reveal | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1145 | 38167 | 5. Bloom wipe + brand reveal | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1146 | 38200 | 5. Bloom wipe + brand reveal | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 1147 | 38233 | 5. Bloom wipe + brand reveal | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 1148 | 38267 | 5. Bloom wipe + brand reveal | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1149 | 38300 | 5. Bloom wipe + brand reveal | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 1150 | 38333 | 5. Bloom wipe + brand reveal | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1151 | 38367 | 5. Bloom wipe + brand reveal | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1152 | 38400 | 5. Bloom wipe + brand reveal | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1153 | 38433 | 5. Bloom wipe + brand reveal | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1154 | 38467 | 5. Bloom wipe + brand reveal | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1155 | 38500 | 5. Bloom wipe + brand reveal | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1156 | 38533 | 5. Bloom wipe + brand reveal | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1157 | 38567 | 5. Bloom wipe + brand reveal | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1158 | 38600 | 5. Bloom wipe + brand reveal | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1159 | 38633 | 5. Bloom wipe + brand reveal | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1160 | 38667 | 5. Bloom wipe + brand reveal | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1161 | 38700 | 5. Bloom wipe + brand reveal | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 1162 | 38733 | 5. Bloom wipe + brand reveal | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1163 | 38767 | 5. Bloom wipe + brand reveal | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1164 | 38800 | 5. Bloom wipe + brand reveal | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1165 | 38833 | 5. Bloom wipe + brand reveal | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1166 | 38867 | 5. Bloom wipe + brand reveal | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1167 | 38900 | 5. Bloom wipe + brand reveal | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1168 | 38933 | 5. Bloom wipe + brand reveal | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1169 | 38967 | 5. Bloom wipe + brand reveal | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1170 | 39000 | 6. Feature montage giant verbs | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1171 | 39033 | 6. Feature montage giant verbs | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1172 | 39067 | 6. Feature montage giant verbs | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1173 | 39100 | 6. Feature montage giant verbs | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1174 | 39133 | 6. Feature montage giant verbs | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1175 | 39167 | 6. Feature montage giant verbs | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1176 | 39200 | 6. Feature montage giant verbs | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1177 | 39233 | 6. Feature montage giant verbs | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1178 | 39267 | 6. Feature montage giant verbs | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1179 | 39300 | 6. Feature montage giant verbs | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1180 | 39333 | 6. Feature montage giant verbs | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1181 | 39367 | 6. Feature montage giant verbs | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1182 | 39400 | 6. Feature montage giant verbs | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1183 | 39433 | 6. Feature montage giant verbs | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1184 | 39467 | 6. Feature montage giant verbs | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1185 | 39500 | 6. Feature montage giant verbs | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1186 | 39533 | 6. Feature montage giant verbs | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1187 | 39567 | 6. Feature montage giant verbs | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1188 | 39600 | 6. Feature montage giant verbs | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1189 | 39633 | 6. Feature montage giant verbs | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1190 | 39667 | 6. Feature montage giant verbs | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1191 | 39700 | 6. Feature montage giant verbs | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1192 | 39733 | 6. Feature montage giant verbs | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1193 | 39767 | 6. Feature montage giant verbs | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1194 | 39800 | 6. Feature montage giant verbs | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1195 | 39833 | 6. Feature montage giant verbs | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1196 | 39867 | 6. Feature montage giant verbs | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1197 | 39900 | 6. Feature montage giant verbs | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1198 | 39933 | 6. Feature montage giant verbs | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1199 | 39967 | 6. Feature montage giant verbs | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1200 | 40000 | 6. Feature montage giant verbs | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1201 | 40033 | 6. Feature montage giant verbs | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1202 | 40067 | 6. Feature montage giant verbs | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1203 | 40100 | 6. Feature montage giant verbs | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1204 | 40133 | 6. Feature montage giant verbs | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1205 | 40167 | 6. Feature montage giant verbs | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1206 | 40200 | 6. Feature montage giant verbs | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1207 | 40233 | 6. Feature montage giant verbs | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1208 | 40267 | 6. Feature montage giant verbs | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1209 | 40300 | 6. Feature montage giant verbs | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1210 | 40333 | 6. Feature montage giant verbs | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1211 | 40367 | 6. Feature montage giant verbs | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1212 | 40400 | 6. Feature montage giant verbs | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1213 | 40433 | 6. Feature montage giant verbs | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1214 | 40467 | 6. Feature montage giant verbs | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1215 | 40500 | 6. Feature montage giant verbs | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1216 | 40533 | 6. Feature montage giant verbs | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1217 | 40567 | 6. Feature montage giant verbs | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1218 | 40600 | 6. Feature montage giant verbs | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1219 | 40633 | 6. Feature montage giant verbs | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1220 | 40667 | 6. Feature montage giant verbs | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1221 | 40700 | 6. Feature montage giant verbs | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1222 | 40733 | 6. Feature montage giant verbs | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1223 | 40767 | 6. Feature montage giant verbs | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1224 | 40800 | 6. Feature montage giant verbs | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1225 | 40833 | 6. Feature montage giant verbs | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1226 | 40867 | 6. Feature montage giant verbs | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1227 | 40900 | 6. Feature montage giant verbs | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1228 | 40933 | 6. Feature montage giant verbs | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1229 | 40967 | 6. Feature montage giant verbs | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1230 | 41000 | 6. Feature montage giant verbs | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1231 | 41033 | 6. Feature montage giant verbs | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1232 | 41067 | 6. Feature montage giant verbs | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1233 | 41100 | 6. Feature montage giant verbs | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1234 | 41133 | 6. Feature montage giant verbs | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1235 | 41167 | 6. Feature montage giant verbs | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1236 | 41200 | 6. Feature montage giant verbs | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1237 | 41233 | 6. Feature montage giant verbs | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1238 | 41267 | 6. Feature montage giant verbs | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1239 | 41300 | 6. Feature montage giant verbs | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1240 | 41333 | 6. Feature montage giant verbs | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1241 | 41367 | 6. Feature montage giant verbs | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1242 | 41400 | 6. Feature montage giant verbs | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1243 | 41433 | 6. Feature montage giant verbs | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1244 | 41467 | 6. Feature montage giant verbs | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 1245 | 41500 | 6. Feature montage giant verbs | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 1246 | 41533 | 6. Feature montage giant verbs | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 1247 | 41567 | 6. Feature montage giant verbs | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 1248 | 41600 | 6. Feature montage giant verbs | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1249 | 41633 | 6. Feature montage giant verbs | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1250 | 41667 | 6. Feature montage giant verbs | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1251 | 41700 | 6. Feature montage giant verbs | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1252 | 41733 | 6. Feature montage giant verbs | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1253 | 41767 | 6. Feature montage giant verbs | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1254 | 41800 | 6. Feature montage giant verbs | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1255 | 41833 | 6. Feature montage giant verbs | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1256 | 41867 | 6. Feature montage giant verbs | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1257 | 41900 | 6. Feature montage giant verbs | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1258 | 41933 | 6. Feature montage giant verbs | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1259 | 41967 | 6. Feature montage giant verbs | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1260 | 42000 | 6. Feature montage giant verbs | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1261 | 42033 | 6. Feature montage giant verbs | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1262 | 42067 | 6. Feature montage giant verbs | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1263 | 42100 | 6. Feature montage giant verbs | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1264 | 42133 | 6. Feature montage giant verbs | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1265 | 42167 | 6. Feature montage giant verbs | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1266 | 42200 | 6. Feature montage giant verbs | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1267 | 42233 | 6. Feature montage giant verbs | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1268 | 42267 | 6. Feature montage giant verbs | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1269 | 42300 | 6. Feature montage giant verbs | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1270 | 42333 | 6. Feature montage giant verbs | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1271 | 42367 | 6. Feature montage giant verbs | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1272 | 42400 | 6. Feature montage giant verbs | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1273 | 42433 | 6. Feature montage giant verbs | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1274 | 42467 | 6. Feature montage giant verbs | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1275 | 42500 | 6. Feature montage giant verbs | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1276 | 42533 | 6. Feature montage giant verbs | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1277 | 42567 | 6. Feature montage giant verbs | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1278 | 42600 | 6. Feature montage giant verbs | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1279 | 42633 | 6. Feature montage giant verbs | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1280 | 42667 | 6. Feature montage giant verbs | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1281 | 42700 | 6. Feature montage giant verbs | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1282 | 42733 | 6. Feature montage giant verbs | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1283 | 42767 | 6. Feature montage giant verbs | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1284 | 42800 | 6. Feature montage giant verbs | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1285 | 42833 | 6. Feature montage giant verbs | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1286 | 42867 | 6. Feature montage giant verbs | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1287 | 42900 | 6. Feature montage giant verbs | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1288 | 42933 | 6. Feature montage giant verbs | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1289 | 42967 | 6. Feature montage giant verbs | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1290 | 43000 | 6. Feature montage giant verbs | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1291 | 43033 | 6. Feature montage giant verbs | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1292 | 43067 | 6. Feature montage giant verbs | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1293 | 43100 | 6. Feature montage giant verbs | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1294 | 43133 | 6. Feature montage giant verbs | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1295 | 43167 | 6. Feature montage giant verbs | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1296 | 43200 | 6. Feature montage giant verbs | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1297 | 43233 | 6. Feature montage giant verbs | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1298 | 43267 | 6. Feature montage giant verbs | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1299 | 43300 | 6. Feature montage giant verbs | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1300 | 43333 | 6. Feature montage giant verbs | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1301 | 43367 | 6. Feature montage giant verbs | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1302 | 43400 | 6. Feature montage giant verbs | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1303 | 43433 | 6. Feature montage giant verbs | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1304 | 43467 | 6. Feature montage giant verbs | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1305 | 43500 | 6. Feature montage giant verbs | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1306 | 43533 | 6. Feature montage giant verbs | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1307 | 43567 | 6. Feature montage giant verbs | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1308 | 43600 | 6. Feature montage giant verbs | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1309 | 43633 | 6. Feature montage giant verbs | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1310 | 43667 | 6. Feature montage giant verbs | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1311 | 43700 | 6. Feature montage giant verbs | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1312 | 43733 | 6. Feature montage giant verbs | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1313 | 43767 | 6. Feature montage giant verbs | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1314 | 43800 | 6. Feature montage giant verbs | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1315 | 43833 | 6. Feature montage giant verbs | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1316 | 43867 | 6. Feature montage giant verbs | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1317 | 43900 | 6. Feature montage giant verbs | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1318 | 43933 | 6. Feature montage giant verbs | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1319 | 43967 | 6. Feature montage giant verbs | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1320 | 44000 | 6. Feature montage giant verbs | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1321 | 44033 | 6. Feature montage giant verbs | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1322 | 44067 | 6. Feature montage giant verbs | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1323 | 44100 | 6. Feature montage giant verbs | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1324 | 44133 | 6. Feature montage giant verbs | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1325 | 44167 | 6. Feature montage giant verbs | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1326 | 44200 | 6. Feature montage giant verbs | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1327 | 44233 | 6. Feature montage giant verbs | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1328 | 44267 | 6. Feature montage giant verbs | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1329 | 44300 | 6. Feature montage giant verbs | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1330 | 44333 | 6. Feature montage giant verbs | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1331 | 44367 | 6. Feature montage giant verbs | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1332 | 44400 | 6. Feature montage giant verbs | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1333 | 44433 | 6. Feature montage giant verbs | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1334 | 44467 | 6. Feature montage giant verbs | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1335 | 44500 | 6. Feature montage giant verbs | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1336 | 44533 | 6. Feature montage giant verbs | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1337 | 44567 | 6. Feature montage giant verbs | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1338 | 44600 | 6. Feature montage giant verbs | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1339 | 44633 | 6. Feature montage giant verbs | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1340 | 44667 | 6. Feature montage giant verbs | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1341 | 44700 | 6. Feature montage giant verbs | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1342 | 44733 | 6. Feature montage giant verbs | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1343 | 44767 | 6. Feature montage giant verbs | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1344 | 44800 | 6. Feature montage giant verbs | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1345 | 44833 | 6. Feature montage giant verbs | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1346 | 44867 | 6. Feature montage giant verbs | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1347 | 44900 | 6. Feature montage giant verbs | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1348 | 44933 | 6. Feature montage giant verbs | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1349 | 44967 | 6. Feature montage giant verbs | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1350 | 45000 | 6. Feature montage giant verbs | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1351 | 45033 | 6. Feature montage giant verbs | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1352 | 45067 | 6. Feature montage giant verbs | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1353 | 45100 | 6. Feature montage giant verbs | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1354 | 45133 | 6. Feature montage giant verbs | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1355 | 45167 | 6. Feature montage giant verbs | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1356 | 45200 | 6. Feature montage giant verbs | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1357 | 45233 | 6. Feature montage giant verbs | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1358 | 45267 | 6. Feature montage giant verbs | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1359 | 45300 | 6. Feature montage giant verbs | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1360 | 45333 | 6. Feature montage giant verbs | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1361 | 45367 | 6. Feature montage giant verbs | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1362 | 45400 | 6. Feature montage giant verbs | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 1363 | 45433 | 6. Feature montage giant verbs | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 1364 | 45467 | 6. Feature montage giant verbs | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 1365 | 45500 | 6. Feature montage giant verbs | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 1366 | 45533 | 6. Feature montage giant verbs | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1367 | 45567 | 6. Feature montage giant verbs | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1368 | 45600 | 6. Feature montage giant verbs | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1369 | 45633 | 6. Feature montage giant verbs | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1370 | 45667 | 6. Feature montage giant verbs | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 1371 | 45700 | 6. Feature montage giant verbs | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 1372 | 45733 | 6. Feature montage giant verbs | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 1373 | 45767 | 6. Feature montage giant verbs | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 1374 | 45800 | 6. Feature montage giant verbs | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 1375 | 45833 | 6. Feature montage giant verbs | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 1376 | 45867 | 6. Feature montage giant verbs | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 1377 | 45900 | 6. Feature montage giant verbs | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 1378 | 45933 | 6. Feature montage giant verbs | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1379 | 45967 | 6. Feature montage giant verbs | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1380 | 46000 | 6. Feature montage giant verbs | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1381 | 46033 | 6. Feature montage giant verbs | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1382 | 46067 | 6. Feature montage giant verbs | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1383 | 46100 | 6. Feature montage giant verbs | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 1384 | 46133 | 6. Feature montage giant verbs | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 1385 | 46167 | 6. Feature montage giant verbs | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 1386 | 46200 | 6. Feature montage giant verbs | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 1387 | 46233 | 6. Feature montage giant verbs | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 1388 | 46267 | 6. Feature montage giant verbs | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 1389 | 46300 | 6. Feature montage giant verbs | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 1390 | 46333 | 6. Feature montage giant verbs | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 1391 | 46367 | 6. Feature montage giant verbs | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1392 | 46400 | 6. Feature montage giant verbs | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1393 | 46433 | 6. Feature montage giant verbs | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1394 | 46467 | 6. Feature montage giant verbs | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1395 | 46500 | 6. Feature montage giant verbs | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 1396 | 46533 | 6. Feature montage giant verbs | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 1397 | 46567 | 6. Feature montage giant verbs | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 1398 | 46600 | 6. Feature montage giant verbs | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 1399 | 46633 | 6. Feature montage giant verbs | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1400 | 46667 | 6. Feature montage giant verbs | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1401 | 46700 | 6. Feature montage giant verbs | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1402 | 46733 | 6. Feature montage giant verbs | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1403 | 46767 | 6. Feature montage giant verbs | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1404 | 46800 | 6. Feature montage giant verbs | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 1405 | 46833 | 6. Feature montage giant verbs | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 1406 | 46867 | 6. Feature montage giant verbs | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 1407 | 46900 | 6. Feature montage giant verbs | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 1408 | 46933 | 6. Feature montage giant verbs | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 1409 | 46967 | 6. Feature montage giant verbs | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 1410 | 47000 | 6. Feature montage giant verbs | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 1411 | 47033 | 6. Feature montage giant verbs | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 1412 | 47067 | 6. Feature montage giant verbs | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1413 | 47100 | 6. Feature montage giant verbs | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1414 | 47133 | 6. Feature montage giant verbs | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1415 | 47167 | 6. Feature montage giant verbs | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1416 | 47200 | 6. Feature montage giant verbs | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1417 | 47233 | 6. Feature montage giant verbs | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1418 | 47267 | 6. Feature montage giant verbs | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1419 | 47300 | 6. Feature montage giant verbs | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1420 | 47333 | 6. Feature montage giant verbs | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1421 | 47367 | 6. Feature montage giant verbs | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1422 | 47400 | 6. Feature montage giant verbs | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1423 | 47433 | 6. Feature montage giant verbs | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1424 | 47467 | 6. Feature montage giant verbs | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1425 | 47500 | 6. Feature montage giant verbs | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 1426 | 47533 | 6. Feature montage giant verbs | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 1427 | 47567 | 6. Feature montage giant verbs | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 1428 | 47600 | 6. Feature montage giant verbs | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 1429 | 47633 | 6. Feature montage giant verbs | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1430 | 47667 | 6. Feature montage giant verbs | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1431 | 47700 | 6. Feature montage giant verbs | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1432 | 47733 | 6. Feature montage giant verbs | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1433 | 47767 | 6. Feature montage giant verbs | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 1434 | 47800 | 6. Feature montage giant verbs | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 1435 | 47833 | 6. Feature montage giant verbs | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 1436 | 47867 | 6. Feature montage giant verbs | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 1437 | 47900 | 6. Feature montage giant verbs | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 1438 | 47933 | 6. Feature montage giant verbs | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 1439 | 47967 | 6. Feature montage giant verbs | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 1440 | 48000 | 6. Feature montage giant verbs | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 1441 | 48033 | 6. Feature montage giant verbs | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1442 | 48067 | 6. Feature montage giant verbs | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1443 | 48100 | 6. Feature montage giant verbs | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1444 | 48133 | 6. Feature montage giant verbs | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1445 | 48167 | 6. Feature montage giant verbs | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1446 | 48200 | 6. Feature montage giant verbs | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 1447 | 48233 | 6. Feature montage giant verbs | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 1448 | 48267 | 6. Feature montage giant verbs | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 1449 | 48300 | 6. Feature montage giant verbs | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 1450 | 48333 | 6. Feature montage giant verbs | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1451 | 48367 | 6. Feature montage giant verbs | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1452 | 48400 | 6. Feature montage giant verbs | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1453 | 48433 | 6. Feature montage giant verbs | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1454 | 48467 | 6. Feature montage giant verbs | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1455 | 48500 | 6. Feature montage giant verbs | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1456 | 48533 | 6. Feature montage giant verbs | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1457 | 48567 | 6. Feature montage giant verbs | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1458 | 48600 | 6. Feature montage giant verbs | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 1459 | 48633 | 6. Feature montage giant verbs | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 1460 | 48667 | 6. Feature montage giant verbs | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 1461 | 48700 | 6. Feature montage giant verbs | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 1462 | 48733 | 6. Feature montage giant verbs | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1463 | 48767 | 6. Feature montage giant verbs | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1464 | 48800 | 6. Feature montage giant verbs | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1465 | 48833 | 6. Feature montage giant verbs | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1466 | 48867 | 6. Feature montage giant verbs | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1467 | 48900 | 6. Feature montage giant verbs | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 1468 | 48933 | 6. Feature montage giant verbs | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 1469 | 48967 | 6. Feature montage giant verbs | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 1470 | 49000 | 6. Feature montage giant verbs | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 1471 | 49033 | 6. Feature montage giant verbs | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1472 | 49067 | 6. Feature montage giant verbs | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1473 | 49100 | 6. Feature montage giant verbs | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1474 | 49133 | 6. Feature montage giant verbs | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1475 | 49167 | 6. Feature montage giant verbs | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 1476 | 49200 | 6. Feature montage giant verbs | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 1477 | 49233 | 6. Feature montage giant verbs | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 1478 | 49267 | 6. Feature montage giant verbs | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 1479 | 49300 | 6. Feature montage giant verbs | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 1480 | 49333 | 6. Feature montage giant verbs | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 1481 | 49367 | 6. Feature montage giant verbs | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 1482 | 49400 | 6. Feature montage giant verbs | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 1483 | 49433 | 6. Feature montage giant verbs | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1484 | 49467 | 6. Feature montage giant verbs | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1485 | 49500 | 6. Feature montage giant verbs | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1486 | 49533 | 6. Feature montage giant verbs | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1487 | 49567 | 6. Feature montage giant verbs | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1488 | 49600 | 6. Feature montage giant verbs | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 1489 | 49633 | 6. Feature montage giant verbs | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 1490 | 49667 | 6. Feature montage giant verbs | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 1491 | 49700 | 6. Feature montage giant verbs | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 1492 | 49733 | 6. Feature montage giant verbs | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1493 | 49767 | 6. Feature montage giant verbs | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1494 | 49800 | 6. Feature montage giant verbs | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1495 | 49833 | 6. Feature montage giant verbs | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1496 | 49867 | 6. Feature montage giant verbs | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 1497 | 49900 | 6. Feature montage giant verbs | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 1498 | 49933 | 6. Feature montage giant verbs | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 1499 | 49967 | 6. Feature montage giant verbs | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 1500 | 50000 | 6. Feature montage giant verbs | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 1501 | 50033 | 6. Feature montage giant verbs | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 1502 | 50067 | 6. Feature montage giant verbs | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 1503 | 50100 | 6. Feature montage giant verbs | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 1504 | 50133 | 6. Feature montage giant verbs | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1505 | 50167 | 6. Feature montage giant verbs | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1506 | 50200 | 6. Feature montage giant verbs | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1507 | 50233 | 6. Feature montage giant verbs | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1508 | 50267 | 6. Feature montage giant verbs | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1509 | 50300 | 6. Feature montage giant verbs | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 1510 | 50333 | 6. Feature montage giant verbs | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 1511 | 50367 | 6. Feature montage giant verbs | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 1512 | 50400 | 6. Feature montage giant verbs | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 1513 | 50433 | 6. Feature montage giant verbs | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1514 | 50467 | 6. Feature montage giant verbs | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1515 | 50500 | 6. Feature montage giant verbs | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1516 | 50533 | 6. Feature montage giant verbs | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1517 | 50567 | 6. Feature montage giant verbs | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1518 | 50600 | 6. Feature montage giant verbs | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1519 | 50633 | 6. Feature montage giant verbs | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1520 | 50667 | 6. Feature montage giant verbs | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1521 | 50700 | 6. Feature montage giant verbs | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1522 | 50733 | 6. Feature montage giant verbs | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1523 | 50767 | 6. Feature montage giant verbs | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1524 | 50800 | 6. Feature montage giant verbs | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1525 | 50833 | 6. Feature montage giant verbs | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1526 | 50867 | 6. Feature montage giant verbs | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1527 | 50900 | 6. Feature montage giant verbs | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1528 | 50933 | 6. Feature montage giant verbs | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1529 | 50967 | 6. Feature montage giant verbs | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1530 | 51000 | 6. Feature montage giant verbs | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1531 | 51033 | 6. Feature montage giant verbs | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1532 | 51067 | 6. Feature montage giant verbs | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1533 | 51100 | 6. Feature montage giant verbs | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1534 | 51133 | 6. Feature montage giant verbs | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1535 | 51167 | 6. Feature montage giant verbs | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1536 | 51200 | 6. Feature montage giant verbs | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1537 | 51233 | 6. Feature montage giant verbs | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1538 | 51267 | 6. Feature montage giant verbs | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1539 | 51300 | 6. Feature montage giant verbs | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1540 | 51333 | 6. Feature montage giant verbs | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1541 | 51367 | 6. Feature montage giant verbs | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1542 | 51400 | 6. Feature montage giant verbs | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1543 | 51433 | 6. Feature montage giant verbs | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1544 | 51467 | 6. Feature montage giant verbs | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1545 | 51500 | 6. Feature montage giant verbs | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1546 | 51533 | 6. Feature montage giant verbs | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1547 | 51567 | 6. Feature montage giant verbs | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1548 | 51600 | 6. Feature montage giant verbs | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1549 | 51633 | 6. Feature montage giant verbs | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1550 | 51667 | 6. Feature montage giant verbs | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1551 | 51700 | 6. Feature montage giant verbs | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1552 | 51733 | 6. Feature montage giant verbs | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1553 | 51767 | 6. Feature montage giant verbs | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1554 | 51800 | 6. Feature montage giant verbs | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1555 | 51833 | 6. Feature montage giant verbs | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 1556 | 51867 | 6. Feature montage giant verbs | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 1557 | 51900 | 6. Feature montage giant verbs | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 1558 | 51933 | 6. Feature montage giant verbs | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 1559 | 51967 | 6. Feature montage giant verbs | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1560 | 52000 | 6. Feature montage giant verbs | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1561 | 52033 | 6. Feature montage giant verbs | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1562 | 52067 | 6. Feature montage giant verbs | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1563 | 52100 | 6. Feature montage giant verbs | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1564 | 52133 | 6. Feature montage giant verbs | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1565 | 52167 | 6. Feature montage giant verbs | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1566 | 52200 | 6. Feature montage giant verbs | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1567 | 52233 | 6. Feature montage giant verbs | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1568 | 52267 | 6. Feature montage giant verbs | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1569 | 52300 | 6. Feature montage giant verbs | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1570 | 52333 | 6. Feature montage giant verbs | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1571 | 52367 | 6. Feature montage giant verbs | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1572 | 52400 | 6. Feature montage giant verbs | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1573 | 52433 | 6. Feature montage giant verbs | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1574 | 52467 | 6. Feature montage giant verbs | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1575 | 52500 | 6. Feature montage giant verbs | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1576 | 52533 | 6. Feature montage giant verbs | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1577 | 52567 | 6. Feature montage giant verbs | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1578 | 52600 | 6. Feature montage giant verbs | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1579 | 52633 | 6. Feature montage giant verbs | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1580 | 52667 | 6. Feature montage giant verbs | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1581 | 52700 | 6. Feature montage giant verbs | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1582 | 52733 | 6. Feature montage giant verbs | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1583 | 52767 | 6. Feature montage giant verbs | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1584 | 52800 | 6. Feature montage giant verbs | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1585 | 52833 | 6. Feature montage giant verbs | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1586 | 52867 | 6. Feature montage giant verbs | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1587 | 52900 | 6. Feature montage giant verbs | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1588 | 52933 | 6. Feature montage giant verbs | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |
| 1589 | 52967 | 6. Feature montage giant verbs | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |
| 1590 | 53000 | 7. Trust pills brick wall | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1591 | 53033 | 7. Trust pills brick wall | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1592 | 53067 | 7. Trust pills brick wall | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1593 | 53100 | 7. Trust pills brick wall | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1594 | 53133 | 7. Trust pills brick wall | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1595 | 53167 | 7. Trust pills brick wall | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1596 | 53200 | 7. Trust pills brick wall | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1597 | 53233 | 7. Trust pills brick wall | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1598 | 53267 | 7. Trust pills brick wall | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1599 | 53300 | 7. Trust pills brick wall | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1600 | 53333 | 7. Trust pills brick wall | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1601 | 53367 | 7. Trust pills brick wall | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1602 | 53400 | 7. Trust pills brick wall | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1603 | 53433 | 7. Trust pills brick wall | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1604 | 53467 | 7. Trust pills brick wall | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1605 | 53500 | 7. Trust pills brick wall | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1606 | 53533 | 7. Trust pills brick wall | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1607 | 53567 | 7. Trust pills brick wall | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1608 | 53600 | 7. Trust pills brick wall | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1609 | 53633 | 7. Trust pills brick wall | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1610 | 53667 | 7. Trust pills brick wall | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1611 | 53700 | 7. Trust pills brick wall | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1612 | 53733 | 7. Trust pills brick wall | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1613 | 53767 | 7. Trust pills brick wall | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1614 | 53800 | 7. Trust pills brick wall | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1615 | 53833 | 7. Trust pills brick wall | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1616 | 53867 | 7. Trust pills brick wall | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1617 | 53900 | 7. Trust pills brick wall | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1618 | 53933 | 7. Trust pills brick wall | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1619 | 53967 | 7. Trust pills brick wall | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1620 | 54000 | 7. Trust pills brick wall | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1621 | 54033 | 7. Trust pills brick wall | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1622 | 54067 | 7. Trust pills brick wall | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1623 | 54100 | 7. Trust pills brick wall | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1624 | 54133 | 7. Trust pills brick wall | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1625 | 54167 | 7. Trust pills brick wall | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1626 | 54200 | 7. Trust pills brick wall | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1627 | 54233 | 7. Trust pills brick wall | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1628 | 54267 | 7. Trust pills brick wall | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1629 | 54300 | 7. Trust pills brick wall | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1630 | 54333 | 7. Trust pills brick wall | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1631 | 54367 | 7. Trust pills brick wall | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1632 | 54400 | 7. Trust pills brick wall | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1633 | 54433 | 7. Trust pills brick wall | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 1634 | 54467 | 7. Trust pills brick wall | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 1635 | 54500 | 7. Trust pills brick wall | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1636 | 54533 | 7. Trust pills brick wall | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1637 | 54567 | 7. Trust pills brick wall | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1638 | 54600 | 7. Trust pills brick wall | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1639 | 54633 | 7. Trust pills brick wall | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1640 | 54667 | 7. Trust pills brick wall | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1641 | 54700 | 7. Trust pills brick wall | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1642 | 54733 | 7. Trust pills brick wall | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1643 | 54767 | 7. Trust pills brick wall | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1644 | 54800 | 7. Trust pills brick wall | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1645 | 54833 | 7. Trust pills brick wall | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1646 | 54867 | 7. Trust pills brick wall | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1647 | 54900 | 7. Trust pills brick wall | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1648 | 54933 | 7. Trust pills brick wall | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1649 | 54967 | 7. Trust pills brick wall | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1650 | 55000 | 7. Trust pills brick wall | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1651 | 55033 | 7. Trust pills brick wall | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1652 | 55067 | 7. Trust pills brick wall | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1653 | 55100 | 7. Trust pills brick wall | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1654 | 55133 | 7. Trust pills brick wall | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1655 | 55167 | 7. Trust pills brick wall | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1656 | 55200 | 7. Trust pills brick wall | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1657 | 55233 | 7. Trust pills brick wall | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1658 | 55267 | 7. Trust pills brick wall | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1659 | 55300 | 7. Trust pills brick wall | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1660 | 55333 | 7. Trust pills brick wall | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1661 | 55367 | 7. Trust pills brick wall | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1662 | 55400 | 7. Trust pills brick wall | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1663 | 55433 | 7. Trust pills brick wall | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1664 | 55467 | 7. Trust pills brick wall | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1665 | 55500 | 7. Trust pills brick wall | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1666 | 55533 | 7. Trust pills brick wall | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1667 | 55567 | 7. Trust pills brick wall | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1668 | 55600 | 7. Trust pills brick wall | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1669 | 55633 | 7. Trust pills brick wall | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1670 | 55667 | 7. Trust pills brick wall | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1671 | 55700 | 7. Trust pills brick wall | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1672 | 55733 | 7. Trust pills brick wall | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1673 | 55767 | 7. Trust pills brick wall | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1674 | 55800 | 7. Trust pills brick wall | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1675 | 55833 | 7. Trust pills brick wall | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1676 | 55867 | 7. Trust pills brick wall | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1677 | 55900 | 7. Trust pills brick wall | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1678 | 55933 | 7. Trust pills brick wall | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1679 | 55967 | 7. Trust pills brick wall | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1680 | 56000 | 7. Trust pills brick wall | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1681 | 56033 | 7. Trust pills brick wall | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1682 | 56067 | 7. Trust pills brick wall | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1683 | 56100 | 7. Trust pills brick wall | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1684 | 56133 | 7. Trust pills brick wall | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1685 | 56167 | 7. Trust pills brick wall | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1686 | 56200 | 7. Trust pills brick wall | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1687 | 56233 | 7. Trust pills brick wall | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1688 | 56267 | 7. Trust pills brick wall | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1689 | 56300 | 7. Trust pills brick wall | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1690 | 56333 | 7. Trust pills brick wall | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1691 | 56367 | 7. Trust pills brick wall | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1692 | 56400 | 7. Trust pills brick wall | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1693 | 56433 | 7. Trust pills brick wall | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1694 | 56467 | 7. Trust pills brick wall | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1695 | 56500 | 7. Trust pills brick wall | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1696 | 56533 | 7. Trust pills brick wall | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1697 | 56567 | 7. Trust pills brick wall | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1698 | 56600 | 7. Trust pills brick wall | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1699 | 56633 | 7. Trust pills brick wall | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 1700 | 56667 | 7. Trust pills brick wall | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 1701 | 56700 | 7. Trust pills brick wall | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 1702 | 56733 | 7. Trust pills brick wall | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1703 | 56767 | 7. Trust pills brick wall | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1704 | 56800 | 7. Trust pills brick wall | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 1705 | 56833 | 7. Trust pills brick wall | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 1706 | 56867 | 7. Trust pills brick wall | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 1707 | 56900 | 7. Trust pills brick wall | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 1708 | 56933 | 7. Trust pills brick wall | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 1709 | 56967 | 7. Trust pills brick wall | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1710 | 57000 | 7. Trust pills brick wall | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1711 | 57033 | 7. Trust pills brick wall | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 1712 | 57067 | 7. Trust pills brick wall | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 1713 | 57100 | 7. Trust pills brick wall | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 1714 | 57133 | 7. Trust pills brick wall | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 1715 | 57167 | 7. Trust pills brick wall | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 1716 | 57200 | 7. Trust pills brick wall | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1717 | 57233 | 7. Trust pills brick wall | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1718 | 57267 | 7. Trust pills brick wall | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 1719 | 57300 | 7. Trust pills brick wall | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 1720 | 57333 | 7. Trust pills brick wall | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 1721 | 57367 | 7. Trust pills brick wall | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1722 | 57400 | 7. Trust pills brick wall | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1723 | 57433 | 7. Trust pills brick wall | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 1724 | 57467 | 7. Trust pills brick wall | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 1725 | 57500 | 7. Trust pills brick wall | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 1726 | 57533 | 7. Trust pills brick wall | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 1727 | 57567 | 7. Trust pills brick wall | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 1728 | 57600 | 7. Trust pills brick wall | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1729 | 57633 | 7. Trust pills brick wall | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1730 | 57667 | 7. Trust pills brick wall | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 1731 | 57700 | 7. Trust pills brick wall | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1732 | 57733 | 7. Trust pills brick wall | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 1733 | 57767 | 7. Trust pills brick wall | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1734 | 57800 | 7. Trust pills brick wall | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1735 | 57833 | 7. Trust pills brick wall | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 1736 | 57867 | 7. Trust pills brick wall | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 1737 | 57900 | 7. Trust pills brick wall | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 1738 | 57933 | 7. Trust pills brick wall | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1739 | 57967 | 7. Trust pills brick wall | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1740 | 58000 | 7. Trust pills brick wall | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 1741 | 58033 | 7. Trust pills brick wall | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 1742 | 58067 | 7. Trust pills brick wall | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 1743 | 58100 | 7. Trust pills brick wall | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 1744 | 58133 | 7. Trust pills brick wall | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 1745 | 58167 | 7. Trust pills brick wall | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1746 | 58200 | 7. Trust pills brick wall | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1747 | 58233 | 7. Trust pills brick wall | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 1748 | 58267 | 7. Trust pills brick wall | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 1749 | 58300 | 7. Trust pills brick wall | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 1750 | 58333 | 7. Trust pills brick wall | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1751 | 58367 | 7. Trust pills brick wall | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1752 | 58400 | 7. Trust pills brick wall | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 1753 | 58433 | 7. Trust pills brick wall | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1754 | 58467 | 7. Trust pills brick wall | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 1755 | 58500 | 7. Trust pills brick wall | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 1756 | 58533 | 7. Trust pills brick wall | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 1757 | 58567 | 7. Trust pills brick wall | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1758 | 58600 | 7. Trust pills brick wall | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1759 | 58633 | 7. Trust pills brick wall | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 1760 | 58667 | 7. Trust pills brick wall | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 1761 | 58700 | 7. Trust pills brick wall | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 1762 | 58733 | 7. Trust pills brick wall | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1763 | 58767 | 7. Trust pills brick wall | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1764 | 58800 | 7. Trust pills brick wall | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 1765 | 58833 | 7. Trust pills brick wall | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 1766 | 58867 | 7. Trust pills brick wall | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 1767 | 58900 | 7. Trust pills brick wall | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 1768 | 58933 | 7. Trust pills brick wall | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 1769 | 58967 | 7. Trust pills brick wall | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1770 | 59000 | 7. Trust pills brick wall | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1771 | 59033 | 7. Trust pills brick wall | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 1772 | 59067 | 7. Trust pills brick wall | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 1773 | 59100 | 7. Trust pills brick wall | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 1774 | 59133 | 7. Trust pills brick wall | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1775 | 59167 | 7. Trust pills brick wall | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 1776 | 59200 | 7. Trust pills brick wall | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 1777 | 59233 | 7. Trust pills brick wall | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 1778 | 59267 | 7. Trust pills brick wall | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 1779 | 59300 | 7. Trust pills brick wall | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 1780 | 59333 | 7. Trust pills brick wall | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 1781 | 59367 | 7. Trust pills brick wall | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1782 | 59400 | 7. Trust pills brick wall | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1783 | 59433 | 7. Trust pills brick wall | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 1784 | 59467 | 7. Trust pills brick wall | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 1785 | 59500 | 7. Trust pills brick wall | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 1786 | 59533 | 7. Trust pills brick wall | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1787 | 59567 | 7. Trust pills brick wall | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 1788 | 59600 | 7. Trust pills brick wall | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1789 | 59633 | 7. Trust pills brick wall | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1790 | 59667 | 7. Trust pills brick wall | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 1791 | 59700 | 7. Trust pills brick wall | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1792 | 59733 | 7. Trust pills brick wall | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 1793 | 59767 | 7. Trust pills brick wall | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1794 | 59800 | 7. Trust pills brick wall | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1795 | 59833 | 7. Trust pills brick wall | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 1796 | 59867 | 7. Trust pills brick wall | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1797 | 59900 | 7. Trust pills brick wall | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 1798 | 59933 | 7. Trust pills brick wall | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1799 | 59967 | 7. Trust pills brick wall | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 1800 | 60000 | 7. Trust pills brick wall | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1801 | 60033 | 7. Trust pills brick wall | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1802 | 60067 | 7. Trust pills brick wall | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 1803 | 60100 | 7. Trust pills brick wall | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1804 | 60133 | 7. Trust pills brick wall | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 1805 | 60167 | 7. Trust pills brick wall | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1806 | 60200 | 7. Trust pills brick wall | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1807 | 60233 | 7. Trust pills brick wall | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 1808 | 60267 | 7. Trust pills brick wall | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1809 | 60300 | 7. Trust pills brick wall | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 1810 | 60333 | 7. Trust pills brick wall | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 1811 | 60367 | 7. Trust pills brick wall | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 1812 | 60400 | 7. Trust pills brick wall | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 1813 | 60433 | 7. Trust pills brick wall | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1814 | 60467 | 7. Trust pills brick wall | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 1815 | 60500 | 7. Trust pills brick wall | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1816 | 60533 | 7. Trust pills brick wall | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 1817 | 60567 | 7. Trust pills brick wall | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1818 | 60600 | 7. Trust pills brick wall | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1819 | 60633 | 7. Trust pills brick wall | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 1820 | 60667 | 7. Trust pills brick wall | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1821 | 60700 | 7. Trust pills brick wall | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 1822 | 60733 | 7. Trust pills brick wall | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1823 | 60767 | 7. Trust pills brick wall | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1824 | 60800 | 7. Trust pills brick wall | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 1825 | 60833 | 7. Trust pills brick wall | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1826 | 60867 | 7. Trust pills brick wall | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 1827 | 60900 | 7. Trust pills brick wall | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1828 | 60933 | 7. Trust pills brick wall | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 1829 | 60967 | 7. Trust pills brick wall | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |
| 1830 | 61000 | 8. Focus line + search CTA + lockup | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1831 | 61033 | 8. Focus line + search CTA + lockup | entrance | 0% | spike (ease-out) | glowing conversation thread + status pills |
| 1832 | 61067 | 8. Focus line + search CTA + lockup | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1833 | 61100 | 8. Focus line + search CTA + lockup | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1834 | 61133 | 8. Focus line + search CTA + lockup | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1835 | 61167 | 8. Focus line + search CTA + lockup | entrance | 1% | spike (ease-out) | glowing conversation thread + status pills |
| 1836 | 61200 | 8. Focus line + search CTA + lockup | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1837 | 61233 | 8. Focus line + search CTA + lockup | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1838 | 61267 | 8. Focus line + search CTA + lockup | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1839 | 61300 | 8. Focus line + search CTA + lockup | entrance | 2% | spike (ease-out) | glowing conversation thread + status pills |
| 1840 | 61333 | 8. Focus line + search CTA + lockup | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1841 | 61367 | 8. Focus line + search CTA + lockup | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1842 | 61400 | 8. Focus line + search CTA + lockup | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1843 | 61433 | 8. Focus line + search CTA + lockup | entrance | 3% | spike (ease-out) | glowing conversation thread + status pills |
| 1844 | 61467 | 8. Focus line + search CTA + lockup | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1845 | 61500 | 8. Focus line + search CTA + lockup | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1846 | 61533 | 8. Focus line + search CTA + lockup | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1847 | 61567 | 8. Focus line + search CTA + lockup | entrance | 4% | spike (ease-out) | glowing conversation thread + status pills |
| 1848 | 61600 | 8. Focus line + search CTA + lockup | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1849 | 61633 | 8. Focus line + search CTA + lockup | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1850 | 61667 | 8. Focus line + search CTA + lockup | entrance | 5% | spike (ease-out) | glowing conversation thread + status pills |
| 1851 | 61700 | 8. Focus line + search CTA + lockup | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1852 | 61733 | 8. Focus line + search CTA + lockup | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1853 | 61767 | 8. Focus line + search CTA + lockup | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1854 | 61800 | 8. Focus line + search CTA + lockup | entrance | 6% | spike (ease-out) | glowing conversation thread + status pills |
| 1855 | 61833 | 8. Focus line + search CTA + lockup | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1856 | 61867 | 8. Focus line + search CTA + lockup | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1857 | 61900 | 8. Focus line + search CTA + lockup | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1858 | 61933 | 8. Focus line + search CTA + lockup | entrance | 7% | spike (ease-out) | glowing conversation thread + status pills |
| 1859 | 61967 | 8. Focus line + search CTA + lockup | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1860 | 62000 | 8. Focus line + search CTA + lockup | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1861 | 62033 | 8. Focus line + search CTA + lockup | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1862 | 62067 | 8. Focus line + search CTA + lockup | entrance | 8% | spike (ease-out) | glowing conversation thread + status pills |
| 1863 | 62100 | 8. Focus line + search CTA + lockup | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1864 | 62133 | 8. Focus line + search CTA + lockup | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1865 | 62167 | 8. Focus line + search CTA + lockup | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1866 | 62200 | 8. Focus line + search CTA + lockup | entrance | 9% | spike (ease-out) | glowing conversation thread + status pills |
| 1867 | 62233 | 8. Focus line + search CTA + lockup | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1868 | 62267 | 8. Focus line + search CTA + lockup | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1869 | 62300 | 8. Focus line + search CTA + lockup | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1870 | 62333 | 8. Focus line + search CTA + lockup | entrance | 10% | spike (ease-out) | glowing conversation thread + status pills |
| 1871 | 62367 | 8. Focus line + search CTA + lockup | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1872 | 62400 | 8. Focus line + search CTA + lockup | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1873 | 62433 | 8. Focus line + search CTA + lockup | entrance | 11% | spike (ease-out) | glowing conversation thread + status pills |
| 1874 | 62467 | 8. Focus line + search CTA + lockup | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1875 | 62500 | 8. Focus line + search CTA + lockup | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1876 | 62533 | 8. Focus line + search CTA + lockup | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1877 | 62567 | 8. Focus line + search CTA + lockup | entrance | 12% | spike (ease-out) | glowing conversation thread + status pills |
| 1878 | 62600 | 8. Focus line + search CTA + lockup | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1879 | 62633 | 8. Focus line + search CTA + lockup | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1880 | 62667 | 8. Focus line + search CTA + lockup | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1881 | 62700 | 8. Focus line + search CTA + lockup | entrance | 13% | spike (ease-out) | glowing conversation thread + status pills |
| 1882 | 62733 | 8. Focus line + search CTA + lockup | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1883 | 62767 | 8. Focus line + search CTA + lockup | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1884 | 62800 | 8. Focus line + search CTA + lockup | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1885 | 62833 | 8. Focus line + search CTA + lockup | entrance | 14% | spike (ease-out) | glowing conversation thread + status pills |
| 1886 | 62867 | 8. Focus line + search CTA + lockup | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1887 | 62900 | 8. Focus line + search CTA + lockup | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1888 | 62933 | 8. Focus line + search CTA + lockup | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1889 | 62967 | 8. Focus line + search CTA + lockup | entrance | 15% | spike (ease-out) | glowing conversation thread + status pills |
| 1890 | 63000 | 8. Focus line + search CTA + lockup | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1891 | 63033 | 8. Focus line + search CTA + lockup | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1892 | 63067 | 8. Focus line + search CTA + lockup | entrance | 16% | spike (ease-out) | glowing conversation thread + status pills |
| 1893 | 63100 | 8. Focus line + search CTA + lockup | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1894 | 63133 | 8. Focus line + search CTA + lockup | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1895 | 63167 | 8. Focus line + search CTA + lockup | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1896 | 63200 | 8. Focus line + search CTA + lockup | entrance | 17% | spike (ease-out) | glowing conversation thread + status pills |
| 1897 | 63233 | 8. Focus line + search CTA + lockup | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 1898 | 63267 | 8. Focus line + search CTA + lockup | entrance | 18% | spike (ease-out) | glowing conversation thread + status pills |
| 1899 | 63300 | 8. Focus line + search CTA + lockup | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 1900 | 63333 | 8. Focus line + search CTA + lockup | develop/hold | 18% | drift/hold | glowing conversation thread + status pills |
| 1901 | 63367 | 8. Focus line + search CTA + lockup | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1902 | 63400 | 8. Focus line + search CTA + lockup | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1903 | 63433 | 8. Focus line + search CTA + lockup | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1904 | 63467 | 8. Focus line + search CTA + lockup | develop/hold | 19% | drift/hold | glowing conversation thread + status pills |
| 1905 | 63500 | 8. Focus line + search CTA + lockup | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1906 | 63533 | 8. Focus line + search CTA + lockup | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1907 | 63567 | 8. Focus line + search CTA + lockup | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1908 | 63600 | 8. Focus line + search CTA + lockup | develop/hold | 20% | drift/hold | glowing conversation thread + status pills |
| 1909 | 63633 | 8. Focus line + search CTA + lockup | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1910 | 63667 | 8. Focus line + search CTA + lockup | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1911 | 63700 | 8. Focus line + search CTA + lockup | develop/hold | 21% | drift/hold | glowing conversation thread + status pills |
| 1912 | 63733 | 8. Focus line + search CTA + lockup | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1913 | 63767 | 8. Focus line + search CTA + lockup | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1914 | 63800 | 8. Focus line + search CTA + lockup | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1915 | 63833 | 8. Focus line + search CTA + lockup | develop/hold | 22% | drift/hold | glowing conversation thread + status pills |
| 1916 | 63867 | 8. Focus line + search CTA + lockup | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1917 | 63900 | 8. Focus line + search CTA + lockup | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1918 | 63933 | 8. Focus line + search CTA + lockup | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1919 | 63967 | 8. Focus line + search CTA + lockup | develop/hold | 23% | drift/hold | glowing conversation thread + status pills |
| 1920 | 64000 | 8. Focus line + search CTA + lockup | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1921 | 64033 | 8. Focus line + search CTA + lockup | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1922 | 64067 | 8. Focus line + search CTA + lockup | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1923 | 64100 | 8. Focus line + search CTA + lockup | develop/hold | 24% | drift/hold | glowing conversation thread + status pills |
| 1924 | 64133 | 8. Focus line + search CTA + lockup | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1925 | 64167 | 8. Focus line + search CTA + lockup | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1926 | 64200 | 8. Focus line + search CTA + lockup | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1927 | 64233 | 8. Focus line + search CTA + lockup | develop/hold | 25% | drift/hold | glowing conversation thread + status pills |
| 1928 | 64267 | 8. Focus line + search CTA + lockup | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1929 | 64300 | 8. Focus line + search CTA + lockup | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1930 | 64333 | 8. Focus line + search CTA + lockup | develop/hold | 26% | drift/hold | glowing conversation thread + status pills |
| 1931 | 64367 | 8. Focus line + search CTA + lockup | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1932 | 64400 | 8. Focus line + search CTA + lockup | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1933 | 64433 | 8. Focus line + search CTA + lockup | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1934 | 64467 | 8. Focus line + search CTA + lockup | develop/hold | 27% | drift/hold | glowing conversation thread + status pills |
| 1935 | 64500 | 8. Focus line + search CTA + lockup | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1936 | 64533 | 8. Focus line + search CTA + lockup | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1937 | 64567 | 8. Focus line + search CTA + lockup | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1938 | 64600 | 8. Focus line + search CTA + lockup | develop/hold | 28% | drift/hold | glowing conversation thread + status pills |
| 1939 | 64633 | 8. Focus line + search CTA + lockup | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1940 | 64667 | 8. Focus line + search CTA + lockup | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1941 | 64700 | 8. Focus line + search CTA + lockup | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1942 | 64733 | 8. Focus line + search CTA + lockup | develop/hold | 29% | drift/hold | glowing conversation thread + status pills |
| 1943 | 64767 | 8. Focus line + search CTA + lockup | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1944 | 64800 | 8. Focus line + search CTA + lockup | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1945 | 64833 | 8. Focus line + search CTA + lockup | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1946 | 64867 | 8. Focus line + search CTA + lockup | develop/hold | 30% | drift/hold | glowing conversation thread + status pills |
| 1947 | 64900 | 8. Focus line + search CTA + lockup | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1948 | 64933 | 8. Focus line + search CTA + lockup | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1949 | 64967 | 8. Focus line + search CTA + lockup | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1950 | 65000 | 8. Focus line + search CTA + lockup | develop/hold | 31% | drift/hold | glowing conversation thread + status pills |
| 1951 | 65033 | 8. Focus line + search CTA + lockup | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1952 | 65067 | 8. Focus line + search CTA + lockup | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1953 | 65100 | 8. Focus line + search CTA + lockup | develop/hold | 32% | drift/hold | glowing conversation thread + status pills |
| 1954 | 65133 | 8. Focus line + search CTA + lockup | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1955 | 65167 | 8. Focus line + search CTA + lockup | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1956 | 65200 | 8. Focus line + search CTA + lockup | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1957 | 65233 | 8. Focus line + search CTA + lockup | develop/hold | 33% | drift/hold | glowing conversation thread + status pills |
| 1958 | 65267 | 8. Focus line + search CTA + lockup | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1959 | 65300 | 8. Focus line + search CTA + lockup | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1960 | 65333 | 8. Focus line + search CTA + lockup | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1961 | 65367 | 8. Focus line + search CTA + lockup | develop/hold | 34% | drift/hold | glowing conversation thread + status pills |
| 1962 | 65400 | 8. Focus line + search CTA + lockup | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1963 | 65433 | 8. Focus line + search CTA + lockup | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1964 | 65467 | 8. Focus line + search CTA + lockup | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1965 | 65500 | 8. Focus line + search CTA + lockup | develop/hold | 35% | drift/hold | glowing conversation thread + status pills |
| 1966 | 65533 | 8. Focus line + search CTA + lockup | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1967 | 65567 | 8. Focus line + search CTA + lockup | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1968 | 65600 | 8. Focus line + search CTA + lockup | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1969 | 65633 | 8. Focus line + search CTA + lockup | develop/hold | 36% | drift/hold | glowing conversation thread + status pills |
| 1970 | 65667 | 8. Focus line + search CTA + lockup | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1971 | 65700 | 8. Focus line + search CTA + lockup | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1972 | 65733 | 8. Focus line + search CTA + lockup | develop/hold | 37% | drift/hold | glowing conversation thread + status pills |
| 1973 | 65767 | 8. Focus line + search CTA + lockup | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1974 | 65800 | 8. Focus line + search CTA + lockup | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1975 | 65833 | 8. Focus line + search CTA + lockup | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1976 | 65867 | 8. Focus line + search CTA + lockup | develop/hold | 38% | drift/hold | glowing conversation thread + status pills |
| 1977 | 65900 | 8. Focus line + search CTA + lockup | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1978 | 65933 | 8. Focus line + search CTA + lockup | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1979 | 65967 | 8. Focus line + search CTA + lockup | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1980 | 66000 | 8. Focus line + search CTA + lockup | develop/hold | 39% | drift/hold | glowing conversation thread + status pills |
| 1981 | 66033 | 8. Focus line + search CTA + lockup | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1982 | 66067 | 8. Focus line + search CTA + lockup | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1983 | 66100 | 8. Focus line + search CTA + lockup | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1984 | 66133 | 8. Focus line + search CTA + lockup | develop/hold | 40% | drift/hold | glowing conversation thread + status pills |
| 1985 | 66167 | 8. Focus line + search CTA + lockup | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1986 | 66200 | 8. Focus line + search CTA + lockup | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1987 | 66233 | 8. Focus line + search CTA + lockup | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1988 | 66267 | 8. Focus line + search CTA + lockup | develop/hold | 41% | drift/hold | glowing conversation thread + status pills |
| 1989 | 66300 | 8. Focus line + search CTA + lockup | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1990 | 66333 | 8. Focus line + search CTA + lockup | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1991 | 66367 | 8. Focus line + search CTA + lockup | develop/hold | 42% | drift/hold | glowing conversation thread + status pills |
| 1992 | 66400 | 8. Focus line + search CTA + lockup | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1993 | 66433 | 8. Focus line + search CTA + lockup | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1994 | 66467 | 8. Focus line + search CTA + lockup | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1995 | 66500 | 8. Focus line + search CTA + lockup | develop/hold | 43% | drift/hold | glowing conversation thread + status pills |
| 1996 | 66533 | 8. Focus line + search CTA + lockup | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1997 | 66567 | 8. Focus line + search CTA + lockup | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1998 | 66600 | 8. Focus line + search CTA + lockup | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 1999 | 66633 | 8. Focus line + search CTA + lockup | develop/hold | 44% | drift/hold | glowing conversation thread + status pills |
| 2000 | 66667 | 8. Focus line + search CTA + lockup | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 2001 | 66700 | 8. Focus line + search CTA + lockup | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 2002 | 66733 | 8. Focus line + search CTA + lockup | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 2003 | 66767 | 8. Focus line + search CTA + lockup | develop/hold | 45% | drift/hold | glowing conversation thread + status pills |
| 2004 | 66800 | 8. Focus line + search CTA + lockup | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 2005 | 66833 | 8. Focus line + search CTA + lockup | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 2006 | 66867 | 8. Focus line + search CTA + lockup | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 2007 | 66900 | 8. Focus line + search CTA + lockup | develop/hold | 46% | drift/hold | glowing conversation thread + status pills |
| 2008 | 66933 | 8. Focus line + search CTA + lockup | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 2009 | 66967 | 8. Focus line + search CTA + lockup | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 2010 | 67000 | 8. Focus line + search CTA + lockup | develop/hold | 47% | drift/hold | glowing conversation thread + status pills |
| 2011 | 67033 | 8. Focus line + search CTA + lockup | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 2012 | 67067 | 8. Focus line + search CTA + lockup | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 2013 | 67100 | 8. Focus line + search CTA + lockup | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 2014 | 67133 | 8. Focus line + search CTA + lockup | develop/hold | 48% | drift/hold | glowing conversation thread + status pills |
| 2015 | 67167 | 8. Focus line + search CTA + lockup | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 2016 | 67200 | 8. Focus line + search CTA + lockup | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 2017 | 67233 | 8. Focus line + search CTA + lockup | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 2018 | 67267 | 8. Focus line + search CTA + lockup | develop/hold | 49% | drift/hold | glowing conversation thread + status pills |
| 2019 | 67300 | 8. Focus line + search CTA + lockup | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 2020 | 67333 | 8. Focus line + search CTA + lockup | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 2021 | 67367 | 8. Focus line + search CTA + lockup | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 2022 | 67400 | 8. Focus line + search CTA + lockup | develop/hold | 50% | drift/hold | glowing conversation thread + status pills |
| 2023 | 67433 | 8. Focus line + search CTA + lockup | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 2024 | 67467 | 8. Focus line + search CTA + lockup | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 2025 | 67500 | 8. Focus line + search CTA + lockup | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 2026 | 67533 | 8. Focus line + search CTA + lockup | develop/hold | 51% | drift/hold | glowing conversation thread + status pills |
| 2027 | 67567 | 8. Focus line + search CTA + lockup | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 2028 | 67600 | 8. Focus line + search CTA + lockup | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 2029 | 67633 | 8. Focus line + search CTA + lockup | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 2030 | 67667 | 8. Focus line + search CTA + lockup | develop/hold | 52% | drift/hold | glowing conversation thread + status pills |
| 2031 | 67700 | 8. Focus line + search CTA + lockup | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 2032 | 67733 | 8. Focus line + search CTA + lockup | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 2033 | 67767 | 8. Focus line + search CTA + lockup | develop/hold | 53% | drift/hold | glowing conversation thread + status pills |
| 2034 | 67800 | 8. Focus line + search CTA + lockup | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 2035 | 67833 | 8. Focus line + search CTA + lockup | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 2036 | 67867 | 8. Focus line + search CTA + lockup | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 2037 | 67900 | 8. Focus line + search CTA + lockup | develop/hold | 54% | drift/hold | glowing conversation thread + status pills |
| 2038 | 67933 | 8. Focus line + search CTA + lockup | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 2039 | 67967 | 8. Focus line + search CTA + lockup | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 2040 | 68000 | 8. Focus line + search CTA + lockup | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 2041 | 68033 | 8. Focus line + search CTA + lockup | develop/hold | 55% | drift/hold | glowing conversation thread + status pills |
| 2042 | 68067 | 8. Focus line + search CTA + lockup | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 2043 | 68100 | 8. Focus line + search CTA + lockup | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 2044 | 68133 | 8. Focus line + search CTA + lockup | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 2045 | 68167 | 8. Focus line + search CTA + lockup | develop/hold | 56% | drift/hold | glowing conversation thread + status pills |
| 2046 | 68200 | 8. Focus line + search CTA + lockup | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 2047 | 68233 | 8. Focus line + search CTA + lockup | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 2048 | 68267 | 8. Focus line + search CTA + lockup | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 2049 | 68300 | 8. Focus line + search CTA + lockup | develop/hold | 57% | drift/hold | glowing conversation thread + status pills |
| 2050 | 68333 | 8. Focus line + search CTA + lockup | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 2051 | 68367 | 8. Focus line + search CTA + lockup | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 2052 | 68400 | 8. Focus line + search CTA + lockup | develop/hold | 58% | drift/hold | glowing conversation thread + status pills |
| 2053 | 68433 | 8. Focus line + search CTA + lockup | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 2054 | 68467 | 8. Focus line + search CTA + lockup | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 2055 | 68500 | 8. Focus line + search CTA + lockup | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 2056 | 68533 | 8. Focus line + search CTA + lockup | develop/hold | 59% | drift/hold | glowing conversation thread + status pills |
| 2057 | 68567 | 8. Focus line + search CTA + lockup | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 2058 | 68600 | 8. Focus line + search CTA + lockup | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 2059 | 68633 | 8. Focus line + search CTA + lockup | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 2060 | 68667 | 8. Focus line + search CTA + lockup | develop/hold | 60% | drift/hold | glowing conversation thread + status pills |
| 2061 | 68700 | 8. Focus line + search CTA + lockup | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 2062 | 68733 | 8. Focus line + search CTA + lockup | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 2063 | 68767 | 8. Focus line + search CTA + lockup | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 2064 | 68800 | 8. Focus line + search CTA + lockup | develop/hold | 61% | drift/hold | glowing conversation thread + status pills |
| 2065 | 68833 | 8. Focus line + search CTA + lockup | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 2066 | 68867 | 8. Focus line + search CTA + lockup | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 2067 | 68900 | 8. Focus line + search CTA + lockup | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 2068 | 68933 | 8. Focus line + search CTA + lockup | develop/hold | 62% | drift/hold | glowing conversation thread + status pills |
| 2069 | 68967 | 8. Focus line + search CTA + lockup | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 2070 | 69000 | 8. Focus line + search CTA + lockup | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 2071 | 69033 | 8. Focus line + search CTA + lockup | develop/hold | 63% | drift/hold | glowing conversation thread + status pills |
| 2072 | 69067 | 8. Focus line + search CTA + lockup | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 2073 | 69100 | 8. Focus line + search CTA + lockup | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 2074 | 69133 | 8. Focus line + search CTA + lockup | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 2075 | 69167 | 8. Focus line + search CTA + lockup | develop/hold | 64% | drift/hold | glowing conversation thread + status pills |
| 2076 | 69200 | 8. Focus line + search CTA + lockup | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 2077 | 69233 | 8. Focus line + search CTA + lockup | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 2078 | 69267 | 8. Focus line + search CTA + lockup | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 2079 | 69300 | 8. Focus line + search CTA + lockup | develop/hold | 65% | drift/hold | glowing conversation thread + status pills |
| 2080 | 69333 | 8. Focus line + search CTA + lockup | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 2081 | 69367 | 8. Focus line + search CTA + lockup | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 2082 | 69400 | 8. Focus line + search CTA + lockup | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 2083 | 69433 | 8. Focus line + search CTA + lockup | develop/hold | 66% | drift/hold | glowing conversation thread + status pills |
| 2084 | 69467 | 8. Focus line + search CTA + lockup | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 2085 | 69500 | 8. Focus line + search CTA + lockup | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 2086 | 69533 | 8. Focus line + search CTA + lockup | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 2087 | 69567 | 8. Focus line + search CTA + lockup | develop/hold | 67% | drift/hold | glowing conversation thread + status pills |
| 2088 | 69600 | 8. Focus line + search CTA + lockup | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 2089 | 69633 | 8. Focus line + search CTA + lockup | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 2090 | 69667 | 8. Focus line + search CTA + lockup | develop/hold | 68% | drift/hold | glowing conversation thread + status pills |
| 2091 | 69700 | 8. Focus line + search CTA + lockup | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 2092 | 69733 | 8. Focus line + search CTA + lockup | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 2093 | 69767 | 8. Focus line + search CTA + lockup | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 2094 | 69800 | 8. Focus line + search CTA + lockup | develop/hold | 69% | drift/hold | glowing conversation thread + status pills |
| 2095 | 69833 | 8. Focus line + search CTA + lockup | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 2096 | 69867 | 8. Focus line + search CTA + lockup | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 2097 | 69900 | 8. Focus line + search CTA + lockup | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 2098 | 69933 | 8. Focus line + search CTA + lockup | develop/hold | 70% | drift/hold | glowing conversation thread + status pills |
| 2099 | 69967 | 8. Focus line + search CTA + lockup | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 2100 | 70000 | 8. Focus line + search CTA + lockup | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 2101 | 70033 | 8. Focus line + search CTA + lockup | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 2102 | 70067 | 8. Focus line + search CTA + lockup | develop/hold | 71% | drift/hold | glowing conversation thread + status pills |
| 2103 | 70100 | 8. Focus line + search CTA + lockup | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 2104 | 70133 | 8. Focus line + search CTA + lockup | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 2105 | 70167 | 8. Focus line + search CTA + lockup | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 2106 | 70200 | 8. Focus line + search CTA + lockup | develop/hold | 72% | drift/hold | glowing conversation thread + status pills |
| 2107 | 70233 | 8. Focus line + search CTA + lockup | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 2108 | 70267 | 8. Focus line + search CTA + lockup | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 2109 | 70300 | 8. Focus line + search CTA + lockup | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 2110 | 70333 | 8. Focus line + search CTA + lockup | develop/hold | 73% | drift/hold | glowing conversation thread + status pills |
| 2111 | 70367 | 8. Focus line + search CTA + lockup | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 2112 | 70400 | 8. Focus line + search CTA + lockup | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 2113 | 70433 | 8. Focus line + search CTA + lockup | develop/hold | 74% | drift/hold | glowing conversation thread + status pills |
| 2114 | 70467 | 8. Focus line + search CTA + lockup | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 2115 | 70500 | 8. Focus line + search CTA + lockup | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 2116 | 70533 | 8. Focus line + search CTA + lockup | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 2117 | 70567 | 8. Focus line + search CTA + lockup | develop/hold | 75% | drift/hold | glowing conversation thread + status pills |
| 2118 | 70600 | 8. Focus line + search CTA + lockup | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 2119 | 70633 | 8. Focus line + search CTA + lockup | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 2120 | 70667 | 8. Focus line + search CTA + lockup | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 2121 | 70700 | 8. Focus line + search CTA + lockup | develop/hold | 76% | drift/hold | glowing conversation thread + status pills |
| 2122 | 70733 | 8. Focus line + search CTA + lockup | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 2123 | 70767 | 8. Focus line + search CTA + lockup | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 2124 | 70800 | 8. Focus line + search CTA + lockup | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 2125 | 70833 | 8. Focus line + search CTA + lockup | develop/hold | 77% | drift/hold | glowing conversation thread + status pills |
| 2126 | 70867 | 8. Focus line + search CTA + lockup | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 2127 | 70900 | 8. Focus line + search CTA + lockup | develop/hold | 78% | drift/hold | glowing conversation thread + status pills |
| 2128 | 70933 | 8. Focus line + search CTA + lockup | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 2129 | 70967 | 8. Focus line + search CTA + lockup | payoff/settle | 78% | settle | glowing conversation thread + status pills |
| 2130 | 71000 | 8. Focus line + search CTA + lockup | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 2131 | 71033 | 8. Focus line + search CTA + lockup | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 2132 | 71067 | 8. Focus line + search CTA + lockup | payoff/settle | 79% | settle | glowing conversation thread + status pills |
| 2133 | 71100 | 8. Focus line + search CTA + lockup | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 2134 | 71133 | 8. Focus line + search CTA + lockup | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 2135 | 71167 | 8. Focus line + search CTA + lockup | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 2136 | 71200 | 8. Focus line + search CTA + lockup | payoff/settle | 80% | settle | glowing conversation thread + status pills |
| 2137 | 71233 | 8. Focus line + search CTA + lockup | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 2138 | 71267 | 8. Focus line + search CTA + lockup | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 2139 | 71300 | 8. Focus line + search CTA + lockup | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 2140 | 71333 | 8. Focus line + search CTA + lockup | payoff/settle | 81% | settle | glowing conversation thread + status pills |
| 2141 | 71367 | 8. Focus line + search CTA + lockup | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 2142 | 71400 | 8. Focus line + search CTA + lockup | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 2143 | 71433 | 8. Focus line + search CTA + lockup | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 2144 | 71467 | 8. Focus line + search CTA + lockup | payoff/settle | 82% | settle | glowing conversation thread + status pills |
| 2145 | 71500 | 8. Focus line + search CTA + lockup | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 2146 | 71533 | 8. Focus line + search CTA + lockup | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 2147 | 71567 | 8. Focus line + search CTA + lockup | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 2148 | 71600 | 8. Focus line + search CTA + lockup | payoff/settle | 83% | settle | glowing conversation thread + status pills |
| 2149 | 71633 | 8. Focus line + search CTA + lockup | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 2150 | 71667 | 8. Focus line + search CTA + lockup | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 2151 | 71700 | 8. Focus line + search CTA + lockup | payoff/settle | 84% | settle | glowing conversation thread + status pills |
| 2152 | 71733 | 8. Focus line + search CTA + lockup | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 2153 | 71767 | 8. Focus line + search CTA + lockup | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 2154 | 71800 | 8. Focus line + search CTA + lockup | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 2155 | 71833 | 8. Focus line + search CTA + lockup | payoff/settle | 85% | settle | glowing conversation thread + status pills |
| 2156 | 71867 | 8. Focus line + search CTA + lockup | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 2157 | 71900 | 8. Focus line + search CTA + lockup | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 2158 | 71933 | 8. Focus line + search CTA + lockup | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 2159 | 71967 | 8. Focus line + search CTA + lockup | payoff/settle | 86% | settle | glowing conversation thread + status pills |
| 2160 | 72000 | 8. Focus line + search CTA + lockup | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 2161 | 72033 | 8. Focus line + search CTA + lockup | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 2162 | 72067 | 8. Focus line + search CTA + lockup | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 2163 | 72100 | 8. Focus line + search CTA + lockup | payoff/settle | 87% | settle | glowing conversation thread + status pills |
| 2164 | 72133 | 8. Focus line + search CTA + lockup | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 2165 | 72167 | 8. Focus line + search CTA + lockup | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 2166 | 72200 | 8. Focus line + search CTA + lockup | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 2167 | 72233 | 8. Focus line + search CTA + lockup | payoff/settle | 88% | settle | glowing conversation thread + status pills |
| 2168 | 72267 | 8. Focus line + search CTA + lockup | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 2169 | 72300 | 8. Focus line + search CTA + lockup | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 2170 | 72333 | 8. Focus line + search CTA + lockup | payoff/settle | 89% | settle | glowing conversation thread + status pills |
| 2171 | 72367 | 8. Focus line + search CTA + lockup | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 2172 | 72400 | 8. Focus line + search CTA + lockup | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 2173 | 72433 | 8. Focus line + search CTA + lockup | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 2174 | 72467 | 8. Focus line + search CTA + lockup | payoff/settle | 90% | settle | glowing conversation thread + status pills |
| 2175 | 72500 | 8. Focus line + search CTA + lockup | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 2176 | 72533 | 8. Focus line + search CTA + lockup | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 2177 | 72567 | 8. Focus line + search CTA + lockup | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 2178 | 72600 | 8. Focus line + search CTA + lockup | payoff/settle | 91% | settle | glowing conversation thread + status pills |
| 2179 | 72633 | 8. Focus line + search CTA + lockup | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 2180 | 72667 | 8. Focus line + search CTA + lockup | payoff/settle | 92% | settle | glowing conversation thread + status pills |
| 2181 | 72700 | 8. Focus line + search CTA + lockup | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 2182 | 72733 | 8. Focus line + search CTA + lockup | exit/overlap | 92% | exit fast + overlap | glowing conversation thread + status pills |
| 2183 | 72767 | 8. Focus line + search CTA + lockup | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 2184 | 72800 | 8. Focus line + search CTA + lockup | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 2185 | 72833 | 8. Focus line + search CTA + lockup | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 2186 | 72867 | 8. Focus line + search CTA + lockup | exit/overlap | 93% | exit fast + overlap | glowing conversation thread + status pills |
| 2187 | 72900 | 8. Focus line + search CTA + lockup | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 2188 | 72933 | 8. Focus line + search CTA + lockup | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 2189 | 72967 | 8. Focus line + search CTA + lockup | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 2190 | 73000 | 8. Focus line + search CTA + lockup | exit/overlap | 94% | exit fast + overlap | glowing conversation thread + status pills |
| 2191 | 73033 | 8. Focus line + search CTA + lockup | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 2192 | 73067 | 8. Focus line + search CTA + lockup | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 2193 | 73100 | 8. Focus line + search CTA + lockup | exit/overlap | 95% | exit fast + overlap | glowing conversation thread + status pills |
| 2194 | 73133 | 8. Focus line + search CTA + lockup | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 2195 | 73167 | 8. Focus line + search CTA + lockup | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 2196 | 73200 | 8. Focus line + search CTA + lockup | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 2197 | 73233 | 8. Focus line + search CTA + lockup | exit/overlap | 96% | exit fast + overlap | glowing conversation thread + status pills |
| 2198 | 73267 | 8. Focus line + search CTA + lockup | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 2199 | 73300 | 8. Focus line + search CTA + lockup | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 2200 | 73333 | 8. Focus line + search CTA + lockup | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 2201 | 73367 | 8. Focus line + search CTA + lockup | exit/overlap | 97% | exit fast + overlap | glowing conversation thread + status pills |
| 2202 | 73400 | 8. Focus line + search CTA + lockup | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 2203 | 73433 | 8. Focus line + search CTA + lockup | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 2204 | 73467 | 8. Focus line + search CTA + lockup | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 2205 | 73500 | 8. Focus line + search CTA + lockup | exit/overlap | 98% | exit fast + overlap | glowing conversation thread + status pills |
| 2206 | 73533 | 8. Focus line + search CTA + lockup | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 2207 | 73567 | 8. Focus line + search CTA + lockup | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 2208 | 73600 | 8. Focus line + search CTA + lockup | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 2209 | 73633 | 8. Focus line + search CTA + lockup | exit/overlap | 99% | exit fast + overlap | glowing conversation thread + status pills |
| 2210 | 73667 | 8. Focus line + search CTA + lockup | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |
| 2211 | 73700 | 8. Focus line + search CTA + lockup | exit/overlap | 100% | exit fast + overlap | glowing conversation thread + status pills |

## Rebuild checklist for an original film using these patterns

- [ ] Brief filled, unknowns marked, no invented features/metrics/logos/UI states
- [ ] Promise-to-proof map: every claim has an immediate UI-state proof
- [ ] One protagonist, one accent, one typeface, one world (plus deliberate flips)
- [ ] Beat sheet with ms timings from the table above, adapted to duration/format
- [ ] Morph/shared-element transitions; hard cuts counted and justified
- [ ] Spike-and-hold rhythm; exits faster than entrances; holds scheduled as empty time
- [ ] Cursor intent: bezier path, dwell 200-500 ms, click dip 70-150 ms + ripple
- [ ] Sparse premium SFX on morph peaks/clicks/landings/logo only; -14 LUFS, TP ≤ -1 dBTP
- [ ] Frame-check first/mid/last of every beat; full-speed watch; first/last frame check
- [ ] Recompose per format, never centre-crop; captions/accessibility checked
- [ ] Never publish/upload/schedule/send without explicit approval

