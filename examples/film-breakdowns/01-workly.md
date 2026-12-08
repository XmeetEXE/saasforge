# Film breakdown — Workly (27.9s, 30fps)

Reference (link only, video not included; rights stay with owners): https://www.youtube.com/watch?v=YMWbH7xrTHk

Learn the patterns; never copy assets, layouts, copy, logos or UI. Timings are measured from frame analysis at native fps, ±1 frame. Easing names are equivalents inferred from spacing/blur, not project files. Colours read from compressed frames. Audio loudness only where stated; VO/SFX sync unverified unless noted.

- **World:** white canvas + saturated blue
- **Protagonist:** cyan dot + travelling folder card
- **Accent discipline:** one saturated blue; cyan only as the dot; product UI may be colourful inside the dashboard
- **Duration / frames:** 27900 ms / ~837 frames at 30fps (33.3 ms/frame)
- **Beats:** 8 measured beats below

## Essence

Chat-bubble chaos physically piles up until the frame is buried, the film asks 'Can't keep up?', then everything becomes clean, spacious blue-on-white UI. One argument: chaos to order, shown not said, ending on a quiet lockup.

## Colour system

Near-white/grey canvas; chaos state = saturated blue everywhere, calm state = mostly white with blue accents, so saturation itself is the story state. A 200 ms full-blue flash is punctuation, not decoration. Soft blue gradient glows sit in corners of later scenes, never hard shapes. Dashboard adds indigo/teal/magenta only inside the product UI: brand colour stays blue, product colour is allowed to be colourful.

Rules to extract: one accent owns identity; semantic colour only for state (success/alarm/warning); a warm colour used once in a cool film is a plot event; colour change = state change, never decoration; consistent light direction; glow/glass/gradient is the depth system; background is an actor with slow drift, never frozen, never competing.

## Typography

Sentence-case Inter-like sans, medium weight, never all-caps shouting. One idea per beat, blue keyword + black rest. Type enters fade+rise ~10px or word stagger; tracking (letter-spacing) animates during holds; exits scale down/fade while the next element takes the place.

General law: kinetic type is the caption. Sentence case, one idea per line, keyword in accent, pain word warm, brand word accent. Arriving text tinted/blurred, settled neutral. Exits blur+drift, tracking-out, shrink-to-corner or camera move, never plain fade alone. Small type + generous negative space = confidence.

## Camera

Slow push-ins (folder, dashboard), slight pan following the cursor drag, gentle orbit feel in the phone scene via rotationY plus background-circle parallax. No whip pans. Camera speed is slower than element speed: calm authority.

General law: calm camera, energetic objects. Slow push/pull/pan/orbit/tracking, dive to click target, pull back to reveal system. Whip is punctuation. UI planes enter 3D-tilted (perspective ~1200px, rotationY -15..-35deg, rotationX 8-18deg) and correct to front; cards lift toward camera 100-200 ms stagger; exit past camera with blur.

## Sound

Measured -9.64 LUFS integrated, true peak +1.88 dBTP (hot; do not copy). Loudness suggests a music-forward mix; SFX placement was not verified from frames. Production target remains about -14 LUFS, TP <= -1 dBTP, sparse SFX on pill landings, the flash, the drop, and the lockup.

## Beat timeline (ms)

| # | Start ms | End ms | Dur ms | % of film | Beat | Visual | Technique (measured) | Typography | Camera | Transition in |
|---|---|---|---|---|---|---|---|---|---|---|

| 1 | 0 | 4400 | 4400 | 15.8% | Hook chaos: pills bury the frame | Six message pills fly in, stack, tilt -8..+10deg and bury the frame; cyan dot drifts through | Pill entrances settle 400-600 ms ease-out with slight rotation overshoot; onsets ~130/700/1370/1930/2630/3270 ms, stagger 570-700 ms (readable chaos); earlier pills keep micro-drifting, never fully static | No headline yet; pill text is the type | Locked, slight push as weight builds | Cold open: hook element on screen inside 200 ms |
| 2 | 4400 | 6800 | 2399 | 8.6% | Question + blue flash | 'Can't keep up?' centres while pills slide down out; full-blue flash frames at 4967/5167 ms | Pills exit ~600 ms downward (direction continuity); question fade/scale in, letter-spacing widens during hold; flash = biggest motion-diff in the film | Sentence case, keyword emphasis, tracking animation on hold | Locked; flash does the camera's job | Morph: outgoing motion direction equals incoming entrance direction |
| 3 | 6800 | 9500 | 2700 | 9.7% | Reveal sentence, headline splits | 'Meet your new AI workspace' assembles word by word, colour sweep travels left to right, line scales up and splits | Words ~250 ms apart (7000/7250/7500/7750 ms); blue-to-black sweep ~1000 ms; folder card inserts between 'new' and 'AI workspace' ~9300 ms | Blue arriving word settles black; reading order is colour-coded | Slow push-in as line splits | Shared-element: headline makes room, product enters through type |
| 4 | 9500 | 13000 | 3500 | 12.5% | Folder drag into upload UI | Glass folder card, papers fan from folder top, hand cursor drags it into a dashed upload zone on a perspective-tilted dashboard plane | Drag path with pan follow; drop ~12300 ms, card shrinks into zone ~400 ms ease-in; zone glow pulse on drop; object continuity headline to UI | Support line small, subordinate to object | Push-in 9500-12000 ms, pan follows cursor | Object continuity: same folder travels, no cut |
| 5 | 13000 | 17000 | 4000 | 14.3% | Analytics dashboard | 'Built-in / Business analytics' type, dashboard rises, donut/bar/chart cards pop around it | Dashboard rise + rotationX settle ~800 ms; side cards pop stagger 150-200 ms, scale 0.9 to 1 + fade; sparkle accent pulses top-left | Two-line stack, keyword blue | Push-in, tilt corrects toward front | Rise-and-pop overlap, incoming starts before type settles |
| 6 | 17000 | 21000 | 4000 | 14.3% | Ribbon wipe to phone / AI bot | Blue 3D ribbon sweeps across; phone with chat floats, 'Chat With our AI Bot' | Ribbon peak motion 17200-17500 ms (~300 ms); phone rotationY sway, ribbon parallax slower than phone; type lines stagger ~150 ms, phone shifts right ~600 ms layout animation | Left-aligned stack, lines stagger in | Gentle orbit feel via rotationY + circle parallax | Shape wipe: ribbon is brand material, not a generic transition |
| 7 | 21000 | 24500 | 3500 | 12.5% | Payoff: no more chaos | 'No more chaos.' plus four notification cards floating over blurred UI | Cards slide/fade stagger over blurred dashboard; gentle float y sine +-6 px; background blur = depth without 3D | Short claim, long hold | Near locked, micro-drift only | Dissolve through blur; blue circles become ring lines |
| 8 | 24500 | 27900 | 3399 | 12.2% | Lockup | Logo + 'Turn messages into action.' then fade to black ~27000-27400 ms | Logo fade ~24700 ms, tagline words stagger ~120 ms, 1430 ms true hold (25600-27030 ms, motion <0.6) | Tagline sentence case, quiet | Locked; stillness is the confidence signal | Notifications dissolve to logo; final fade only at very end |

## Beat-by-beat deep notes

### Beat 1: Hook chaos: pills bury the frame (0-4400 ms, 4400 ms)

- **What is on screen:** Six message pills fly in, stack, tilt -8..+10deg and bury the frame; cyan dot drifts through.
- **Technique / measured timing:** Pill entrances settle 400-600 ms ease-out with slight rotation overshoot; onsets ~130/700/1370/1930/2630/3270 ms, stagger 570-700 ms (readable chaos); earlier pills keep micro-drifting, never fully static.
- **Typography role:** No headline yet; pill text is the type.
- **Camera:** Locked, slight push as weight builds.
- **Transition in:** Cold open: hook element on screen inside 200 ms.
- **Narrative job:** hook/recognition at 0-16% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 2: Question + blue flash (4400-6800 ms, 2400 ms)

- **What is on screen:** 'Can't keep up?' centres while pills slide down out; full-blue flash frames at 4967/5167 ms.
- **Technique / measured timing:** Pills exit ~600 ms downward (direction continuity); question fade/scale in, letter-spacing widens during hold; flash = biggest motion-diff in the film.
- **Typography role:** Sentence case, keyword emphasis, tracking animation on hold.
- **Camera:** Locked; flash does the camera's job.
- **Transition in:** Morph: outgoing motion direction equals incoming entrance direction.
- **Narrative job:** claim, demonstration or proof at 16-24% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 3: Reveal sentence, headline splits (6800-9500 ms, 2700 ms)

- **What is on screen:** 'Meet your new AI workspace' assembles word by word, colour sweep travels left to right, line scales up and splits.
- **Technique / measured timing:** Words ~250 ms apart (7000/7250/7500/7750 ms); blue-to-black sweep ~1000 ms; folder card inserts between 'new' and 'AI workspace' ~9300 ms.
- **Typography role:** Blue arriving word settles black; reading order is colour-coded.
- **Camera:** Slow push-in as line splits.
- **Transition in:** Shared-element: headline makes room, product enters through type.
- **Narrative job:** claim, demonstration or proof at 24-34% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 4: Folder drag into upload UI (9500-13000 ms, 3500 ms)

- **What is on screen:** Glass folder card, papers fan from folder top, hand cursor drags it into a dashed upload zone on a perspective-tilted dashboard plane.
- **Technique / measured timing:** Drag path with pan follow; drop ~12300 ms, card shrinks into zone ~400 ms ease-in; zone glow pulse on drop; object continuity headline to UI.
- **Typography role:** Support line small, subordinate to object.
- **Camera:** Push-in 9500-12000 ms, pan follows cursor.
- **Transition in:** Object continuity: same folder travels, no cut.
- **Narrative job:** claim, demonstration or proof at 34-47% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 5: Analytics dashboard (13000-17000 ms, 4000 ms)

- **What is on screen:** 'Built-in / Business analytics' type, dashboard rises, donut/bar/chart cards pop around it.
- **Technique / measured timing:** Dashboard rise + rotationX settle ~800 ms; side cards pop stagger 150-200 ms, scale 0.9 to 1 + fade; sparkle accent pulses top-left.
- **Typography role:** Two-line stack, keyword blue.
- **Camera:** Push-in, tilt corrects toward front.
- **Transition in:** Rise-and-pop overlap, incoming starts before type settles.
- **Narrative job:** claim, demonstration or proof at 47-61% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 6: Ribbon wipe to phone / AI bot (17000-21000 ms, 4000 ms)

- **What is on screen:** Blue 3D ribbon sweeps across; phone with chat floats, 'Chat With our AI Bot'.
- **Technique / measured timing:** Ribbon peak motion 17200-17500 ms (~300 ms); phone rotationY sway, ribbon parallax slower than phone; type lines stagger ~150 ms, phone shifts right ~600 ms layout animation.
- **Typography role:** Left-aligned stack, lines stagger in.
- **Camera:** Gentle orbit feel via rotationY + circle parallax.
- **Transition in:** Shape wipe: ribbon is brand material, not a generic transition.
- **Narrative job:** claim, demonstration or proof at 61-75% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 7: Payoff: no more chaos (21000-24500 ms, 3500 ms)

- **What is on screen:** 'No more chaos.' plus four notification cards floating over blurred UI.
- **Technique / measured timing:** Cards slide/fade stagger over blurred dashboard; gentle float y sine +-6 px; background blur = depth without 3D.
- **Typography role:** Short claim, long hold.
- **Camera:** Near locked, micro-drift only.
- **Transition in:** Dissolve through blur; blue circles become ring lines.
- **Narrative job:** claim, demonstration or proof at 75-88% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 8: Lockup (24500-27900 ms, 3400 ms)

- **What is on screen:** Logo + 'Turn messages into action.' then fade to black ~27000-27400 ms.
- **Technique / measured timing:** Logo fade ~24700 ms, tagline words stagger ~120 ms, 1430 ms true hold (25600-27030 ms, motion <0.6).
- **Typography role:** Tagline sentence case, quiet.
- **Camera:** Locked; stillness is the confidence signal.
- **Transition in:** Notifications dissolve to logo; final fade only at very end.
- **Narrative job:** lockup/memory at 88-100% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

## Transitions catalogue (this film)

- Beat 1 in: Cold open: hook element on screen inside 200 ms. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 2 in: Morph: outgoing motion direction equals incoming entrance direction. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 3 in: Shared-element: headline makes room, product enters through type. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 4 in: Object continuity: same folder travels, no cut. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 5 in: Rise-and-pop overlap, incoming starts before type settles. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 6 in: Shape wipe: ribbon is brand material, not a generic transition. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 7 in: Dissolve through blur; blue circles become ring lines. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 8 in: Notifications dissolve to logo; final fade only at very end. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.

## Steals (patterns, adapted — never assets)

1. **Pain made physical: messages literally bury the screen, so the problem needs no explanation.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
2. **Headline splits to let the product walk in between words; text makes room for product.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
3. **One travelling object (folder) as narrative thread from headline into the upload UI.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
4. **Flash-frame as a drum hit: 200 ms of full accent colour at the emotional turn.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
5. **Small dot as silent mascot / attention guide that survives from chaos into calm.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
6. **Payoff notifications as proof shown as UI state, not as a claim in type.**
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

| 0 | 0 | 1. Hook chaos: pills bury the frame | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 1 | 33 | 1. Hook chaos: pills bury the frame | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 2 | 67 | 1. Hook chaos: pills bury the frame | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 3 | 100 | 1. Hook chaos: pills bury the frame | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 4 | 133 | 1. Hook chaos: pills bury the frame | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 5 | 167 | 1. Hook chaos: pills bury the frame | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 6 | 200 | 1. Hook chaos: pills bury the frame | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 7 | 233 | 1. Hook chaos: pills bury the frame | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 8 | 267 | 1. Hook chaos: pills bury the frame | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 9 | 300 | 1. Hook chaos: pills bury the frame | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 10 | 333 | 1. Hook chaos: pills bury the frame | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 11 | 367 | 1. Hook chaos: pills bury the frame | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 12 | 400 | 1. Hook chaos: pills bury the frame | entrance | 9% | spike (ease-out) | cyan dot + travelling folder card |
| 13 | 433 | 1. Hook chaos: pills bury the frame | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 14 | 467 | 1. Hook chaos: pills bury the frame | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 15 | 500 | 1. Hook chaos: pills bury the frame | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 16 | 533 | 1. Hook chaos: pills bury the frame | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 17 | 567 | 1. Hook chaos: pills bury the frame | entrance | 13% | spike (ease-out) | cyan dot + travelling folder card |
| 18 | 600 | 1. Hook chaos: pills bury the frame | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 19 | 633 | 1. Hook chaos: pills bury the frame | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 20 | 667 | 1. Hook chaos: pills bury the frame | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 21 | 700 | 1. Hook chaos: pills bury the frame | entrance | 16% | spike (ease-out) | cyan dot + travelling folder card |
| 22 | 733 | 1. Hook chaos: pills bury the frame | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 23 | 767 | 1. Hook chaos: pills bury the frame | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 24 | 800 | 1. Hook chaos: pills bury the frame | develop/hold | 18% | drift/hold | cyan dot + travelling folder card |
| 25 | 833 | 1. Hook chaos: pills bury the frame | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 26 | 867 | 1. Hook chaos: pills bury the frame | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 27 | 900 | 1. Hook chaos: pills bury the frame | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 28 | 933 | 1. Hook chaos: pills bury the frame | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 29 | 967 | 1. Hook chaos: pills bury the frame | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 30 | 1000 | 1. Hook chaos: pills bury the frame | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 31 | 1033 | 1. Hook chaos: pills bury the frame | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 32 | 1067 | 1. Hook chaos: pills bury the frame | develop/hold | 24% | drift/hold | cyan dot + travelling folder card |
| 33 | 1100 | 1. Hook chaos: pills bury the frame | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 34 | 1133 | 1. Hook chaos: pills bury the frame | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 35 | 1167 | 1. Hook chaos: pills bury the frame | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 36 | 1200 | 1. Hook chaos: pills bury the frame | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 37 | 1233 | 1. Hook chaos: pills bury the frame | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 38 | 1267 | 1. Hook chaos: pills bury the frame | develop/hold | 29% | drift/hold | cyan dot + travelling folder card |
| 39 | 1300 | 1. Hook chaos: pills bury the frame | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 40 | 1333 | 1. Hook chaos: pills bury the frame | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 41 | 1367 | 1. Hook chaos: pills bury the frame | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 42 | 1400 | 1. Hook chaos: pills bury the frame | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 43 | 1433 | 1. Hook chaos: pills bury the frame | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 44 | 1467 | 1. Hook chaos: pills bury the frame | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 45 | 1500 | 1. Hook chaos: pills bury the frame | develop/hold | 34% | drift/hold | cyan dot + travelling folder card |
| 46 | 1533 | 1. Hook chaos: pills bury the frame | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 47 | 1567 | 1. Hook chaos: pills bury the frame | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 48 | 1600 | 1. Hook chaos: pills bury the frame | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 49 | 1633 | 1. Hook chaos: pills bury the frame | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 50 | 1667 | 1. Hook chaos: pills bury the frame | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 51 | 1700 | 1. Hook chaos: pills bury the frame | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 52 | 1733 | 1. Hook chaos: pills bury the frame | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 53 | 1767 | 1. Hook chaos: pills bury the frame | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 54 | 1800 | 1. Hook chaos: pills bury the frame | develop/hold | 41% | drift/hold | cyan dot + travelling folder card |
| 55 | 1833 | 1. Hook chaos: pills bury the frame | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 56 | 1867 | 1. Hook chaos: pills bury the frame | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 57 | 1900 | 1. Hook chaos: pills bury the frame | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 58 | 1933 | 1. Hook chaos: pills bury the frame | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 59 | 1967 | 1. Hook chaos: pills bury the frame | develop/hold | 45% | drift/hold | cyan dot + travelling folder card |
| 60 | 2000 | 1. Hook chaos: pills bury the frame | develop/hold | 45% | drift/hold | cyan dot + travelling folder card |
| 61 | 2033 | 1. Hook chaos: pills bury the frame | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 62 | 2067 | 1. Hook chaos: pills bury the frame | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 63 | 2100 | 1. Hook chaos: pills bury the frame | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 64 | 2133 | 1. Hook chaos: pills bury the frame | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 65 | 2167 | 1. Hook chaos: pills bury the frame | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 66 | 2200 | 1. Hook chaos: pills bury the frame | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 67 | 2233 | 1. Hook chaos: pills bury the frame | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 68 | 2267 | 1. Hook chaos: pills bury the frame | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 69 | 2300 | 1. Hook chaos: pills bury the frame | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 70 | 2333 | 1. Hook chaos: pills bury the frame | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 71 | 2367 | 1. Hook chaos: pills bury the frame | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 72 | 2400 | 1. Hook chaos: pills bury the frame | develop/hold | 55% | drift/hold | cyan dot + travelling folder card |
| 73 | 2433 | 1. Hook chaos: pills bury the frame | develop/hold | 55% | drift/hold | cyan dot + travelling folder card |
| 74 | 2467 | 1. Hook chaos: pills bury the frame | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 75 | 2500 | 1. Hook chaos: pills bury the frame | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 76 | 2533 | 1. Hook chaos: pills bury the frame | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 77 | 2567 | 1. Hook chaos: pills bury the frame | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 78 | 2600 | 1. Hook chaos: pills bury the frame | develop/hold | 59% | drift/hold | cyan dot + travelling folder card |
| 79 | 2633 | 1. Hook chaos: pills bury the frame | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 80 | 2667 | 1. Hook chaos: pills bury the frame | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 81 | 2700 | 1. Hook chaos: pills bury the frame | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 82 | 2733 | 1. Hook chaos: pills bury the frame | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 83 | 2767 | 1. Hook chaos: pills bury the frame | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 84 | 2800 | 1. Hook chaos: pills bury the frame | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 85 | 2833 | 1. Hook chaos: pills bury the frame | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 86 | 2867 | 1. Hook chaos: pills bury the frame | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 87 | 2900 | 1. Hook chaos: pills bury the frame | develop/hold | 66% | drift/hold | cyan dot + travelling folder card |
| 88 | 2933 | 1. Hook chaos: pills bury the frame | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 89 | 2967 | 1. Hook chaos: pills bury the frame | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 90 | 3000 | 1. Hook chaos: pills bury the frame | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 91 | 3033 | 1. Hook chaos: pills bury the frame | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 92 | 3067 | 1. Hook chaos: pills bury the frame | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 93 | 3100 | 1. Hook chaos: pills bury the frame | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 94 | 3133 | 1. Hook chaos: pills bury the frame | develop/hold | 71% | drift/hold | cyan dot + travelling folder card |
| 95 | 3167 | 1. Hook chaos: pills bury the frame | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 96 | 3200 | 1. Hook chaos: pills bury the frame | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 97 | 3233 | 1. Hook chaos: pills bury the frame | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 98 | 3267 | 1. Hook chaos: pills bury the frame | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 99 | 3300 | 1. Hook chaos: pills bury the frame | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 100 | 3333 | 1. Hook chaos: pills bury the frame | develop/hold | 76% | drift/hold | cyan dot + travelling folder card |
| 101 | 3367 | 1. Hook chaos: pills bury the frame | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 102 | 3400 | 1. Hook chaos: pills bury the frame | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 103 | 3433 | 1. Hook chaos: pills bury the frame | payoff/settle | 78% | settle | cyan dot + travelling folder card |
| 104 | 3467 | 1. Hook chaos: pills bury the frame | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 105 | 3500 | 1. Hook chaos: pills bury the frame | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 106 | 3533 | 1. Hook chaos: pills bury the frame | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 107 | 3567 | 1. Hook chaos: pills bury the frame | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 108 | 3600 | 1. Hook chaos: pills bury the frame | payoff/settle | 82% | settle | cyan dot + travelling folder card |
| 109 | 3633 | 1. Hook chaos: pills bury the frame | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 110 | 3667 | 1. Hook chaos: pills bury the frame | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 111 | 3700 | 1. Hook chaos: pills bury the frame | payoff/settle | 84% | settle | cyan dot + travelling folder card |
| 112 | 3733 | 1. Hook chaos: pills bury the frame | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 113 | 3767 | 1. Hook chaos: pills bury the frame | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 114 | 3800 | 1. Hook chaos: pills bury the frame | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 115 | 3833 | 1. Hook chaos: pills bury the frame | payoff/settle | 87% | settle | cyan dot + travelling folder card |
| 116 | 3867 | 1. Hook chaos: pills bury the frame | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 117 | 3900 | 1. Hook chaos: pills bury the frame | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 118 | 3933 | 1. Hook chaos: pills bury the frame | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 119 | 3967 | 1. Hook chaos: pills bury the frame | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 120 | 4000 | 1. Hook chaos: pills bury the frame | payoff/settle | 91% | settle | cyan dot + travelling folder card |
| 121 | 4033 | 1. Hook chaos: pills bury the frame | payoff/settle | 92% | settle | cyan dot + travelling folder card |
| 122 | 4067 | 1. Hook chaos: pills bury the frame | exit/overlap | 92% | exit fast + overlap | cyan dot + travelling folder card |
| 123 | 4100 | 1. Hook chaos: pills bury the frame | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 124 | 4133 | 1. Hook chaos: pills bury the frame | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 125 | 4167 | 1. Hook chaos: pills bury the frame | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 126 | 4200 | 1. Hook chaos: pills bury the frame | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 127 | 4233 | 1. Hook chaos: pills bury the frame | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 128 | 4267 | 1. Hook chaos: pills bury the frame | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 129 | 4300 | 1. Hook chaos: pills bury the frame | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 130 | 4333 | 1. Hook chaos: pills bury the frame | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 131 | 4367 | 1. Hook chaos: pills bury the frame | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 132 | 4400 | 2. Question + blue flash | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 133 | 4433 | 2. Question + blue flash | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 134 | 4467 | 2. Question + blue flash | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 135 | 4500 | 2. Question + blue flash | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 136 | 4533 | 2. Question + blue flash | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 137 | 4567 | 2. Question + blue flash | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 138 | 4600 | 2. Question + blue flash | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 139 | 4633 | 2. Question + blue flash | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 140 | 4667 | 2. Question + blue flash | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 141 | 4700 | 2. Question + blue flash | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 142 | 4733 | 2. Question + blue flash | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 143 | 4767 | 2. Question + blue flash | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 144 | 4800 | 2. Question + blue flash | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 145 | 4833 | 2. Question + blue flash | develop/hold | 18% | drift/hold | cyan dot + travelling folder card |
| 146 | 4867 | 2. Question + blue flash | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 147 | 4900 | 2. Question + blue flash | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 148 | 4933 | 2. Question + blue flash | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 149 | 4967 | 2. Question + blue flash | develop/hold | 24% | drift/hold | cyan dot + travelling folder card |
| 150 | 5000 | 2. Question + blue flash | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 151 | 5033 | 2. Question + blue flash | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 152 | 5067 | 2. Question + blue flash | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 153 | 5100 | 2. Question + blue flash | develop/hold | 29% | drift/hold | cyan dot + travelling folder card |
| 154 | 5133 | 2. Question + blue flash | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 155 | 5167 | 2. Question + blue flash | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 156 | 5200 | 2. Question + blue flash | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 157 | 5233 | 2. Question + blue flash | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 158 | 5267 | 2. Question + blue flash | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 159 | 5300 | 2. Question + blue flash | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 160 | 5333 | 2. Question + blue flash | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 161 | 5367 | 2. Question + blue flash | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 162 | 5400 | 2. Question + blue flash | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 163 | 5433 | 2. Question + blue flash | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 164 | 5467 | 2. Question + blue flash | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 165 | 5500 | 2. Question + blue flash | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 166 | 5533 | 2. Question + blue flash | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 167 | 5567 | 2. Question + blue flash | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 168 | 5600 | 2. Question + blue flash | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 169 | 5633 | 2. Question + blue flash | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 170 | 5667 | 2. Question + blue flash | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 171 | 5700 | 2. Question + blue flash | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 172 | 5733 | 2. Question + blue flash | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 173 | 5767 | 2. Question + blue flash | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 174 | 5800 | 2. Question + blue flash | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 175 | 5833 | 2. Question + blue flash | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 176 | 5867 | 2. Question + blue flash | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 177 | 5900 | 2. Question + blue flash | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 178 | 5933 | 2. Question + blue flash | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 179 | 5967 | 2. Question + blue flash | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 180 | 6000 | 2. Question + blue flash | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 181 | 6033 | 2. Question + blue flash | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 182 | 6067 | 2. Question + blue flash | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 183 | 6100 | 2. Question + blue flash | develop/hold | 71% | drift/hold | cyan dot + travelling folder card |
| 184 | 6133 | 2. Question + blue flash | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 185 | 6167 | 2. Question + blue flash | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 186 | 6200 | 2. Question + blue flash | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 187 | 6233 | 2. Question + blue flash | develop/hold | 76% | drift/hold | cyan dot + travelling folder card |
| 188 | 6267 | 2. Question + blue flash | develop/hold | 78% | drift/hold | cyan dot + travelling folder card |
| 189 | 6300 | 2. Question + blue flash | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 190 | 6333 | 2. Question + blue flash | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 191 | 6367 | 2. Question + blue flash | payoff/settle | 82% | settle | cyan dot + travelling folder card |
| 192 | 6400 | 2. Question + blue flash | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 193 | 6433 | 2. Question + blue flash | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 194 | 6467 | 2. Question + blue flash | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 195 | 6500 | 2. Question + blue flash | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 196 | 6533 | 2. Question + blue flash | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 197 | 6567 | 2. Question + blue flash | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 198 | 6600 | 2. Question + blue flash | payoff/settle | 92% | settle | cyan dot + travelling folder card |
| 199 | 6633 | 2. Question + blue flash | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 200 | 6667 | 2. Question + blue flash | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 201 | 6700 | 2. Question + blue flash | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 202 | 6733 | 2. Question + blue flash | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 203 | 6767 | 2. Question + blue flash | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 204 | 6800 | 3. Reveal sentence, headline splits | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 205 | 6833 | 3. Reveal sentence, headline splits | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 206 | 6867 | 3. Reveal sentence, headline splits | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 207 | 6900 | 3. Reveal sentence, headline splits | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 208 | 6933 | 3. Reveal sentence, headline splits | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 209 | 6967 | 3. Reveal sentence, headline splits | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 210 | 7000 | 3. Reveal sentence, headline splits | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 211 | 7033 | 3. Reveal sentence, headline splits | entrance | 9% | spike (ease-out) | cyan dot + travelling folder card |
| 212 | 7067 | 3. Reveal sentence, headline splits | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 213 | 7100 | 3. Reveal sentence, headline splits | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 214 | 7133 | 3. Reveal sentence, headline splits | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 215 | 7167 | 3. Reveal sentence, headline splits | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 216 | 7200 | 3. Reveal sentence, headline splits | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 217 | 7233 | 3. Reveal sentence, headline splits | entrance | 16% | spike (ease-out) | cyan dot + travelling folder card |
| 218 | 7267 | 3. Reveal sentence, headline splits | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 219 | 7300 | 3. Reveal sentence, headline splits | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 220 | 7333 | 3. Reveal sentence, headline splits | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 221 | 7367 | 3. Reveal sentence, headline splits | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 222 | 7400 | 3. Reveal sentence, headline splits | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 223 | 7433 | 3. Reveal sentence, headline splits | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 224 | 7467 | 3. Reveal sentence, headline splits | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 225 | 7500 | 3. Reveal sentence, headline splits | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 226 | 7533 | 3. Reveal sentence, headline splits | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 227 | 7567 | 3. Reveal sentence, headline splits | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 228 | 7600 | 3. Reveal sentence, headline splits | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 229 | 7633 | 3. Reveal sentence, headline splits | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 230 | 7667 | 3. Reveal sentence, headline splits | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 231 | 7700 | 3. Reveal sentence, headline splits | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 232 | 7733 | 3. Reveal sentence, headline splits | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 233 | 7767 | 3. Reveal sentence, headline splits | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 234 | 7800 | 3. Reveal sentence, headline splits | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 235 | 7833 | 3. Reveal sentence, headline splits | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 236 | 7867 | 3. Reveal sentence, headline splits | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 237 | 7900 | 3. Reveal sentence, headline splits | develop/hold | 41% | drift/hold | cyan dot + travelling folder card |
| 238 | 7933 | 3. Reveal sentence, headline splits | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 239 | 7967 | 3. Reveal sentence, headline splits | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 240 | 8000 | 3. Reveal sentence, headline splits | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 241 | 8033 | 3. Reveal sentence, headline splits | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 242 | 8067 | 3. Reveal sentence, headline splits | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 243 | 8100 | 3. Reveal sentence, headline splits | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 244 | 8133 | 3. Reveal sentence, headline splits | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 245 | 8167 | 3. Reveal sentence, headline splits | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 246 | 8200 | 3. Reveal sentence, headline splits | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 247 | 8233 | 3. Reveal sentence, headline splits | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 248 | 8267 | 3. Reveal sentence, headline splits | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 249 | 8300 | 3. Reveal sentence, headline splits | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 250 | 8333 | 3. Reveal sentence, headline splits | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 251 | 8367 | 3. Reveal sentence, headline splits | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 252 | 8400 | 3. Reveal sentence, headline splits | develop/hold | 59% | drift/hold | cyan dot + travelling folder card |
| 253 | 8433 | 3. Reveal sentence, headline splits | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 254 | 8467 | 3. Reveal sentence, headline splits | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 255 | 8500 | 3. Reveal sentence, headline splits | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 256 | 8533 | 3. Reveal sentence, headline splits | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 257 | 8567 | 3. Reveal sentence, headline splits | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 258 | 8600 | 3. Reveal sentence, headline splits | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 259 | 8633 | 3. Reveal sentence, headline splits | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 260 | 8667 | 3. Reveal sentence, headline splits | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 261 | 8700 | 3. Reveal sentence, headline splits | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 262 | 8733 | 3. Reveal sentence, headline splits | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 263 | 8767 | 3. Reveal sentence, headline splits | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 264 | 8800 | 3. Reveal sentence, headline splits | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 265 | 8833 | 3. Reveal sentence, headline splits | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 266 | 8867 | 3. Reveal sentence, headline splits | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 267 | 8900 | 3. Reveal sentence, headline splits | develop/hold | 78% | drift/hold | cyan dot + travelling folder card |
| 268 | 8933 | 3. Reveal sentence, headline splits | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 269 | 8967 | 3. Reveal sentence, headline splits | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 270 | 9000 | 3. Reveal sentence, headline splits | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 271 | 9033 | 3. Reveal sentence, headline splits | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 272 | 9067 | 3. Reveal sentence, headline splits | payoff/settle | 84% | settle | cyan dot + travelling folder card |
| 273 | 9100 | 3. Reveal sentence, headline splits | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 274 | 9133 | 3. Reveal sentence, headline splits | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 275 | 9167 | 3. Reveal sentence, headline splits | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 276 | 9200 | 3. Reveal sentence, headline splits | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 277 | 9233 | 3. Reveal sentence, headline splits | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 278 | 9267 | 3. Reveal sentence, headline splits | payoff/settle | 91% | settle | cyan dot + travelling folder card |
| 279 | 9300 | 3. Reveal sentence, headline splits | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 280 | 9333 | 3. Reveal sentence, headline splits | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 281 | 9367 | 3. Reveal sentence, headline splits | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 282 | 9400 | 3. Reveal sentence, headline splits | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 283 | 9433 | 3. Reveal sentence, headline splits | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 284 | 9467 | 3. Reveal sentence, headline splits | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 285 | 9500 | 4. Folder drag into upload UI | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 286 | 9533 | 4. Folder drag into upload UI | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 287 | 9567 | 4. Folder drag into upload UI | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 288 | 9600 | 4. Folder drag into upload UI | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 289 | 9633 | 4. Folder drag into upload UI | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 290 | 9667 | 4. Folder drag into upload UI | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 291 | 9700 | 4. Folder drag into upload UI | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 292 | 9733 | 4. Folder drag into upload UI | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 293 | 9767 | 4. Folder drag into upload UI | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 294 | 9800 | 4. Folder drag into upload UI | entrance | 9% | spike (ease-out) | cyan dot + travelling folder card |
| 295 | 9833 | 4. Folder drag into upload UI | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 296 | 9867 | 4. Folder drag into upload UI | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 297 | 9900 | 4. Folder drag into upload UI | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 298 | 9933 | 4. Folder drag into upload UI | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 299 | 9967 | 4. Folder drag into upload UI | entrance | 13% | spike (ease-out) | cyan dot + travelling folder card |
| 300 | 10000 | 4. Folder drag into upload UI | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 301 | 10033 | 4. Folder drag into upload UI | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 302 | 10067 | 4. Folder drag into upload UI | entrance | 16% | spike (ease-out) | cyan dot + travelling folder card |
| 303 | 10100 | 4. Folder drag into upload UI | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 304 | 10133 | 4. Folder drag into upload UI | develop/hold | 18% | drift/hold | cyan dot + travelling folder card |
| 305 | 10167 | 4. Folder drag into upload UI | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 306 | 10200 | 4. Folder drag into upload UI | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 307 | 10233 | 4. Folder drag into upload UI | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 308 | 10267 | 4. Folder drag into upload UI | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 309 | 10300 | 4. Folder drag into upload UI | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 310 | 10333 | 4. Folder drag into upload UI | develop/hold | 24% | drift/hold | cyan dot + travelling folder card |
| 311 | 10367 | 4. Folder drag into upload UI | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 312 | 10400 | 4. Folder drag into upload UI | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 313 | 10433 | 4. Folder drag into upload UI | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 314 | 10467 | 4. Folder drag into upload UI | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 315 | 10500 | 4. Folder drag into upload UI | develop/hold | 29% | drift/hold | cyan dot + travelling folder card |
| 316 | 10533 | 4. Folder drag into upload UI | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 317 | 10567 | 4. Folder drag into upload UI | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 318 | 10600 | 4. Folder drag into upload UI | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 319 | 10633 | 4. Folder drag into upload UI | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 320 | 10667 | 4. Folder drag into upload UI | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 321 | 10700 | 4. Folder drag into upload UI | develop/hold | 34% | drift/hold | cyan dot + travelling folder card |
| 322 | 10733 | 4. Folder drag into upload UI | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 323 | 10767 | 4. Folder drag into upload UI | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 324 | 10800 | 4. Folder drag into upload UI | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 325 | 10833 | 4. Folder drag into upload UI | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 326 | 10867 | 4. Folder drag into upload UI | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 327 | 10900 | 4. Folder drag into upload UI | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 328 | 10933 | 4. Folder drag into upload UI | develop/hold | 41% | drift/hold | cyan dot + travelling folder card |
| 329 | 10967 | 4. Folder drag into upload UI | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 330 | 11000 | 4. Folder drag into upload UI | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 331 | 11033 | 4. Folder drag into upload UI | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 332 | 11067 | 4. Folder drag into upload UI | develop/hold | 45% | drift/hold | cyan dot + travelling folder card |
| 333 | 11100 | 4. Folder drag into upload UI | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 334 | 11133 | 4. Folder drag into upload UI | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 335 | 11167 | 4. Folder drag into upload UI | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 336 | 11200 | 4. Folder drag into upload UI | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 337 | 11233 | 4. Folder drag into upload UI | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 338 | 11267 | 4. Folder drag into upload UI | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 339 | 11300 | 4. Folder drag into upload UI | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 340 | 11333 | 4. Folder drag into upload UI | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 341 | 11367 | 4. Folder drag into upload UI | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 342 | 11400 | 4. Folder drag into upload UI | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 343 | 11433 | 4. Folder drag into upload UI | develop/hold | 55% | drift/hold | cyan dot + travelling folder card |
| 344 | 11467 | 4. Folder drag into upload UI | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 345 | 11500 | 4. Folder drag into upload UI | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 346 | 11533 | 4. Folder drag into upload UI | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 347 | 11567 | 4. Folder drag into upload UI | develop/hold | 59% | drift/hold | cyan dot + travelling folder card |
| 348 | 11600 | 4. Folder drag into upload UI | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 349 | 11633 | 4. Folder drag into upload UI | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 350 | 11667 | 4. Folder drag into upload UI | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 351 | 11700 | 4. Folder drag into upload UI | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 352 | 11733 | 4. Folder drag into upload UI | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 353 | 11767 | 4. Folder drag into upload UI | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 354 | 11800 | 4. Folder drag into upload UI | develop/hold | 66% | drift/hold | cyan dot + travelling folder card |
| 355 | 11833 | 4. Folder drag into upload UI | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 356 | 11867 | 4. Folder drag into upload UI | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 357 | 11900 | 4. Folder drag into upload UI | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 358 | 11933 | 4. Folder drag into upload UI | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 359 | 11967 | 4. Folder drag into upload UI | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 360 | 12000 | 4. Folder drag into upload UI | develop/hold | 71% | drift/hold | cyan dot + travelling folder card |
| 361 | 12033 | 4. Folder drag into upload UI | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 362 | 12067 | 4. Folder drag into upload UI | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 363 | 12100 | 4. Folder drag into upload UI | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 364 | 12133 | 4. Folder drag into upload UI | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 365 | 12167 | 4. Folder drag into upload UI | develop/hold | 76% | drift/hold | cyan dot + travelling folder card |
| 366 | 12200 | 4. Folder drag into upload UI | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 367 | 12233 | 4. Folder drag into upload UI | payoff/settle | 78% | settle | cyan dot + travelling folder card |
| 368 | 12267 | 4. Folder drag into upload UI | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 369 | 12300 | 4. Folder drag into upload UI | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 370 | 12333 | 4. Folder drag into upload UI | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 371 | 12367 | 4. Folder drag into upload UI | payoff/settle | 82% | settle | cyan dot + travelling folder card |
| 372 | 12400 | 4. Folder drag into upload UI | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 373 | 12433 | 4. Folder drag into upload UI | payoff/settle | 84% | settle | cyan dot + travelling folder card |
| 374 | 12467 | 4. Folder drag into upload UI | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 375 | 12500 | 4. Folder drag into upload UI | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 376 | 12533 | 4. Folder drag into upload UI | payoff/settle | 87% | settle | cyan dot + travelling folder card |
| 377 | 12567 | 4. Folder drag into upload UI | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 378 | 12600 | 4. Folder drag into upload UI | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 379 | 12633 | 4. Folder drag into upload UI | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 380 | 12667 | 4. Folder drag into upload UI | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 381 | 12700 | 4. Folder drag into upload UI | payoff/settle | 91% | settle | cyan dot + travelling folder card |
| 382 | 12733 | 4. Folder drag into upload UI | exit/overlap | 92% | exit fast + overlap | cyan dot + travelling folder card |
| 383 | 12767 | 4. Folder drag into upload UI | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 384 | 12800 | 4. Folder drag into upload UI | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 385 | 12833 | 4. Folder drag into upload UI | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 386 | 12867 | 4. Folder drag into upload UI | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 387 | 12900 | 4. Folder drag into upload UI | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 388 | 12933 | 4. Folder drag into upload UI | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 389 | 12967 | 4. Folder drag into upload UI | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 390 | 13000 | 5. Analytics dashboard | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 391 | 13033 | 5. Analytics dashboard | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 392 | 13067 | 5. Analytics dashboard | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 393 | 13100 | 5. Analytics dashboard | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 394 | 13133 | 5. Analytics dashboard | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 395 | 13167 | 5. Analytics dashboard | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 396 | 13200 | 5. Analytics dashboard | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 397 | 13233 | 5. Analytics dashboard | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 398 | 13267 | 5. Analytics dashboard | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 399 | 13300 | 5. Analytics dashboard | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 400 | 13333 | 5. Analytics dashboard | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 401 | 13367 | 5. Analytics dashboard | entrance | 9% | spike (ease-out) | cyan dot + travelling folder card |
| 402 | 13400 | 5. Analytics dashboard | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 403 | 13433 | 5. Analytics dashboard | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 404 | 13467 | 5. Analytics dashboard | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 405 | 13500 | 5. Analytics dashboard | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 406 | 13533 | 5. Analytics dashboard | entrance | 13% | spike (ease-out) | cyan dot + travelling folder card |
| 407 | 13567 | 5. Analytics dashboard | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 408 | 13600 | 5. Analytics dashboard | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 409 | 13633 | 5. Analytics dashboard | entrance | 16% | spike (ease-out) | cyan dot + travelling folder card |
| 410 | 13667 | 5. Analytics dashboard | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 411 | 13700 | 5. Analytics dashboard | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 412 | 13733 | 5. Analytics dashboard | develop/hold | 18% | drift/hold | cyan dot + travelling folder card |
| 413 | 13767 | 5. Analytics dashboard | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 414 | 13800 | 5. Analytics dashboard | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 415 | 13833 | 5. Analytics dashboard | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 416 | 13867 | 5. Analytics dashboard | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 417 | 13900 | 5. Analytics dashboard | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 418 | 13933 | 5. Analytics dashboard | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 419 | 13967 | 5. Analytics dashboard | develop/hold | 24% | drift/hold | cyan dot + travelling folder card |
| 420 | 14000 | 5. Analytics dashboard | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 421 | 14033 | 5. Analytics dashboard | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 422 | 14067 | 5. Analytics dashboard | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 423 | 14100 | 5. Analytics dashboard | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 424 | 14133 | 5. Analytics dashboard | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 425 | 14167 | 5. Analytics dashboard | develop/hold | 29% | drift/hold | cyan dot + travelling folder card |
| 426 | 14200 | 5. Analytics dashboard | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 427 | 14233 | 5. Analytics dashboard | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 428 | 14267 | 5. Analytics dashboard | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 429 | 14300 | 5. Analytics dashboard | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 430 | 14333 | 5. Analytics dashboard | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 431 | 14367 | 5. Analytics dashboard | develop/hold | 34% | drift/hold | cyan dot + travelling folder card |
| 432 | 14400 | 5. Analytics dashboard | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 433 | 14433 | 5. Analytics dashboard | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 434 | 14467 | 5. Analytics dashboard | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 435 | 14500 | 5. Analytics dashboard | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 436 | 14533 | 5. Analytics dashboard | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 437 | 14567 | 5. Analytics dashboard | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 438 | 14600 | 5. Analytics dashboard | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 439 | 14633 | 5. Analytics dashboard | develop/hold | 41% | drift/hold | cyan dot + travelling folder card |
| 440 | 14667 | 5. Analytics dashboard | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 441 | 14700 | 5. Analytics dashboard | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 442 | 14733 | 5. Analytics dashboard | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 443 | 14767 | 5. Analytics dashboard | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 444 | 14800 | 5. Analytics dashboard | develop/hold | 45% | drift/hold | cyan dot + travelling folder card |
| 445 | 14833 | 5. Analytics dashboard | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 446 | 14867 | 5. Analytics dashboard | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 447 | 14900 | 5. Analytics dashboard | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 448 | 14933 | 5. Analytics dashboard | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 449 | 14967 | 5. Analytics dashboard | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 450 | 15000 | 5. Analytics dashboard | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 451 | 15033 | 5. Analytics dashboard | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 452 | 15067 | 5. Analytics dashboard | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 453 | 15100 | 5. Analytics dashboard | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 454 | 15133 | 5. Analytics dashboard | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 455 | 15167 | 5. Analytics dashboard | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 456 | 15200 | 5. Analytics dashboard | develop/hold | 55% | drift/hold | cyan dot + travelling folder card |
| 457 | 15233 | 5. Analytics dashboard | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 458 | 15267 | 5. Analytics dashboard | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 459 | 15300 | 5. Analytics dashboard | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 460 | 15333 | 5. Analytics dashboard | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 461 | 15367 | 5. Analytics dashboard | develop/hold | 59% | drift/hold | cyan dot + travelling folder card |
| 462 | 15400 | 5. Analytics dashboard | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 463 | 15433 | 5. Analytics dashboard | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 464 | 15467 | 5. Analytics dashboard | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 465 | 15500 | 5. Analytics dashboard | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 466 | 15533 | 5. Analytics dashboard | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 467 | 15567 | 5. Analytics dashboard | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 468 | 15600 | 5. Analytics dashboard | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 469 | 15633 | 5. Analytics dashboard | develop/hold | 66% | drift/hold | cyan dot + travelling folder card |
| 470 | 15667 | 5. Analytics dashboard | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 471 | 15700 | 5. Analytics dashboard | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 472 | 15733 | 5. Analytics dashboard | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 473 | 15767 | 5. Analytics dashboard | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 474 | 15800 | 5. Analytics dashboard | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 475 | 15833 | 5. Analytics dashboard | develop/hold | 71% | drift/hold | cyan dot + travelling folder card |
| 476 | 15867 | 5. Analytics dashboard | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 477 | 15900 | 5. Analytics dashboard | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 478 | 15933 | 5. Analytics dashboard | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 479 | 15967 | 5. Analytics dashboard | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 480 | 16000 | 5. Analytics dashboard | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 481 | 16033 | 5. Analytics dashboard | develop/hold | 76% | drift/hold | cyan dot + travelling folder card |
| 482 | 16067 | 5. Analytics dashboard | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 483 | 16100 | 5. Analytics dashboard | develop/hold | 78% | drift/hold | cyan dot + travelling folder card |
| 484 | 16133 | 5. Analytics dashboard | payoff/settle | 78% | settle | cyan dot + travelling folder card |
| 485 | 16167 | 5. Analytics dashboard | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 486 | 16200 | 5. Analytics dashboard | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 487 | 16233 | 5. Analytics dashboard | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 488 | 16267 | 5. Analytics dashboard | payoff/settle | 82% | settle | cyan dot + travelling folder card |
| 489 | 16300 | 5. Analytics dashboard | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 490 | 16333 | 5. Analytics dashboard | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 491 | 16367 | 5. Analytics dashboard | payoff/settle | 84% | settle | cyan dot + travelling folder card |
| 492 | 16400 | 5. Analytics dashboard | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 493 | 16433 | 5. Analytics dashboard | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 494 | 16467 | 5. Analytics dashboard | payoff/settle | 87% | settle | cyan dot + travelling folder card |
| 495 | 16500 | 5. Analytics dashboard | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 496 | 16533 | 5. Analytics dashboard | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 497 | 16567 | 5. Analytics dashboard | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 498 | 16600 | 5. Analytics dashboard | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 499 | 16633 | 5. Analytics dashboard | payoff/settle | 91% | settle | cyan dot + travelling folder card |
| 500 | 16667 | 5. Analytics dashboard | payoff/settle | 92% | settle | cyan dot + travelling folder card |
| 501 | 16700 | 5. Analytics dashboard | exit/overlap | 92% | exit fast + overlap | cyan dot + travelling folder card |
| 502 | 16733 | 5. Analytics dashboard | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 503 | 16767 | 5. Analytics dashboard | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 504 | 16800 | 5. Analytics dashboard | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 505 | 16833 | 5. Analytics dashboard | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 506 | 16867 | 5. Analytics dashboard | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 507 | 16900 | 5. Analytics dashboard | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 508 | 16933 | 5. Analytics dashboard | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 509 | 16967 | 5. Analytics dashboard | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 510 | 17000 | 6. Ribbon wipe to phone / AI bot | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 511 | 17033 | 6. Ribbon wipe to phone / AI bot | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 512 | 17067 | 6. Ribbon wipe to phone / AI bot | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 513 | 17100 | 6. Ribbon wipe to phone / AI bot | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 514 | 17133 | 6. Ribbon wipe to phone / AI bot | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 515 | 17167 | 6. Ribbon wipe to phone / AI bot | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 516 | 17200 | 6. Ribbon wipe to phone / AI bot | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 517 | 17233 | 6. Ribbon wipe to phone / AI bot | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 518 | 17267 | 6. Ribbon wipe to phone / AI bot | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 519 | 17300 | 6. Ribbon wipe to phone / AI bot | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 520 | 17333 | 6. Ribbon wipe to phone / AI bot | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 521 | 17367 | 6. Ribbon wipe to phone / AI bot | entrance | 9% | spike (ease-out) | cyan dot + travelling folder card |
| 522 | 17400 | 6. Ribbon wipe to phone / AI bot | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 523 | 17433 | 6. Ribbon wipe to phone / AI bot | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 524 | 17467 | 6. Ribbon wipe to phone / AI bot | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 525 | 17500 | 6. Ribbon wipe to phone / AI bot | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 526 | 17533 | 6. Ribbon wipe to phone / AI bot | entrance | 13% | spike (ease-out) | cyan dot + travelling folder card |
| 527 | 17567 | 6. Ribbon wipe to phone / AI bot | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 528 | 17600 | 6. Ribbon wipe to phone / AI bot | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 529 | 17633 | 6. Ribbon wipe to phone / AI bot | entrance | 16% | spike (ease-out) | cyan dot + travelling folder card |
| 530 | 17667 | 6. Ribbon wipe to phone / AI bot | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 531 | 17700 | 6. Ribbon wipe to phone / AI bot | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 532 | 17733 | 6. Ribbon wipe to phone / AI bot | develop/hold | 18% | drift/hold | cyan dot + travelling folder card |
| 533 | 17767 | 6. Ribbon wipe to phone / AI bot | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 534 | 17800 | 6. Ribbon wipe to phone / AI bot | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 535 | 17833 | 6. Ribbon wipe to phone / AI bot | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 536 | 17867 | 6. Ribbon wipe to phone / AI bot | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 537 | 17900 | 6. Ribbon wipe to phone / AI bot | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 538 | 17933 | 6. Ribbon wipe to phone / AI bot | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 539 | 17967 | 6. Ribbon wipe to phone / AI bot | develop/hold | 24% | drift/hold | cyan dot + travelling folder card |
| 540 | 18000 | 6. Ribbon wipe to phone / AI bot | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 541 | 18033 | 6. Ribbon wipe to phone / AI bot | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 542 | 18067 | 6. Ribbon wipe to phone / AI bot | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 543 | 18100 | 6. Ribbon wipe to phone / AI bot | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 544 | 18133 | 6. Ribbon wipe to phone / AI bot | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 545 | 18167 | 6. Ribbon wipe to phone / AI bot | develop/hold | 29% | drift/hold | cyan dot + travelling folder card |
| 546 | 18200 | 6. Ribbon wipe to phone / AI bot | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 547 | 18233 | 6. Ribbon wipe to phone / AI bot | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 548 | 18267 | 6. Ribbon wipe to phone / AI bot | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 549 | 18300 | 6. Ribbon wipe to phone / AI bot | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 550 | 18333 | 6. Ribbon wipe to phone / AI bot | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 551 | 18367 | 6. Ribbon wipe to phone / AI bot | develop/hold | 34% | drift/hold | cyan dot + travelling folder card |
| 552 | 18400 | 6. Ribbon wipe to phone / AI bot | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 553 | 18433 | 6. Ribbon wipe to phone / AI bot | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 554 | 18467 | 6. Ribbon wipe to phone / AI bot | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 555 | 18500 | 6. Ribbon wipe to phone / AI bot | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 556 | 18533 | 6. Ribbon wipe to phone / AI bot | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 557 | 18567 | 6. Ribbon wipe to phone / AI bot | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 558 | 18600 | 6. Ribbon wipe to phone / AI bot | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 559 | 18633 | 6. Ribbon wipe to phone / AI bot | develop/hold | 41% | drift/hold | cyan dot + travelling folder card |
| 560 | 18667 | 6. Ribbon wipe to phone / AI bot | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 561 | 18700 | 6. Ribbon wipe to phone / AI bot | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 562 | 18733 | 6. Ribbon wipe to phone / AI bot | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 563 | 18767 | 6. Ribbon wipe to phone / AI bot | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 564 | 18800 | 6. Ribbon wipe to phone / AI bot | develop/hold | 45% | drift/hold | cyan dot + travelling folder card |
| 565 | 18833 | 6. Ribbon wipe to phone / AI bot | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 566 | 18867 | 6. Ribbon wipe to phone / AI bot | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 567 | 18900 | 6. Ribbon wipe to phone / AI bot | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 568 | 18933 | 6. Ribbon wipe to phone / AI bot | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 569 | 18967 | 6. Ribbon wipe to phone / AI bot | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 570 | 19000 | 6. Ribbon wipe to phone / AI bot | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 571 | 19033 | 6. Ribbon wipe to phone / AI bot | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 572 | 19067 | 6. Ribbon wipe to phone / AI bot | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 573 | 19100 | 6. Ribbon wipe to phone / AI bot | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 574 | 19133 | 6. Ribbon wipe to phone / AI bot | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 575 | 19167 | 6. Ribbon wipe to phone / AI bot | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 576 | 19200 | 6. Ribbon wipe to phone / AI bot | develop/hold | 55% | drift/hold | cyan dot + travelling folder card |
| 577 | 19233 | 6. Ribbon wipe to phone / AI bot | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 578 | 19267 | 6. Ribbon wipe to phone / AI bot | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 579 | 19300 | 6. Ribbon wipe to phone / AI bot | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 580 | 19333 | 6. Ribbon wipe to phone / AI bot | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 581 | 19367 | 6. Ribbon wipe to phone / AI bot | develop/hold | 59% | drift/hold | cyan dot + travelling folder card |
| 582 | 19400 | 6. Ribbon wipe to phone / AI bot | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 583 | 19433 | 6. Ribbon wipe to phone / AI bot | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 584 | 19467 | 6. Ribbon wipe to phone / AI bot | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 585 | 19500 | 6. Ribbon wipe to phone / AI bot | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 586 | 19533 | 6. Ribbon wipe to phone / AI bot | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 587 | 19567 | 6. Ribbon wipe to phone / AI bot | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 588 | 19600 | 6. Ribbon wipe to phone / AI bot | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 589 | 19633 | 6. Ribbon wipe to phone / AI bot | develop/hold | 66% | drift/hold | cyan dot + travelling folder card |
| 590 | 19667 | 6. Ribbon wipe to phone / AI bot | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 591 | 19700 | 6. Ribbon wipe to phone / AI bot | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 592 | 19733 | 6. Ribbon wipe to phone / AI bot | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 593 | 19767 | 6. Ribbon wipe to phone / AI bot | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 594 | 19800 | 6. Ribbon wipe to phone / AI bot | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 595 | 19833 | 6. Ribbon wipe to phone / AI bot | develop/hold | 71% | drift/hold | cyan dot + travelling folder card |
| 596 | 19867 | 6. Ribbon wipe to phone / AI bot | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 597 | 19900 | 6. Ribbon wipe to phone / AI bot | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 598 | 19933 | 6. Ribbon wipe to phone / AI bot | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 599 | 19967 | 6. Ribbon wipe to phone / AI bot | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 600 | 20000 | 6. Ribbon wipe to phone / AI bot | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 601 | 20033 | 6. Ribbon wipe to phone / AI bot | develop/hold | 76% | drift/hold | cyan dot + travelling folder card |
| 602 | 20067 | 6. Ribbon wipe to phone / AI bot | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 603 | 20100 | 6. Ribbon wipe to phone / AI bot | develop/hold | 78% | drift/hold | cyan dot + travelling folder card |
| 604 | 20133 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 78% | settle | cyan dot + travelling folder card |
| 605 | 20167 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 606 | 20200 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 607 | 20233 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 608 | 20267 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 82% | settle | cyan dot + travelling folder card |
| 609 | 20300 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 610 | 20333 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 611 | 20367 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 84% | settle | cyan dot + travelling folder card |
| 612 | 20400 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 613 | 20433 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 614 | 20467 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 87% | settle | cyan dot + travelling folder card |
| 615 | 20500 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 616 | 20533 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 617 | 20567 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 618 | 20600 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 619 | 20633 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 91% | settle | cyan dot + travelling folder card |
| 620 | 20667 | 6. Ribbon wipe to phone / AI bot | payoff/settle | 92% | settle | cyan dot + travelling folder card |
| 621 | 20700 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 92% | exit fast + overlap | cyan dot + travelling folder card |
| 622 | 20733 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 623 | 20767 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 624 | 20800 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 625 | 20833 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 626 | 20867 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 627 | 20900 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 628 | 20933 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 629 | 20967 | 6. Ribbon wipe to phone / AI bot | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 630 | 21000 | 7. Payoff: no more chaos | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 631 | 21033 | 7. Payoff: no more chaos | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 632 | 21067 | 7. Payoff: no more chaos | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 633 | 21100 | 7. Payoff: no more chaos | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 634 | 21133 | 7. Payoff: no more chaos | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 635 | 21167 | 7. Payoff: no more chaos | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 636 | 21200 | 7. Payoff: no more chaos | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 637 | 21233 | 7. Payoff: no more chaos | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 638 | 21267 | 7. Payoff: no more chaos | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 639 | 21300 | 7. Payoff: no more chaos | entrance | 9% | spike (ease-out) | cyan dot + travelling folder card |
| 640 | 21333 | 7. Payoff: no more chaos | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 641 | 21367 | 7. Payoff: no more chaos | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 642 | 21400 | 7. Payoff: no more chaos | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 643 | 21433 | 7. Payoff: no more chaos | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 644 | 21467 | 7. Payoff: no more chaos | entrance | 13% | spike (ease-out) | cyan dot + travelling folder card |
| 645 | 21500 | 7. Payoff: no more chaos | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 646 | 21533 | 7. Payoff: no more chaos | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 647 | 21567 | 7. Payoff: no more chaos | entrance | 16% | spike (ease-out) | cyan dot + travelling folder card |
| 648 | 21600 | 7. Payoff: no more chaos | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 649 | 21633 | 7. Payoff: no more chaos | develop/hold | 18% | drift/hold | cyan dot + travelling folder card |
| 650 | 21667 | 7. Payoff: no more chaos | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 651 | 21700 | 7. Payoff: no more chaos | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 652 | 21733 | 7. Payoff: no more chaos | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 653 | 21767 | 7. Payoff: no more chaos | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 654 | 21800 | 7. Payoff: no more chaos | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 655 | 21833 | 7. Payoff: no more chaos | develop/hold | 24% | drift/hold | cyan dot + travelling folder card |
| 656 | 21867 | 7. Payoff: no more chaos | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 657 | 21900 | 7. Payoff: no more chaos | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 658 | 21933 | 7. Payoff: no more chaos | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 659 | 21967 | 7. Payoff: no more chaos | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 660 | 22000 | 7. Payoff: no more chaos | develop/hold | 29% | drift/hold | cyan dot + travelling folder card |
| 661 | 22033 | 7. Payoff: no more chaos | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 662 | 22067 | 7. Payoff: no more chaos | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 663 | 22100 | 7. Payoff: no more chaos | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 664 | 22133 | 7. Payoff: no more chaos | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 665 | 22167 | 7. Payoff: no more chaos | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 666 | 22200 | 7. Payoff: no more chaos | develop/hold | 34% | drift/hold | cyan dot + travelling folder card |
| 667 | 22233 | 7. Payoff: no more chaos | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 668 | 22267 | 7. Payoff: no more chaos | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 669 | 22300 | 7. Payoff: no more chaos | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 670 | 22333 | 7. Payoff: no more chaos | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 671 | 22367 | 7. Payoff: no more chaos | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 672 | 22400 | 7. Payoff: no more chaos | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 673 | 22433 | 7. Payoff: no more chaos | develop/hold | 41% | drift/hold | cyan dot + travelling folder card |
| 674 | 22467 | 7. Payoff: no more chaos | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 675 | 22500 | 7. Payoff: no more chaos | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 676 | 22533 | 7. Payoff: no more chaos | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 677 | 22567 | 7. Payoff: no more chaos | develop/hold | 45% | drift/hold | cyan dot + travelling folder card |
| 678 | 22600 | 7. Payoff: no more chaos | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 679 | 22633 | 7. Payoff: no more chaos | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 680 | 22667 | 7. Payoff: no more chaos | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 681 | 22700 | 7. Payoff: no more chaos | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 682 | 22733 | 7. Payoff: no more chaos | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 683 | 22767 | 7. Payoff: no more chaos | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 684 | 22800 | 7. Payoff: no more chaos | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 685 | 22833 | 7. Payoff: no more chaos | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 686 | 22867 | 7. Payoff: no more chaos | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 687 | 22900 | 7. Payoff: no more chaos | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 688 | 22933 | 7. Payoff: no more chaos | develop/hold | 55% | drift/hold | cyan dot + travelling folder card |
| 689 | 22967 | 7. Payoff: no more chaos | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 690 | 23000 | 7. Payoff: no more chaos | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 691 | 23033 | 7. Payoff: no more chaos | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 692 | 23067 | 7. Payoff: no more chaos | develop/hold | 59% | drift/hold | cyan dot + travelling folder card |
| 693 | 23100 | 7. Payoff: no more chaos | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 694 | 23133 | 7. Payoff: no more chaos | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 695 | 23167 | 7. Payoff: no more chaos | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 696 | 23200 | 7. Payoff: no more chaos | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 697 | 23233 | 7. Payoff: no more chaos | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 698 | 23267 | 7. Payoff: no more chaos | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 699 | 23300 | 7. Payoff: no more chaos | develop/hold | 66% | drift/hold | cyan dot + travelling folder card |
| 700 | 23333 | 7. Payoff: no more chaos | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 701 | 23367 | 7. Payoff: no more chaos | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 702 | 23400 | 7. Payoff: no more chaos | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 703 | 23433 | 7. Payoff: no more chaos | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 704 | 23467 | 7. Payoff: no more chaos | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 705 | 23500 | 7. Payoff: no more chaos | develop/hold | 71% | drift/hold | cyan dot + travelling folder card |
| 706 | 23533 | 7. Payoff: no more chaos | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 707 | 23567 | 7. Payoff: no more chaos | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 708 | 23600 | 7. Payoff: no more chaos | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 709 | 23633 | 7. Payoff: no more chaos | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 710 | 23667 | 7. Payoff: no more chaos | develop/hold | 76% | drift/hold | cyan dot + travelling folder card |
| 711 | 23700 | 7. Payoff: no more chaos | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 712 | 23733 | 7. Payoff: no more chaos | payoff/settle | 78% | settle | cyan dot + travelling folder card |
| 713 | 23767 | 7. Payoff: no more chaos | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 714 | 23800 | 7. Payoff: no more chaos | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 715 | 23833 | 7. Payoff: no more chaos | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 716 | 23867 | 7. Payoff: no more chaos | payoff/settle | 82% | settle | cyan dot + travelling folder card |
| 717 | 23900 | 7. Payoff: no more chaos | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 718 | 23933 | 7. Payoff: no more chaos | payoff/settle | 84% | settle | cyan dot + travelling folder card |
| 719 | 23967 | 7. Payoff: no more chaos | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 720 | 24000 | 7. Payoff: no more chaos | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 721 | 24033 | 7. Payoff: no more chaos | payoff/settle | 87% | settle | cyan dot + travelling folder card |
| 722 | 24067 | 7. Payoff: no more chaos | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 723 | 24100 | 7. Payoff: no more chaos | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 724 | 24133 | 7. Payoff: no more chaos | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 725 | 24167 | 7. Payoff: no more chaos | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 726 | 24200 | 7. Payoff: no more chaos | payoff/settle | 91% | settle | cyan dot + travelling folder card |
| 727 | 24233 | 7. Payoff: no more chaos | exit/overlap | 92% | exit fast + overlap | cyan dot + travelling folder card |
| 728 | 24267 | 7. Payoff: no more chaos | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 729 | 24300 | 7. Payoff: no more chaos | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 730 | 24333 | 7. Payoff: no more chaos | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 731 | 24367 | 7. Payoff: no more chaos | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 732 | 24400 | 7. Payoff: no more chaos | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 733 | 24433 | 7. Payoff: no more chaos | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 734 | 24467 | 7. Payoff: no more chaos | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 735 | 24500 | 8. Lockup | entrance | 0% | spike (ease-out) | cyan dot + travelling folder card |
| 736 | 24533 | 8. Lockup | entrance | 1% | spike (ease-out) | cyan dot + travelling folder card |
| 737 | 24567 | 8. Lockup | entrance | 2% | spike (ease-out) | cyan dot + travelling folder card |
| 738 | 24600 | 8. Lockup | entrance | 3% | spike (ease-out) | cyan dot + travelling folder card |
| 739 | 24633 | 8. Lockup | entrance | 4% | spike (ease-out) | cyan dot + travelling folder card |
| 740 | 24667 | 8. Lockup | entrance | 5% | spike (ease-out) | cyan dot + travelling folder card |
| 741 | 24700 | 8. Lockup | entrance | 6% | spike (ease-out) | cyan dot + travelling folder card |
| 742 | 24733 | 8. Lockup | entrance | 7% | spike (ease-out) | cyan dot + travelling folder card |
| 743 | 24767 | 8. Lockup | entrance | 8% | spike (ease-out) | cyan dot + travelling folder card |
| 744 | 24800 | 8. Lockup | entrance | 9% | spike (ease-out) | cyan dot + travelling folder card |
| 745 | 24833 | 8. Lockup | entrance | 10% | spike (ease-out) | cyan dot + travelling folder card |
| 746 | 24867 | 8. Lockup | entrance | 11% | spike (ease-out) | cyan dot + travelling folder card |
| 747 | 24900 | 8. Lockup | entrance | 12% | spike (ease-out) | cyan dot + travelling folder card |
| 748 | 24933 | 8. Lockup | entrance | 13% | spike (ease-out) | cyan dot + travelling folder card |
| 749 | 24967 | 8. Lockup | entrance | 14% | spike (ease-out) | cyan dot + travelling folder card |
| 750 | 25000 | 8. Lockup | entrance | 15% | spike (ease-out) | cyan dot + travelling folder card |
| 751 | 25033 | 8. Lockup | entrance | 16% | spike (ease-out) | cyan dot + travelling folder card |
| 752 | 25067 | 8. Lockup | entrance | 17% | spike (ease-out) | cyan dot + travelling folder card |
| 753 | 25100 | 8. Lockup | entrance | 18% | spike (ease-out) | cyan dot + travelling folder card |
| 754 | 25133 | 8. Lockup | develop/hold | 19% | drift/hold | cyan dot + travelling folder card |
| 755 | 25167 | 8. Lockup | develop/hold | 20% | drift/hold | cyan dot + travelling folder card |
| 756 | 25200 | 8. Lockup | develop/hold | 21% | drift/hold | cyan dot + travelling folder card |
| 757 | 25233 | 8. Lockup | develop/hold | 22% | drift/hold | cyan dot + travelling folder card |
| 758 | 25267 | 8. Lockup | develop/hold | 23% | drift/hold | cyan dot + travelling folder card |
| 759 | 25300 | 8. Lockup | develop/hold | 24% | drift/hold | cyan dot + travelling folder card |
| 760 | 25333 | 8. Lockup | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 761 | 25367 | 8. Lockup | develop/hold | 25% | drift/hold | cyan dot + travelling folder card |
| 762 | 25400 | 8. Lockup | develop/hold | 26% | drift/hold | cyan dot + travelling folder card |
| 763 | 25433 | 8. Lockup | develop/hold | 27% | drift/hold | cyan dot + travelling folder card |
| 764 | 25467 | 8. Lockup | develop/hold | 28% | drift/hold | cyan dot + travelling folder card |
| 765 | 25500 | 8. Lockup | develop/hold | 29% | drift/hold | cyan dot + travelling folder card |
| 766 | 25533 | 8. Lockup | develop/hold | 30% | drift/hold | cyan dot + travelling folder card |
| 767 | 25567 | 8. Lockup | develop/hold | 31% | drift/hold | cyan dot + travelling folder card |
| 768 | 25600 | 8. Lockup | develop/hold | 32% | drift/hold | cyan dot + travelling folder card |
| 769 | 25633 | 8. Lockup | develop/hold | 33% | drift/hold | cyan dot + travelling folder card |
| 770 | 25667 | 8. Lockup | develop/hold | 34% | drift/hold | cyan dot + travelling folder card |
| 771 | 25700 | 8. Lockup | develop/hold | 35% | drift/hold | cyan dot + travelling folder card |
| 772 | 25733 | 8. Lockup | develop/hold | 36% | drift/hold | cyan dot + travelling folder card |
| 773 | 25767 | 8. Lockup | develop/hold | 37% | drift/hold | cyan dot + travelling folder card |
| 774 | 25800 | 8. Lockup | develop/hold | 38% | drift/hold | cyan dot + travelling folder card |
| 775 | 25833 | 8. Lockup | develop/hold | 39% | drift/hold | cyan dot + travelling folder card |
| 776 | 25867 | 8. Lockup | develop/hold | 40% | drift/hold | cyan dot + travelling folder card |
| 777 | 25900 | 8. Lockup | develop/hold | 41% | drift/hold | cyan dot + travelling folder card |
| 778 | 25933 | 8. Lockup | develop/hold | 42% | drift/hold | cyan dot + travelling folder card |
| 779 | 25967 | 8. Lockup | develop/hold | 43% | drift/hold | cyan dot + travelling folder card |
| 780 | 26000 | 8. Lockup | develop/hold | 44% | drift/hold | cyan dot + travelling folder card |
| 781 | 26033 | 8. Lockup | develop/hold | 45% | drift/hold | cyan dot + travelling folder card |
| 782 | 26067 | 8. Lockup | develop/hold | 46% | drift/hold | cyan dot + travelling folder card |
| 783 | 26100 | 8. Lockup | develop/hold | 47% | drift/hold | cyan dot + travelling folder card |
| 784 | 26133 | 8. Lockup | develop/hold | 48% | drift/hold | cyan dot + travelling folder card |
| 785 | 26167 | 8. Lockup | develop/hold | 49% | drift/hold | cyan dot + travelling folder card |
| 786 | 26200 | 8. Lockup | develop/hold | 50% | drift/hold | cyan dot + travelling folder card |
| 787 | 26233 | 8. Lockup | develop/hold | 51% | drift/hold | cyan dot + travelling folder card |
| 788 | 26267 | 8. Lockup | develop/hold | 52% | drift/hold | cyan dot + travelling folder card |
| 789 | 26300 | 8. Lockup | develop/hold | 53% | drift/hold | cyan dot + travelling folder card |
| 790 | 26333 | 8. Lockup | develop/hold | 54% | drift/hold | cyan dot + travelling folder card |
| 791 | 26367 | 8. Lockup | develop/hold | 55% | drift/hold | cyan dot + travelling folder card |
| 792 | 26400 | 8. Lockup | develop/hold | 56% | drift/hold | cyan dot + travelling folder card |
| 793 | 26433 | 8. Lockup | develop/hold | 57% | drift/hold | cyan dot + travelling folder card |
| 794 | 26467 | 8. Lockup | develop/hold | 58% | drift/hold | cyan dot + travelling folder card |
| 795 | 26500 | 8. Lockup | develop/hold | 59% | drift/hold | cyan dot + travelling folder card |
| 796 | 26533 | 8. Lockup | develop/hold | 60% | drift/hold | cyan dot + travelling folder card |
| 797 | 26567 | 8. Lockup | develop/hold | 61% | drift/hold | cyan dot + travelling folder card |
| 798 | 26600 | 8. Lockup | develop/hold | 62% | drift/hold | cyan dot + travelling folder card |
| 799 | 26633 | 8. Lockup | develop/hold | 63% | drift/hold | cyan dot + travelling folder card |
| 800 | 26667 | 8. Lockup | develop/hold | 64% | drift/hold | cyan dot + travelling folder card |
| 801 | 26700 | 8. Lockup | develop/hold | 65% | drift/hold | cyan dot + travelling folder card |
| 802 | 26733 | 8. Lockup | develop/hold | 66% | drift/hold | cyan dot + travelling folder card |
| 803 | 26767 | 8. Lockup | develop/hold | 67% | drift/hold | cyan dot + travelling folder card |
| 804 | 26800 | 8. Lockup | develop/hold | 68% | drift/hold | cyan dot + travelling folder card |
| 805 | 26833 | 8. Lockup | develop/hold | 69% | drift/hold | cyan dot + travelling folder card |
| 806 | 26867 | 8. Lockup | develop/hold | 70% | drift/hold | cyan dot + travelling folder card |
| 807 | 26900 | 8. Lockup | develop/hold | 71% | drift/hold | cyan dot + travelling folder card |
| 808 | 26933 | 8. Lockup | develop/hold | 72% | drift/hold | cyan dot + travelling folder card |
| 809 | 26967 | 8. Lockup | develop/hold | 73% | drift/hold | cyan dot + travelling folder card |
| 810 | 27000 | 8. Lockup | develop/hold | 74% | drift/hold | cyan dot + travelling folder card |
| 811 | 27033 | 8. Lockup | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 812 | 27067 | 8. Lockup | develop/hold | 75% | drift/hold | cyan dot + travelling folder card |
| 813 | 27100 | 8. Lockup | develop/hold | 76% | drift/hold | cyan dot + travelling folder card |
| 814 | 27133 | 8. Lockup | develop/hold | 77% | drift/hold | cyan dot + travelling folder card |
| 815 | 27167 | 8. Lockup | payoff/settle | 78% | settle | cyan dot + travelling folder card |
| 816 | 27200 | 8. Lockup | payoff/settle | 79% | settle | cyan dot + travelling folder card |
| 817 | 27233 | 8. Lockup | payoff/settle | 80% | settle | cyan dot + travelling folder card |
| 818 | 27267 | 8. Lockup | payoff/settle | 81% | settle | cyan dot + travelling folder card |
| 819 | 27300 | 8. Lockup | payoff/settle | 82% | settle | cyan dot + travelling folder card |
| 820 | 27333 | 8. Lockup | payoff/settle | 83% | settle | cyan dot + travelling folder card |
| 821 | 27367 | 8. Lockup | payoff/settle | 84% | settle | cyan dot + travelling folder card |
| 822 | 27400 | 8. Lockup | payoff/settle | 85% | settle | cyan dot + travelling folder card |
| 823 | 27433 | 8. Lockup | payoff/settle | 86% | settle | cyan dot + travelling folder card |
| 824 | 27467 | 8. Lockup | payoff/settle | 87% | settle | cyan dot + travelling folder card |
| 825 | 27500 | 8. Lockup | payoff/settle | 88% | settle | cyan dot + travelling folder card |
| 826 | 27533 | 8. Lockup | payoff/settle | 89% | settle | cyan dot + travelling folder card |
| 827 | 27567 | 8. Lockup | payoff/settle | 90% | settle | cyan dot + travelling folder card |
| 828 | 27600 | 8. Lockup | payoff/settle | 91% | settle | cyan dot + travelling folder card |
| 829 | 27633 | 8. Lockup | exit/overlap | 92% | exit fast + overlap | cyan dot + travelling folder card |
| 830 | 27667 | 8. Lockup | exit/overlap | 93% | exit fast + overlap | cyan dot + travelling folder card |
| 831 | 27700 | 8. Lockup | exit/overlap | 94% | exit fast + overlap | cyan dot + travelling folder card |
| 832 | 27733 | 8. Lockup | exit/overlap | 95% | exit fast + overlap | cyan dot + travelling folder card |
| 833 | 27767 | 8. Lockup | exit/overlap | 96% | exit fast + overlap | cyan dot + travelling folder card |
| 834 | 27800 | 8. Lockup | exit/overlap | 97% | exit fast + overlap | cyan dot + travelling folder card |
| 835 | 27833 | 8. Lockup | exit/overlap | 98% | exit fast + overlap | cyan dot + travelling folder card |
| 836 | 27867 | 8. Lockup | exit/overlap | 99% | exit fast + overlap | cyan dot + travelling folder card |
| 837 | 27900 | 8. Lockup | exit/overlap | 100% | exit fast + overlap | cyan dot + travelling folder card |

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

