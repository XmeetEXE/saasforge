# Film breakdown — iBanPay (48.0s, 30fps)

Reference (link only, video not included; rights stay with owners): https://www.youtube.com/watch?v=wwIt5ZvROrs

Learn the patterns; never copy assets, layouts, copy, logos or UI. Timings are measured from frame analysis at native fps, ±1 frame. Easing names are equivalents inferred from spacing/blur, not project files. Colours read from compressed frames. Audio loudness only where stated; VO/SFX sync unverified unless noted.

- **World:** violet void, dark/light alternation
- **Protagonist:** one invoice followed end to end
- **Accent discipline:** electric violet; mint green only for success states
- **Duration / frames:** 48000 ms / ~1440 frames at 30fps (33.3 ms/frame)
- **Beats:** 10 measured beats below

## Essence

Problem to product to proof as one continuous camera journey through a purple void. A typed pain question while invoice windows rain around it, a whip-pan logo reveal, then a single invoice followed email to extraction scan to draft to approval to 'Payment sent'. One object transforms instead of disconnected features.

## Colour system

Near-black plum background with a violet radial glow floor rising from the bottom third; the glow is the only background element. One accent (electric violet); mint only for success (check circle, 'Payment sent'): colour = semantics. UI cards are white 'paper' against the void; later thirds flip to light lavender-white for contrast rhythm dark-light-dark-light. Arriving word violet-grey, settled word white: in-progress state colour-coded.

Rules to extract: one accent owns identity; semantic colour only for state (success/alarm/warning); a warm colour used once in a cool film is a plot event; colour change = state change, never decoration; consistent light direction; glow/glass/gradient is the depth system; background is an actor with slow drift, never frozen, never competing.

## Typography

Sentence case, one line, large, centre or left of object. Words arrive violet-grey and settle white; exit blur+drift or scale-down with scene. No bottom captions: type is the caption, about one line per 2-3 s.

General law: kinetic type is the caption. Sentence case, one idea per line, keyword in accent, pain word warm, brand word accent. Arriving text tinted/blurred, settled neutral. Exits blur+drift, tracking-out, shrink-to-corner or camera move, never plain fade alone. Small type + generous negative space = confidence.

## Camera

Continuous virtual camera: slow push-in on type beats, pan across wide sentences, pull-back reveals, orbit/tilt on dashboard (rotationY 15-25deg), dolly toward cursor target before clicks. Camera never fully stops; holds carry 1-2% scale drift. Fast whip (270 ms) into slow settle; UI tours ramp down before each click, up between clicks.

General law: calm camera, energetic objects. Slow push/pull/pan/orbit/tracking, dive to click target, pull back to reveal system. Whip is punctuation. UI planes enter 3D-tilted (perspective ~1200px, rotationY -15..-35deg, rotationX 8-18deg) and correct to front; cards lift toward camera 100-200 ms stagger; exit past camera with blur.

## Sound

Loudness was not the measured focus for this film in the study extract; do not assume a mix. Production target about -14 LUFS, TP <= -1 dBTP. Sparse cues: typing ticks (very sparse or none), whip whoosh, scan sweep, approver ticks, ring-draw riser, success land.

## Beat timeline (ms)

| # | Start ms | End ms | Dur ms | % of film | Beat | Visual | Technique (measured) | Typography | Camera | Transition in |
|---|---|---|---|---|---|---|---|---|---|---|

| 1 | 0 | 4500 | 4500 | 9.4% | Typed hook + invoice rain | 'Still manually entering payment details?' types while invoice windows rain and pile around it | First char ~33 ms, 40-60 ms/char decelerating; char violet then settles white over 150-200 ms; caret stays; at ~1033 ms line + camera scale down together as windows drop in (stagger 100-200 ms, parallax depths, far windows blurred, micro-drift) | Typed sentence case; caret visible after typing | Scale-down makes room, never cuts | Cold open typing; chaos enters around type |
| 2 | 4500 | 7900 | 3400 | 7.1% | Meet + whip-pan logo | 'Meet' blur-resolves, whip-pan to logo + 'AI-powered payment assistant' pill | 'Meet' blurred violet at 4600 ms, sharpens ~700 ms (blur 12 to 0 ease-out), holds ~600 ms, exits right with motion blur 5370-5430 ms; whip 5370-5700 ms (~270 ms) heavy directional blur; logo settle + icon rotate ~400 ms; pill outline draws ~6100 ms, words stagger ~200 ms, pill width springs per word | Single word, then pill words | Whip-pan punctuation, then settle | Whip-pan with motion blur |
| 3 | 7900 | 9600 | 1699 | 3.5% | Sentence pan | 'Send one or multiple invoices' wider than frame; camera pans across it | Pan 8000-9600 ms (~1600 ms); words resolve violet to white left to right as camera passes: reading = camera move | Oversized single line | Pan right at reading speed | Camera move as transition |
| 4 | 9600 | 14200 | 4600 | 9.6% | New mail match-zoom to email UI | 'New mail' pill scales up from glow, email chrome fades in, camera pulls back to full window; cursor drags invoice attachment | Zoom 9633-10900 ms match-zoom no cut; cursor bezier, dwell 300-500 ms pre-click, click scale dip | UI labels only | Dive in, pull back reveal | Match-zoom into UI element, then pull back |
| 5 | 14200 | 19700 | 5500 | 11.5% | Extraction scan | Invoice floats centre; 'It extracts all key details'; scan-line and field highlight boxes | Invoice straightens tilt to flat ~600 ms; corner brackets draw; violet scan gradient sweeps top to bottom ~800 ms (16667 ms start); highlight boxes pop stagger 150-250 ms | Claim line beside object | Slow push; object straightens to camera | Object continuity: same invoice, new state |
| 6 | 19700 | 23400 | 3699 | 7.7% | Seconds later, draft card | 'And seconds later' to payment-draft card; cursor click | Type beat then card rise; cursor dwell + click dip 70-150 ms | Short time claim | Push toward click target | Scale/blur handoff, one element continuous |
| 7 | 23400 | 27000 | 3600 | 7.5% | Sparkle wipe to light world | Sparkle scales huge, shrinks, drifts; 'Time for a quick check' in light world | Sparkle wipe 23400-24800 ms; same sparkle punctuates the headline | Headline with sparkle as punctuation | Locked through wipe | Sparkle scale wipe dark to light |
| 8 | 27000 | 35100 | 8100 | 16.9% | Dashboard tour | Tilted 3D dashboard, cursor tour, DRAFT row click, send-payment form | Plane rotationY 15-25deg correcting; match-zoom DRAFT row to form; cursor ramps down before clicks | UI hierarchy carries story | Orbit/tilt + dolly to targets | Match-zoom inside UI |
| 9 | 35100 | 40100 | 5000 | 10.4% | Approvers + pill morph to check | Approver rows stack, green ticks, 'Payment approved' pill morphs to ring to check, 'Payment sent' | Rows stagger ~600 ms (slow = waiting story) 35400-37100 ms; spinner to tick pop overshoot ~200 ms; morph 37067-39400 ms (~2300 ms): pill shrinks, text dissolves, ring draws clockwise ~900 ms, check stroke draws, 'Payment sent' rises | Status text becomes success text | Calm push; morph is the motion | Object morph: one object, four states, zero cuts |
| 10 | 40100 | 48000 | 7899 | 16.5% | Benefit lines + lockup | Light world: 'Save time. Avoid errors', 'Stay in control' over line-art, logo draw-on lockup + URL pill; hard cut to black 47100 ms | Card shrink-to-phone-shape then text world at 40100 ms; benefit lines stagger; logo draw-on; only true hard cut is final black (diff spike 238) | Benefit lines sentence case | Slow pull-back to calm | Shrink-to-card, then final black cut |

## Beat-by-beat deep notes

### Beat 1: Typed hook + invoice rain (0-4500 ms, 4500 ms)

- **What is on screen:** 'Still manually entering payment details?' types while invoice windows rain and pile around it.
- **Technique / measured timing:** First char ~33 ms, 40-60 ms/char decelerating; char violet then settles white over 150-200 ms; caret stays; at ~1033 ms line + camera scale down together as windows drop in (stagger 100-200 ms, parallax depths, far windows blurred, micro-drift).
- **Typography role:** Typed sentence case; caret visible after typing.
- **Camera:** Scale-down makes room, never cuts.
- **Transition in:** Cold open typing; chaos enters around type.
- **Narrative job:** hook/recognition at 0-9% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 2: Meet + whip-pan logo (4500-7900 ms, 3400 ms)

- **What is on screen:** 'Meet' blur-resolves, whip-pan to logo + 'AI-powered payment assistant' pill.
- **Technique / measured timing:** 'Meet' blurred violet at 4600 ms, sharpens ~700 ms (blur 12 to 0 ease-out), holds ~600 ms, exits right with motion blur 5370-5430 ms; whip 5370-5700 ms (~270 ms) heavy directional blur; logo settle + icon rotate ~400 ms; pill outline draws ~6100 ms, words stagger ~200 ms, pill width springs per word.
- **Typography role:** Single word, then pill words.
- **Camera:** Whip-pan punctuation, then settle.
- **Transition in:** Whip-pan with motion blur.
- **Narrative job:** claim, demonstration or proof at 9-16% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 3: Sentence pan (7900-9600 ms, 1700 ms)

- **What is on screen:** 'Send one or multiple invoices' wider than frame; camera pans across it.
- **Technique / measured timing:** Pan 8000-9600 ms (~1600 ms); words resolve violet to white left to right as camera passes: reading = camera move.
- **Typography role:** Oversized single line.
- **Camera:** Pan right at reading speed.
- **Transition in:** Camera move as transition.
- **Narrative job:** claim, demonstration or proof at 16-20% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 4: New mail match-zoom to email UI (9600-14200 ms, 4600 ms)

- **What is on screen:** 'New mail' pill scales up from glow, email chrome fades in, camera pulls back to full window; cursor drags invoice attachment.
- **Technique / measured timing:** Zoom 9633-10900 ms match-zoom no cut; cursor bezier, dwell 300-500 ms pre-click, click scale dip.
- **Typography role:** UI labels only.
- **Camera:** Dive in, pull back reveal.
- **Transition in:** Match-zoom into UI element, then pull back.
- **Narrative job:** claim, demonstration or proof at 20-30% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 5: Extraction scan (14200-19700 ms, 5500 ms)

- **What is on screen:** Invoice floats centre; 'It extracts all key details'; scan-line and field highlight boxes.
- **Technique / measured timing:** Invoice straightens tilt to flat ~600 ms; corner brackets draw; violet scan gradient sweeps top to bottom ~800 ms (16667 ms start); highlight boxes pop stagger 150-250 ms.
- **Typography role:** Claim line beside object.
- **Camera:** Slow push; object straightens to camera.
- **Transition in:** Object continuity: same invoice, new state.
- **Narrative job:** claim, demonstration or proof at 30-41% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 6: Seconds later, draft card (19700-23400 ms, 3700 ms)

- **What is on screen:** 'And seconds later' to payment-draft card; cursor click.
- **Technique / measured timing:** Type beat then card rise; cursor dwell + click dip 70-150 ms.
- **Typography role:** Short time claim.
- **Camera:** Push toward click target.
- **Transition in:** Scale/blur handoff, one element continuous.
- **Narrative job:** claim, demonstration or proof at 41-49% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 7: Sparkle wipe to light world (23400-27000 ms, 3600 ms)

- **What is on screen:** Sparkle scales huge, shrinks, drifts; 'Time for a quick check' in light world.
- **Technique / measured timing:** Sparkle wipe 23400-24800 ms; same sparkle punctuates the headline.
- **Typography role:** Headline with sparkle as punctuation.
- **Camera:** Locked through wipe.
- **Transition in:** Sparkle scale wipe dark to light.
- **Narrative job:** claim, demonstration or proof at 49-56% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 8: Dashboard tour (27000-35100 ms, 8100 ms)

- **What is on screen:** Tilted 3D dashboard, cursor tour, DRAFT row click, send-payment form.
- **Technique / measured timing:** Plane rotationY 15-25deg correcting; match-zoom DRAFT row to form; cursor ramps down before clicks.
- **Typography role:** UI hierarchy carries story.
- **Camera:** Orbit/tilt + dolly to targets.
- **Transition in:** Match-zoom inside UI.
- **Narrative job:** claim, demonstration or proof at 56-73% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 9: Approvers + pill morph to check (35100-40100 ms, 5000 ms)

- **What is on screen:** Approver rows stack, green ticks, 'Payment approved' pill morphs to ring to check, 'Payment sent'.
- **Technique / measured timing:** Rows stagger ~600 ms (slow = waiting story) 35400-37100 ms; spinner to tick pop overshoot ~200 ms; morph 37067-39400 ms (~2300 ms): pill shrinks, text dissolves, ring draws clockwise ~900 ms, check stroke draws, 'Payment sent' rises.
- **Typography role:** Status text becomes success text.
- **Camera:** Calm push; morph is the motion.
- **Transition in:** Object morph: one object, four states, zero cuts.
- **Narrative job:** claim, demonstration or proof at 73-84% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 10: Benefit lines + lockup (40100-48000 ms, 7900 ms)

- **What is on screen:** Light world: 'Save time. Avoid errors', 'Stay in control' over line-art, logo draw-on lockup + URL pill; hard cut to black 47100 ms.
- **Technique / measured timing:** Card shrink-to-phone-shape then text world at 40100 ms; benefit lines stagger; logo draw-on; only true hard cut is final black (diff spike 238).
- **Typography role:** Benefit lines sentence case.
- **Camera:** Slow pull-back to calm.
- **Transition in:** Shrink-to-card, then final black cut.
- **Narrative job:** lockup/memory at 84-100% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

## Transitions catalogue (this film)

- Beat 1 in: Cold open typing; chaos enters around type. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 2 in: Whip-pan with motion blur. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 3 in: Camera move as transition. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 4 in: Match-zoom into UI element, then pull back. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 5 in: Object continuity: same invoice, new state. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 6 in: Scale/blur handoff, one element continuous. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 7 in: Sparkle scale wipe dark to light. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 8 in: Match-zoom inside UI. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 9 in: Object morph: one object, four states, zero cuts. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 10 in: Shrink-to-card, then final black cut. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.

## Steals (patterns, adapted — never assets)

1. **Typed pain question while the problem literally piles up around the text.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
2. **Follow ONE object (invoice) through the whole product story.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
3. **Pill to ring to check morph for the success state (~2300 ms, zero cuts).**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
4. **Sentence wider than frame + camera pan to read it.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
5. **Colour-coded arriving vs settled word states.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
6. **Approver rows arriving slowly (~600 ms stagger) to dramatise waiting.**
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

| 0 | 0 | 1. Typed hook + invoice rain | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 1 | 33 | 1. Typed hook + invoice rain | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 2 | 67 | 1. Typed hook + invoice rain | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 3 | 100 | 1. Typed hook + invoice rain | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 4 | 133 | 1. Typed hook + invoice rain | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 5 | 167 | 1. Typed hook + invoice rain | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 6 | 200 | 1. Typed hook + invoice rain | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 7 | 233 | 1. Typed hook + invoice rain | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 8 | 267 | 1. Typed hook + invoice rain | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 9 | 300 | 1. Typed hook + invoice rain | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 10 | 333 | 1. Typed hook + invoice rain | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 11 | 367 | 1. Typed hook + invoice rain | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 12 | 400 | 1. Typed hook + invoice rain | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 13 | 433 | 1. Typed hook + invoice rain | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 14 | 467 | 1. Typed hook + invoice rain | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 15 | 500 | 1. Typed hook + invoice rain | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 16 | 533 | 1. Typed hook + invoice rain | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 17 | 567 | 1. Typed hook + invoice rain | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 18 | 600 | 1. Typed hook + invoice rain | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 19 | 633 | 1. Typed hook + invoice rain | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 20 | 667 | 1. Typed hook + invoice rain | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 21 | 700 | 1. Typed hook + invoice rain | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 22 | 733 | 1. Typed hook + invoice rain | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 23 | 767 | 1. Typed hook + invoice rain | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 24 | 800 | 1. Typed hook + invoice rain | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 25 | 833 | 1. Typed hook + invoice rain | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 26 | 867 | 1. Typed hook + invoice rain | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 27 | 900 | 1. Typed hook + invoice rain | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 28 | 933 | 1. Typed hook + invoice rain | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 29 | 967 | 1. Typed hook + invoice rain | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 30 | 1000 | 1. Typed hook + invoice rain | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 31 | 1033 | 1. Typed hook + invoice rain | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 32 | 1067 | 1. Typed hook + invoice rain | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 33 | 1100 | 1. Typed hook + invoice rain | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 34 | 1133 | 1. Typed hook + invoice rain | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 35 | 1167 | 1. Typed hook + invoice rain | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 36 | 1200 | 1. Typed hook + invoice rain | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 37 | 1233 | 1. Typed hook + invoice rain | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 38 | 1267 | 1. Typed hook + invoice rain | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 39 | 1300 | 1. Typed hook + invoice rain | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 40 | 1333 | 1. Typed hook + invoice rain | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 41 | 1367 | 1. Typed hook + invoice rain | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 42 | 1400 | 1. Typed hook + invoice rain | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 43 | 1433 | 1. Typed hook + invoice rain | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 44 | 1467 | 1. Typed hook + invoice rain | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 45 | 1500 | 1. Typed hook + invoice rain | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 46 | 1533 | 1. Typed hook + invoice rain | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 47 | 1567 | 1. Typed hook + invoice rain | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 48 | 1600 | 1. Typed hook + invoice rain | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 49 | 1633 | 1. Typed hook + invoice rain | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 50 | 1667 | 1. Typed hook + invoice rain | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 51 | 1700 | 1. Typed hook + invoice rain | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 52 | 1733 | 1. Typed hook + invoice rain | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 53 | 1767 | 1. Typed hook + invoice rain | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 54 | 1800 | 1. Typed hook + invoice rain | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 55 | 1833 | 1. Typed hook + invoice rain | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 56 | 1867 | 1. Typed hook + invoice rain | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 57 | 1900 | 1. Typed hook + invoice rain | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 58 | 1933 | 1. Typed hook + invoice rain | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 59 | 1967 | 1. Typed hook + invoice rain | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 60 | 2000 | 1. Typed hook + invoice rain | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 61 | 2033 | 1. Typed hook + invoice rain | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 62 | 2067 | 1. Typed hook + invoice rain | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 63 | 2100 | 1. Typed hook + invoice rain | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 64 | 2133 | 1. Typed hook + invoice rain | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 65 | 2167 | 1. Typed hook + invoice rain | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 66 | 2200 | 1. Typed hook + invoice rain | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 67 | 2233 | 1. Typed hook + invoice rain | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 68 | 2267 | 1. Typed hook + invoice rain | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 69 | 2300 | 1. Typed hook + invoice rain | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 70 | 2333 | 1. Typed hook + invoice rain | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 71 | 2367 | 1. Typed hook + invoice rain | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 72 | 2400 | 1. Typed hook + invoice rain | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 73 | 2433 | 1. Typed hook + invoice rain | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 74 | 2467 | 1. Typed hook + invoice rain | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 75 | 2500 | 1. Typed hook + invoice rain | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 76 | 2533 | 1. Typed hook + invoice rain | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 77 | 2567 | 1. Typed hook + invoice rain | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 78 | 2600 | 1. Typed hook + invoice rain | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 79 | 2633 | 1. Typed hook + invoice rain | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 80 | 2667 | 1. Typed hook + invoice rain | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 81 | 2700 | 1. Typed hook + invoice rain | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 82 | 2733 | 1. Typed hook + invoice rain | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 83 | 2767 | 1. Typed hook + invoice rain | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 84 | 2800 | 1. Typed hook + invoice rain | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 85 | 2833 | 1. Typed hook + invoice rain | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 86 | 2867 | 1. Typed hook + invoice rain | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 87 | 2900 | 1. Typed hook + invoice rain | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 88 | 2933 | 1. Typed hook + invoice rain | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 89 | 2967 | 1. Typed hook + invoice rain | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 90 | 3000 | 1. Typed hook + invoice rain | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 91 | 3033 | 1. Typed hook + invoice rain | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 92 | 3067 | 1. Typed hook + invoice rain | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 93 | 3100 | 1. Typed hook + invoice rain | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 94 | 3133 | 1. Typed hook + invoice rain | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 95 | 3167 | 1. Typed hook + invoice rain | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 96 | 3200 | 1. Typed hook + invoice rain | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 97 | 3233 | 1. Typed hook + invoice rain | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 98 | 3267 | 1. Typed hook + invoice rain | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 99 | 3300 | 1. Typed hook + invoice rain | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 100 | 3333 | 1. Typed hook + invoice rain | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 101 | 3367 | 1. Typed hook + invoice rain | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 102 | 3400 | 1. Typed hook + invoice rain | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 103 | 3433 | 1. Typed hook + invoice rain | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 104 | 3467 | 1. Typed hook + invoice rain | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 105 | 3500 | 1. Typed hook + invoice rain | develop/hold | 78% | drift/hold | one invoice followed end to end |
| 106 | 3533 | 1. Typed hook + invoice rain | payoff/settle | 79% | settle | one invoice followed end to end |
| 107 | 3567 | 1. Typed hook + invoice rain | payoff/settle | 79% | settle | one invoice followed end to end |
| 108 | 3600 | 1. Typed hook + invoice rain | payoff/settle | 80% | settle | one invoice followed end to end |
| 109 | 3633 | 1. Typed hook + invoice rain | payoff/settle | 81% | settle | one invoice followed end to end |
| 110 | 3667 | 1. Typed hook + invoice rain | payoff/settle | 81% | settle | one invoice followed end to end |
| 111 | 3700 | 1. Typed hook + invoice rain | payoff/settle | 82% | settle | one invoice followed end to end |
| 112 | 3733 | 1. Typed hook + invoice rain | payoff/settle | 83% | settle | one invoice followed end to end |
| 113 | 3767 | 1. Typed hook + invoice rain | payoff/settle | 84% | settle | one invoice followed end to end |
| 114 | 3800 | 1. Typed hook + invoice rain | payoff/settle | 84% | settle | one invoice followed end to end |
| 115 | 3833 | 1. Typed hook + invoice rain | payoff/settle | 85% | settle | one invoice followed end to end |
| 116 | 3867 | 1. Typed hook + invoice rain | payoff/settle | 86% | settle | one invoice followed end to end |
| 117 | 3900 | 1. Typed hook + invoice rain | payoff/settle | 87% | settle | one invoice followed end to end |
| 118 | 3933 | 1. Typed hook + invoice rain | payoff/settle | 87% | settle | one invoice followed end to end |
| 119 | 3967 | 1. Typed hook + invoice rain | payoff/settle | 88% | settle | one invoice followed end to end |
| 120 | 4000 | 1. Typed hook + invoice rain | payoff/settle | 89% | settle | one invoice followed end to end |
| 121 | 4033 | 1. Typed hook + invoice rain | payoff/settle | 90% | settle | one invoice followed end to end |
| 122 | 4067 | 1. Typed hook + invoice rain | payoff/settle | 90% | settle | one invoice followed end to end |
| 123 | 4100 | 1. Typed hook + invoice rain | payoff/settle | 91% | settle | one invoice followed end to end |
| 124 | 4133 | 1. Typed hook + invoice rain | payoff/settle | 92% | settle | one invoice followed end to end |
| 125 | 4167 | 1. Typed hook + invoice rain | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 126 | 4200 | 1. Typed hook + invoice rain | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 127 | 4233 | 1. Typed hook + invoice rain | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 128 | 4267 | 1. Typed hook + invoice rain | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 129 | 4300 | 1. Typed hook + invoice rain | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 130 | 4333 | 1. Typed hook + invoice rain | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 131 | 4367 | 1. Typed hook + invoice rain | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 132 | 4400 | 1. Typed hook + invoice rain | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 133 | 4433 | 1. Typed hook + invoice rain | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 134 | 4467 | 1. Typed hook + invoice rain | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 135 | 4500 | 2. Meet + whip-pan logo | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 136 | 4533 | 2. Meet + whip-pan logo | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 137 | 4567 | 2. Meet + whip-pan logo | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 138 | 4600 | 2. Meet + whip-pan logo | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 139 | 4633 | 2. Meet + whip-pan logo | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 140 | 4667 | 2. Meet + whip-pan logo | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 141 | 4700 | 2. Meet + whip-pan logo | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 142 | 4733 | 2. Meet + whip-pan logo | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 143 | 4767 | 2. Meet + whip-pan logo | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 144 | 4800 | 2. Meet + whip-pan logo | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 145 | 4833 | 2. Meet + whip-pan logo | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 146 | 4867 | 2. Meet + whip-pan logo | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 147 | 4900 | 2. Meet + whip-pan logo | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 148 | 4933 | 2. Meet + whip-pan logo | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 149 | 4967 | 2. Meet + whip-pan logo | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 150 | 5000 | 2. Meet + whip-pan logo | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 151 | 5033 | 2. Meet + whip-pan logo | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 152 | 5067 | 2. Meet + whip-pan logo | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 153 | 5100 | 2. Meet + whip-pan logo | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 154 | 5133 | 2. Meet + whip-pan logo | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 155 | 5167 | 2. Meet + whip-pan logo | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 156 | 5200 | 2. Meet + whip-pan logo | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 157 | 5233 | 2. Meet + whip-pan logo | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 158 | 5267 | 2. Meet + whip-pan logo | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 159 | 5300 | 2. Meet + whip-pan logo | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 160 | 5333 | 2. Meet + whip-pan logo | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 161 | 5367 | 2. Meet + whip-pan logo | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 162 | 5400 | 2. Meet + whip-pan logo | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 163 | 5433 | 2. Meet + whip-pan logo | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 164 | 5467 | 2. Meet + whip-pan logo | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 165 | 5500 | 2. Meet + whip-pan logo | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 166 | 5533 | 2. Meet + whip-pan logo | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 167 | 5567 | 2. Meet + whip-pan logo | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 168 | 5600 | 2. Meet + whip-pan logo | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 169 | 5633 | 2. Meet + whip-pan logo | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 170 | 5667 | 2. Meet + whip-pan logo | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 171 | 5700 | 2. Meet + whip-pan logo | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 172 | 5733 | 2. Meet + whip-pan logo | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 173 | 5767 | 2. Meet + whip-pan logo | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 174 | 5800 | 2. Meet + whip-pan logo | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 175 | 5833 | 2. Meet + whip-pan logo | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 176 | 5867 | 2. Meet + whip-pan logo | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 177 | 5900 | 2. Meet + whip-pan logo | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 178 | 5933 | 2. Meet + whip-pan logo | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 179 | 5967 | 2. Meet + whip-pan logo | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 180 | 6000 | 2. Meet + whip-pan logo | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 181 | 6033 | 2. Meet + whip-pan logo | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 182 | 6067 | 2. Meet + whip-pan logo | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 183 | 6100 | 2. Meet + whip-pan logo | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 184 | 6133 | 2. Meet + whip-pan logo | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 185 | 6167 | 2. Meet + whip-pan logo | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 186 | 6200 | 2. Meet + whip-pan logo | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 187 | 6233 | 2. Meet + whip-pan logo | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 188 | 6267 | 2. Meet + whip-pan logo | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 189 | 6300 | 2. Meet + whip-pan logo | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 190 | 6333 | 2. Meet + whip-pan logo | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 191 | 6367 | 2. Meet + whip-pan logo | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 192 | 6400 | 2. Meet + whip-pan logo | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 193 | 6433 | 2. Meet + whip-pan logo | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 194 | 6467 | 2. Meet + whip-pan logo | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 195 | 6500 | 2. Meet + whip-pan logo | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 196 | 6533 | 2. Meet + whip-pan logo | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 197 | 6567 | 2. Meet + whip-pan logo | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 198 | 6600 | 2. Meet + whip-pan logo | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 199 | 6633 | 2. Meet + whip-pan logo | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 200 | 6667 | 2. Meet + whip-pan logo | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 201 | 6700 | 2. Meet + whip-pan logo | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 202 | 6733 | 2. Meet + whip-pan logo | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 203 | 6767 | 2. Meet + whip-pan logo | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 204 | 6800 | 2. Meet + whip-pan logo | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 205 | 6833 | 2. Meet + whip-pan logo | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 206 | 6867 | 2. Meet + whip-pan logo | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 207 | 6900 | 2. Meet + whip-pan logo | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 208 | 6933 | 2. Meet + whip-pan logo | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 209 | 6967 | 2. Meet + whip-pan logo | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 210 | 7000 | 2. Meet + whip-pan logo | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 211 | 7033 | 2. Meet + whip-pan logo | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 212 | 7067 | 2. Meet + whip-pan logo | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 213 | 7100 | 2. Meet + whip-pan logo | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 214 | 7133 | 2. Meet + whip-pan logo | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 215 | 7167 | 2. Meet + whip-pan logo | payoff/settle | 78% | settle | one invoice followed end to end |
| 216 | 7200 | 2. Meet + whip-pan logo | payoff/settle | 79% | settle | one invoice followed end to end |
| 217 | 7233 | 2. Meet + whip-pan logo | payoff/settle | 80% | settle | one invoice followed end to end |
| 218 | 7267 | 2. Meet + whip-pan logo | payoff/settle | 81% | settle | one invoice followed end to end |
| 219 | 7300 | 2. Meet + whip-pan logo | payoff/settle | 82% | settle | one invoice followed end to end |
| 220 | 7333 | 2. Meet + whip-pan logo | payoff/settle | 83% | settle | one invoice followed end to end |
| 221 | 7367 | 2. Meet + whip-pan logo | payoff/settle | 84% | settle | one invoice followed end to end |
| 222 | 7400 | 2. Meet + whip-pan logo | payoff/settle | 85% | settle | one invoice followed end to end |
| 223 | 7433 | 2. Meet + whip-pan logo | payoff/settle | 86% | settle | one invoice followed end to end |
| 224 | 7467 | 2. Meet + whip-pan logo | payoff/settle | 87% | settle | one invoice followed end to end |
| 225 | 7500 | 2. Meet + whip-pan logo | payoff/settle | 88% | settle | one invoice followed end to end |
| 226 | 7533 | 2. Meet + whip-pan logo | payoff/settle | 89% | settle | one invoice followed end to end |
| 227 | 7567 | 2. Meet + whip-pan logo | payoff/settle | 90% | settle | one invoice followed end to end |
| 228 | 7600 | 2. Meet + whip-pan logo | payoff/settle | 91% | settle | one invoice followed end to end |
| 229 | 7633 | 2. Meet + whip-pan logo | exit/overlap | 92% | exit fast + overlap | one invoice followed end to end |
| 230 | 7667 | 2. Meet + whip-pan logo | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 231 | 7700 | 2. Meet + whip-pan logo | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 232 | 7733 | 2. Meet + whip-pan logo | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 233 | 7767 | 2. Meet + whip-pan logo | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 234 | 7800 | 2. Meet + whip-pan logo | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 235 | 7833 | 2. Meet + whip-pan logo | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 236 | 7867 | 2. Meet + whip-pan logo | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 237 | 7900 | 3. Sentence pan | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 238 | 7933 | 3. Sentence pan | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 239 | 7967 | 3. Sentence pan | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 240 | 8000 | 3. Sentence pan | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 241 | 8033 | 3. Sentence pan | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 242 | 8067 | 3. Sentence pan | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 243 | 8100 | 3. Sentence pan | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 244 | 8133 | 3. Sentence pan | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 245 | 8167 | 3. Sentence pan | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 246 | 8200 | 3. Sentence pan | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 247 | 8233 | 3. Sentence pan | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 248 | 8267 | 3. Sentence pan | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 249 | 8300 | 3. Sentence pan | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 250 | 8333 | 3. Sentence pan | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 251 | 8367 | 3. Sentence pan | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 252 | 8400 | 3. Sentence pan | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 253 | 8433 | 3. Sentence pan | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 254 | 8467 | 3. Sentence pan | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 255 | 8500 | 3. Sentence pan | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 256 | 8533 | 3. Sentence pan | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 257 | 8567 | 3. Sentence pan | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 258 | 8600 | 3. Sentence pan | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 259 | 8633 | 3. Sentence pan | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 260 | 8667 | 3. Sentence pan | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 261 | 8700 | 3. Sentence pan | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 262 | 8733 | 3. Sentence pan | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 263 | 8767 | 3. Sentence pan | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 264 | 8800 | 3. Sentence pan | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 265 | 8833 | 3. Sentence pan | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 266 | 8867 | 3. Sentence pan | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 267 | 8900 | 3. Sentence pan | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 268 | 8933 | 3. Sentence pan | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 269 | 8967 | 3. Sentence pan | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 270 | 9000 | 3. Sentence pan | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 271 | 9033 | 3. Sentence pan | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 272 | 9067 | 3. Sentence pan | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 273 | 9100 | 3. Sentence pan | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 274 | 9133 | 3. Sentence pan | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 275 | 9167 | 3. Sentence pan | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 276 | 9200 | 3. Sentence pan | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 277 | 9233 | 3. Sentence pan | payoff/settle | 78% | settle | one invoice followed end to end |
| 278 | 9267 | 3. Sentence pan | payoff/settle | 80% | settle | one invoice followed end to end |
| 279 | 9300 | 3. Sentence pan | payoff/settle | 82% | settle | one invoice followed end to end |
| 280 | 9333 | 3. Sentence pan | payoff/settle | 84% | settle | one invoice followed end to end |
| 281 | 9367 | 3. Sentence pan | payoff/settle | 86% | settle | one invoice followed end to end |
| 282 | 9400 | 3. Sentence pan | payoff/settle | 88% | settle | one invoice followed end to end |
| 283 | 9433 | 3. Sentence pan | payoff/settle | 90% | settle | one invoice followed end to end |
| 284 | 9467 | 3. Sentence pan | exit/overlap | 92% | exit fast + overlap | one invoice followed end to end |
| 285 | 9500 | 3. Sentence pan | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 286 | 9533 | 3. Sentence pan | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 287 | 9567 | 3. Sentence pan | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 288 | 9600 | 4. New mail match-zoom to email UI | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 289 | 9633 | 4. New mail match-zoom to email UI | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 290 | 9667 | 4. New mail match-zoom to email UI | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 291 | 9700 | 4. New mail match-zoom to email UI | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 292 | 9733 | 4. New mail match-zoom to email UI | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 293 | 9767 | 4. New mail match-zoom to email UI | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 294 | 9800 | 4. New mail match-zoom to email UI | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 295 | 9833 | 4. New mail match-zoom to email UI | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 296 | 9867 | 4. New mail match-zoom to email UI | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 297 | 9900 | 4. New mail match-zoom to email UI | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 298 | 9933 | 4. New mail match-zoom to email UI | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 299 | 9967 | 4. New mail match-zoom to email UI | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 300 | 10000 | 4. New mail match-zoom to email UI | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 301 | 10033 | 4. New mail match-zoom to email UI | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 302 | 10067 | 4. New mail match-zoom to email UI | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 303 | 10100 | 4. New mail match-zoom to email UI | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 304 | 10133 | 4. New mail match-zoom to email UI | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 305 | 10167 | 4. New mail match-zoom to email UI | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 306 | 10200 | 4. New mail match-zoom to email UI | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 307 | 10233 | 4. New mail match-zoom to email UI | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 308 | 10267 | 4. New mail match-zoom to email UI | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 309 | 10300 | 4. New mail match-zoom to email UI | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 310 | 10333 | 4. New mail match-zoom to email UI | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 311 | 10367 | 4. New mail match-zoom to email UI | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 312 | 10400 | 4. New mail match-zoom to email UI | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 313 | 10433 | 4. New mail match-zoom to email UI | develop/hold | 18% | drift/hold | one invoice followed end to end |
| 314 | 10467 | 4. New mail match-zoom to email UI | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 315 | 10500 | 4. New mail match-zoom to email UI | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 316 | 10533 | 4. New mail match-zoom to email UI | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 317 | 10567 | 4. New mail match-zoom to email UI | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 318 | 10600 | 4. New mail match-zoom to email UI | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 319 | 10633 | 4. New mail match-zoom to email UI | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 320 | 10667 | 4. New mail match-zoom to email UI | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 321 | 10700 | 4. New mail match-zoom to email UI | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 322 | 10733 | 4. New mail match-zoom to email UI | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 323 | 10767 | 4. New mail match-zoom to email UI | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 324 | 10800 | 4. New mail match-zoom to email UI | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 325 | 10833 | 4. New mail match-zoom to email UI | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 326 | 10867 | 4. New mail match-zoom to email UI | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 327 | 10900 | 4. New mail match-zoom to email UI | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 328 | 10933 | 4. New mail match-zoom to email UI | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 329 | 10967 | 4. New mail match-zoom to email UI | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 330 | 11000 | 4. New mail match-zoom to email UI | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 331 | 11033 | 4. New mail match-zoom to email UI | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 332 | 11067 | 4. New mail match-zoom to email UI | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 333 | 11100 | 4. New mail match-zoom to email UI | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 334 | 11133 | 4. New mail match-zoom to email UI | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 335 | 11167 | 4. New mail match-zoom to email UI | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 336 | 11200 | 4. New mail match-zoom to email UI | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 337 | 11233 | 4. New mail match-zoom to email UI | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 338 | 11267 | 4. New mail match-zoom to email UI | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 339 | 11300 | 4. New mail match-zoom to email UI | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 340 | 11333 | 4. New mail match-zoom to email UI | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 341 | 11367 | 4. New mail match-zoom to email UI | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 342 | 11400 | 4. New mail match-zoom to email UI | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 343 | 11433 | 4. New mail match-zoom to email UI | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 344 | 11467 | 4. New mail match-zoom to email UI | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 345 | 11500 | 4. New mail match-zoom to email UI | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 346 | 11533 | 4. New mail match-zoom to email UI | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 347 | 11567 | 4. New mail match-zoom to email UI | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 348 | 11600 | 4. New mail match-zoom to email UI | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 349 | 11633 | 4. New mail match-zoom to email UI | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 350 | 11667 | 4. New mail match-zoom to email UI | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 351 | 11700 | 4. New mail match-zoom to email UI | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 352 | 11733 | 4. New mail match-zoom to email UI | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 353 | 11767 | 4. New mail match-zoom to email UI | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 354 | 11800 | 4. New mail match-zoom to email UI | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 355 | 11833 | 4. New mail match-zoom to email UI | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 356 | 11867 | 4. New mail match-zoom to email UI | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 357 | 11900 | 4. New mail match-zoom to email UI | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 358 | 11933 | 4. New mail match-zoom to email UI | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 359 | 11967 | 4. New mail match-zoom to email UI | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 360 | 12000 | 4. New mail match-zoom to email UI | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 361 | 12033 | 4. New mail match-zoom to email UI | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 362 | 12067 | 4. New mail match-zoom to email UI | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 363 | 12100 | 4. New mail match-zoom to email UI | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 364 | 12133 | 4. New mail match-zoom to email UI | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 365 | 12167 | 4. New mail match-zoom to email UI | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 366 | 12200 | 4. New mail match-zoom to email UI | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 367 | 12233 | 4. New mail match-zoom to email UI | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 368 | 12267 | 4. New mail match-zoom to email UI | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 369 | 12300 | 4. New mail match-zoom to email UI | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 370 | 12333 | 4. New mail match-zoom to email UI | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 371 | 12367 | 4. New mail match-zoom to email UI | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 372 | 12400 | 4. New mail match-zoom to email UI | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 373 | 12433 | 4. New mail match-zoom to email UI | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 374 | 12467 | 4. New mail match-zoom to email UI | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 375 | 12500 | 4. New mail match-zoom to email UI | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 376 | 12533 | 4. New mail match-zoom to email UI | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 377 | 12567 | 4. New mail match-zoom to email UI | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 378 | 12600 | 4. New mail match-zoom to email UI | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 379 | 12633 | 4. New mail match-zoom to email UI | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 380 | 12667 | 4. New mail match-zoom to email UI | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 381 | 12700 | 4. New mail match-zoom to email UI | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 382 | 12733 | 4. New mail match-zoom to email UI | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 383 | 12767 | 4. New mail match-zoom to email UI | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 384 | 12800 | 4. New mail match-zoom to email UI | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 385 | 12833 | 4. New mail match-zoom to email UI | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 386 | 12867 | 4. New mail match-zoom to email UI | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 387 | 12900 | 4. New mail match-zoom to email UI | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 388 | 12933 | 4. New mail match-zoom to email UI | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 389 | 12967 | 4. New mail match-zoom to email UI | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 390 | 13000 | 4. New mail match-zoom to email UI | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 391 | 13033 | 4. New mail match-zoom to email UI | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 392 | 13067 | 4. New mail match-zoom to email UI | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 393 | 13100 | 4. New mail match-zoom to email UI | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 394 | 13133 | 4. New mail match-zoom to email UI | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 395 | 13167 | 4. New mail match-zoom to email UI | develop/hold | 78% | drift/hold | one invoice followed end to end |
| 396 | 13200 | 4. New mail match-zoom to email UI | payoff/settle | 78% | settle | one invoice followed end to end |
| 397 | 13233 | 4. New mail match-zoom to email UI | payoff/settle | 79% | settle | one invoice followed end to end |
| 398 | 13267 | 4. New mail match-zoom to email UI | payoff/settle | 80% | settle | one invoice followed end to end |
| 399 | 13300 | 4. New mail match-zoom to email UI | payoff/settle | 80% | settle | one invoice followed end to end |
| 400 | 13333 | 4. New mail match-zoom to email UI | payoff/settle | 81% | settle | one invoice followed end to end |
| 401 | 13367 | 4. New mail match-zoom to email UI | payoff/settle | 82% | settle | one invoice followed end to end |
| 402 | 13400 | 4. New mail match-zoom to email UI | payoff/settle | 83% | settle | one invoice followed end to end |
| 403 | 13433 | 4. New mail match-zoom to email UI | payoff/settle | 83% | settle | one invoice followed end to end |
| 404 | 13467 | 4. New mail match-zoom to email UI | payoff/settle | 84% | settle | one invoice followed end to end |
| 405 | 13500 | 4. New mail match-zoom to email UI | payoff/settle | 85% | settle | one invoice followed end to end |
| 406 | 13533 | 4. New mail match-zoom to email UI | payoff/settle | 86% | settle | one invoice followed end to end |
| 407 | 13567 | 4. New mail match-zoom to email UI | payoff/settle | 86% | settle | one invoice followed end to end |
| 408 | 13600 | 4. New mail match-zoom to email UI | payoff/settle | 87% | settle | one invoice followed end to end |
| 409 | 13633 | 4. New mail match-zoom to email UI | payoff/settle | 88% | settle | one invoice followed end to end |
| 410 | 13667 | 4. New mail match-zoom to email UI | payoff/settle | 88% | settle | one invoice followed end to end |
| 411 | 13700 | 4. New mail match-zoom to email UI | payoff/settle | 89% | settle | one invoice followed end to end |
| 412 | 13733 | 4. New mail match-zoom to email UI | payoff/settle | 90% | settle | one invoice followed end to end |
| 413 | 13767 | 4. New mail match-zoom to email UI | payoff/settle | 91% | settle | one invoice followed end to end |
| 414 | 13800 | 4. New mail match-zoom to email UI | payoff/settle | 91% | settle | one invoice followed end to end |
| 415 | 13833 | 4. New mail match-zoom to email UI | exit/overlap | 92% | exit fast + overlap | one invoice followed end to end |
| 416 | 13867 | 4. New mail match-zoom to email UI | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 417 | 13900 | 4. New mail match-zoom to email UI | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 418 | 13933 | 4. New mail match-zoom to email UI | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 419 | 13967 | 4. New mail match-zoom to email UI | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 420 | 14000 | 4. New mail match-zoom to email UI | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 421 | 14033 | 4. New mail match-zoom to email UI | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 422 | 14067 | 4. New mail match-zoom to email UI | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 423 | 14100 | 4. New mail match-zoom to email UI | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 424 | 14133 | 4. New mail match-zoom to email UI | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 425 | 14167 | 4. New mail match-zoom to email UI | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 426 | 14200 | 5. Extraction scan | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 427 | 14233 | 5. Extraction scan | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 428 | 14267 | 5. Extraction scan | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 429 | 14300 | 5. Extraction scan | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 430 | 14333 | 5. Extraction scan | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 431 | 14367 | 5. Extraction scan | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 432 | 14400 | 5. Extraction scan | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 433 | 14433 | 5. Extraction scan | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 434 | 14467 | 5. Extraction scan | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 435 | 14500 | 5. Extraction scan | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 436 | 14533 | 5. Extraction scan | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 437 | 14567 | 5. Extraction scan | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 438 | 14600 | 5. Extraction scan | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 439 | 14633 | 5. Extraction scan | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 440 | 14667 | 5. Extraction scan | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 441 | 14700 | 5. Extraction scan | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 442 | 14733 | 5. Extraction scan | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 443 | 14767 | 5. Extraction scan | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 444 | 14800 | 5. Extraction scan | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 445 | 14833 | 5. Extraction scan | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 446 | 14867 | 5. Extraction scan | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 447 | 14900 | 5. Extraction scan | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 448 | 14933 | 5. Extraction scan | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 449 | 14967 | 5. Extraction scan | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 450 | 15000 | 5. Extraction scan | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 451 | 15033 | 5. Extraction scan | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 452 | 15067 | 5. Extraction scan | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 453 | 15100 | 5. Extraction scan | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 454 | 15133 | 5. Extraction scan | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 455 | 15167 | 5. Extraction scan | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 456 | 15200 | 5. Extraction scan | develop/hold | 18% | drift/hold | one invoice followed end to end |
| 457 | 15233 | 5. Extraction scan | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 458 | 15267 | 5. Extraction scan | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 459 | 15300 | 5. Extraction scan | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 460 | 15333 | 5. Extraction scan | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 461 | 15367 | 5. Extraction scan | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 462 | 15400 | 5. Extraction scan | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 463 | 15433 | 5. Extraction scan | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 464 | 15467 | 5. Extraction scan | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 465 | 15500 | 5. Extraction scan | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 466 | 15533 | 5. Extraction scan | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 467 | 15567 | 5. Extraction scan | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 468 | 15600 | 5. Extraction scan | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 469 | 15633 | 5. Extraction scan | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 470 | 15667 | 5. Extraction scan | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 471 | 15700 | 5. Extraction scan | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 472 | 15733 | 5. Extraction scan | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 473 | 15767 | 5. Extraction scan | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 474 | 15800 | 5. Extraction scan | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 475 | 15833 | 5. Extraction scan | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 476 | 15867 | 5. Extraction scan | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 477 | 15900 | 5. Extraction scan | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 478 | 15933 | 5. Extraction scan | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 479 | 15967 | 5. Extraction scan | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 480 | 16000 | 5. Extraction scan | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 481 | 16033 | 5. Extraction scan | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 482 | 16067 | 5. Extraction scan | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 483 | 16100 | 5. Extraction scan | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 484 | 16133 | 5. Extraction scan | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 485 | 16167 | 5. Extraction scan | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 486 | 16200 | 5. Extraction scan | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 487 | 16233 | 5. Extraction scan | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 488 | 16267 | 5. Extraction scan | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 489 | 16300 | 5. Extraction scan | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 490 | 16333 | 5. Extraction scan | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 491 | 16367 | 5. Extraction scan | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 492 | 16400 | 5. Extraction scan | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 493 | 16433 | 5. Extraction scan | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 494 | 16467 | 5. Extraction scan | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 495 | 16500 | 5. Extraction scan | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 496 | 16533 | 5. Extraction scan | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 497 | 16567 | 5. Extraction scan | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 498 | 16600 | 5. Extraction scan | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 499 | 16633 | 5. Extraction scan | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 500 | 16667 | 5. Extraction scan | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 501 | 16700 | 5. Extraction scan | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 502 | 16733 | 5. Extraction scan | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 503 | 16767 | 5. Extraction scan | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 504 | 16800 | 5. Extraction scan | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 505 | 16833 | 5. Extraction scan | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 506 | 16867 | 5. Extraction scan | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 507 | 16900 | 5. Extraction scan | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 508 | 16933 | 5. Extraction scan | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 509 | 16967 | 5. Extraction scan | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 510 | 17000 | 5. Extraction scan | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 511 | 17033 | 5. Extraction scan | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 512 | 17067 | 5. Extraction scan | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 513 | 17100 | 5. Extraction scan | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 514 | 17133 | 5. Extraction scan | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 515 | 17167 | 5. Extraction scan | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 516 | 17200 | 5. Extraction scan | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 517 | 17233 | 5. Extraction scan | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 518 | 17267 | 5. Extraction scan | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 519 | 17300 | 5. Extraction scan | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 520 | 17333 | 5. Extraction scan | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 521 | 17367 | 5. Extraction scan | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 522 | 17400 | 5. Extraction scan | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 523 | 17433 | 5. Extraction scan | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 524 | 17467 | 5. Extraction scan | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 525 | 17500 | 5. Extraction scan | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 526 | 17533 | 5. Extraction scan | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 527 | 17567 | 5. Extraction scan | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 528 | 17600 | 5. Extraction scan | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 529 | 17633 | 5. Extraction scan | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 530 | 17667 | 5. Extraction scan | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 531 | 17700 | 5. Extraction scan | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 532 | 17733 | 5. Extraction scan | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 533 | 17767 | 5. Extraction scan | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 534 | 17800 | 5. Extraction scan | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 535 | 17833 | 5. Extraction scan | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 536 | 17867 | 5. Extraction scan | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 537 | 17900 | 5. Extraction scan | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 538 | 17933 | 5. Extraction scan | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 539 | 17967 | 5. Extraction scan | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 540 | 18000 | 5. Extraction scan | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 541 | 18033 | 5. Extraction scan | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 542 | 18067 | 5. Extraction scan | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 543 | 18100 | 5. Extraction scan | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 544 | 18133 | 5. Extraction scan | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 545 | 18167 | 5. Extraction scan | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 546 | 18200 | 5. Extraction scan | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 547 | 18233 | 5. Extraction scan | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 548 | 18267 | 5. Extraction scan | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 549 | 18300 | 5. Extraction scan | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 550 | 18333 | 5. Extraction scan | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 551 | 18367 | 5. Extraction scan | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 552 | 18400 | 5. Extraction scan | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 553 | 18433 | 5. Extraction scan | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 554 | 18467 | 5. Extraction scan | develop/hold | 78% | drift/hold | one invoice followed end to end |
| 555 | 18500 | 5. Extraction scan | payoff/settle | 78% | settle | one invoice followed end to end |
| 556 | 18533 | 5. Extraction scan | payoff/settle | 79% | settle | one invoice followed end to end |
| 557 | 18567 | 5. Extraction scan | payoff/settle | 79% | settle | one invoice followed end to end |
| 558 | 18600 | 5. Extraction scan | payoff/settle | 80% | settle | one invoice followed end to end |
| 559 | 18633 | 5. Extraction scan | payoff/settle | 81% | settle | one invoice followed end to end |
| 560 | 18667 | 5. Extraction scan | payoff/settle | 81% | settle | one invoice followed end to end |
| 561 | 18700 | 5. Extraction scan | payoff/settle | 82% | settle | one invoice followed end to end |
| 562 | 18733 | 5. Extraction scan | payoff/settle | 82% | settle | one invoice followed end to end |
| 563 | 18767 | 5. Extraction scan | payoff/settle | 83% | settle | one invoice followed end to end |
| 564 | 18800 | 5. Extraction scan | payoff/settle | 84% | settle | one invoice followed end to end |
| 565 | 18833 | 5. Extraction scan | payoff/settle | 84% | settle | one invoice followed end to end |
| 566 | 18867 | 5. Extraction scan | payoff/settle | 85% | settle | one invoice followed end to end |
| 567 | 18900 | 5. Extraction scan | payoff/settle | 85% | settle | one invoice followed end to end |
| 568 | 18933 | 5. Extraction scan | payoff/settle | 86% | settle | one invoice followed end to end |
| 569 | 18967 | 5. Extraction scan | payoff/settle | 87% | settle | one invoice followed end to end |
| 570 | 19000 | 5. Extraction scan | payoff/settle | 87% | settle | one invoice followed end to end |
| 571 | 19033 | 5. Extraction scan | payoff/settle | 88% | settle | one invoice followed end to end |
| 572 | 19067 | 5. Extraction scan | payoff/settle | 88% | settle | one invoice followed end to end |
| 573 | 19100 | 5. Extraction scan | payoff/settle | 89% | settle | one invoice followed end to end |
| 574 | 19133 | 5. Extraction scan | payoff/settle | 90% | settle | one invoice followed end to end |
| 575 | 19167 | 5. Extraction scan | payoff/settle | 90% | settle | one invoice followed end to end |
| 576 | 19200 | 5. Extraction scan | payoff/settle | 91% | settle | one invoice followed end to end |
| 577 | 19233 | 5. Extraction scan | payoff/settle | 92% | settle | one invoice followed end to end |
| 578 | 19267 | 5. Extraction scan | exit/overlap | 92% | exit fast + overlap | one invoice followed end to end |
| 579 | 19300 | 5. Extraction scan | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 580 | 19333 | 5. Extraction scan | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 581 | 19367 | 5. Extraction scan | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 582 | 19400 | 5. Extraction scan | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 583 | 19433 | 5. Extraction scan | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 584 | 19467 | 5. Extraction scan | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 585 | 19500 | 5. Extraction scan | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 586 | 19533 | 5. Extraction scan | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 587 | 19567 | 5. Extraction scan | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 588 | 19600 | 5. Extraction scan | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 589 | 19633 | 5. Extraction scan | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 590 | 19667 | 5. Extraction scan | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 591 | 19700 | 6. Seconds later, draft card | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 592 | 19733 | 6. Seconds later, draft card | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 593 | 19767 | 6. Seconds later, draft card | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 594 | 19800 | 6. Seconds later, draft card | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 595 | 19833 | 6. Seconds later, draft card | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 596 | 19867 | 6. Seconds later, draft card | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 597 | 19900 | 6. Seconds later, draft card | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 598 | 19933 | 6. Seconds later, draft card | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 599 | 19967 | 6. Seconds later, draft card | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 600 | 20000 | 6. Seconds later, draft card | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 601 | 20033 | 6. Seconds later, draft card | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 602 | 20067 | 6. Seconds later, draft card | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 603 | 20100 | 6. Seconds later, draft card | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 604 | 20133 | 6. Seconds later, draft card | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 605 | 20167 | 6. Seconds later, draft card | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 606 | 20200 | 6. Seconds later, draft card | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 607 | 20233 | 6. Seconds later, draft card | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 608 | 20267 | 6. Seconds later, draft card | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 609 | 20300 | 6. Seconds later, draft card | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 610 | 20333 | 6. Seconds later, draft card | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 611 | 20367 | 6. Seconds later, draft card | develop/hold | 18% | drift/hold | one invoice followed end to end |
| 612 | 20400 | 6. Seconds later, draft card | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 613 | 20433 | 6. Seconds later, draft card | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 614 | 20467 | 6. Seconds later, draft card | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 615 | 20500 | 6. Seconds later, draft card | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 616 | 20533 | 6. Seconds later, draft card | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 617 | 20567 | 6. Seconds later, draft card | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 618 | 20600 | 6. Seconds later, draft card | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 619 | 20633 | 6. Seconds later, draft card | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 620 | 20667 | 6. Seconds later, draft card | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 621 | 20700 | 6. Seconds later, draft card | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 622 | 20733 | 6. Seconds later, draft card | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 623 | 20767 | 6. Seconds later, draft card | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 624 | 20800 | 6. Seconds later, draft card | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 625 | 20833 | 6. Seconds later, draft card | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 626 | 20867 | 6. Seconds later, draft card | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 627 | 20900 | 6. Seconds later, draft card | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 628 | 20933 | 6. Seconds later, draft card | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 629 | 20967 | 6. Seconds later, draft card | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 630 | 21000 | 6. Seconds later, draft card | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 631 | 21033 | 6. Seconds later, draft card | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 632 | 21067 | 6. Seconds later, draft card | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 633 | 21100 | 6. Seconds later, draft card | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 634 | 21133 | 6. Seconds later, draft card | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 635 | 21167 | 6. Seconds later, draft card | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 636 | 21200 | 6. Seconds later, draft card | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 637 | 21233 | 6. Seconds later, draft card | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 638 | 21267 | 6. Seconds later, draft card | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 639 | 21300 | 6. Seconds later, draft card | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 640 | 21333 | 6. Seconds later, draft card | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 641 | 21367 | 6. Seconds later, draft card | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 642 | 21400 | 6. Seconds later, draft card | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 643 | 21433 | 6. Seconds later, draft card | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 644 | 21467 | 6. Seconds later, draft card | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 645 | 21500 | 6. Seconds later, draft card | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 646 | 21533 | 6. Seconds later, draft card | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 647 | 21567 | 6. Seconds later, draft card | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 648 | 21600 | 6. Seconds later, draft card | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 649 | 21633 | 6. Seconds later, draft card | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 650 | 21667 | 6. Seconds later, draft card | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 651 | 21700 | 6. Seconds later, draft card | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 652 | 21733 | 6. Seconds later, draft card | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 653 | 21767 | 6. Seconds later, draft card | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 654 | 21800 | 6. Seconds later, draft card | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 655 | 21833 | 6. Seconds later, draft card | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 656 | 21867 | 6. Seconds later, draft card | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 657 | 21900 | 6. Seconds later, draft card | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 658 | 21933 | 6. Seconds later, draft card | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 659 | 21967 | 6. Seconds later, draft card | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 660 | 22000 | 6. Seconds later, draft card | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 661 | 22033 | 6. Seconds later, draft card | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 662 | 22067 | 6. Seconds later, draft card | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 663 | 22100 | 6. Seconds later, draft card | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 664 | 22133 | 6. Seconds later, draft card | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 665 | 22167 | 6. Seconds later, draft card | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 666 | 22200 | 6. Seconds later, draft card | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 667 | 22233 | 6. Seconds later, draft card | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 668 | 22267 | 6. Seconds later, draft card | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 669 | 22300 | 6. Seconds later, draft card | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 670 | 22333 | 6. Seconds later, draft card | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 671 | 22367 | 6. Seconds later, draft card | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 672 | 22400 | 6. Seconds later, draft card | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 673 | 22433 | 6. Seconds later, draft card | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 674 | 22467 | 6. Seconds later, draft card | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 675 | 22500 | 6. Seconds later, draft card | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 676 | 22533 | 6. Seconds later, draft card | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 677 | 22567 | 6. Seconds later, draft card | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 678 | 22600 | 6. Seconds later, draft card | payoff/settle | 78% | settle | one invoice followed end to end |
| 679 | 22633 | 6. Seconds later, draft card | payoff/settle | 79% | settle | one invoice followed end to end |
| 680 | 22667 | 6. Seconds later, draft card | payoff/settle | 80% | settle | one invoice followed end to end |
| 681 | 22700 | 6. Seconds later, draft card | payoff/settle | 81% | settle | one invoice followed end to end |
| 682 | 22733 | 6. Seconds later, draft card | payoff/settle | 82% | settle | one invoice followed end to end |
| 683 | 22767 | 6. Seconds later, draft card | payoff/settle | 83% | settle | one invoice followed end to end |
| 684 | 22800 | 6. Seconds later, draft card | payoff/settle | 84% | settle | one invoice followed end to end |
| 685 | 22833 | 6. Seconds later, draft card | payoff/settle | 85% | settle | one invoice followed end to end |
| 686 | 22867 | 6. Seconds later, draft card | payoff/settle | 86% | settle | one invoice followed end to end |
| 687 | 22900 | 6. Seconds later, draft card | payoff/settle | 86% | settle | one invoice followed end to end |
| 688 | 22933 | 6. Seconds later, draft card | payoff/settle | 87% | settle | one invoice followed end to end |
| 689 | 22967 | 6. Seconds later, draft card | payoff/settle | 88% | settle | one invoice followed end to end |
| 690 | 23000 | 6. Seconds later, draft card | payoff/settle | 89% | settle | one invoice followed end to end |
| 691 | 23033 | 6. Seconds later, draft card | payoff/settle | 90% | settle | one invoice followed end to end |
| 692 | 23067 | 6. Seconds later, draft card | payoff/settle | 91% | settle | one invoice followed end to end |
| 693 | 23100 | 6. Seconds later, draft card | payoff/settle | 92% | settle | one invoice followed end to end |
| 694 | 23133 | 6. Seconds later, draft card | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 695 | 23167 | 6. Seconds later, draft card | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 696 | 23200 | 6. Seconds later, draft card | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 697 | 23233 | 6. Seconds later, draft card | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 698 | 23267 | 6. Seconds later, draft card | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 699 | 23300 | 6. Seconds later, draft card | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 700 | 23333 | 6. Seconds later, draft card | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 701 | 23367 | 6. Seconds later, draft card | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 702 | 23400 | 7. Sparkle wipe to light world | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 703 | 23433 | 7. Sparkle wipe to light world | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 704 | 23467 | 7. Sparkle wipe to light world | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 705 | 23500 | 7. Sparkle wipe to light world | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 706 | 23533 | 7. Sparkle wipe to light world | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 707 | 23567 | 7. Sparkle wipe to light world | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 708 | 23600 | 7. Sparkle wipe to light world | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 709 | 23633 | 7. Sparkle wipe to light world | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 710 | 23667 | 7. Sparkle wipe to light world | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 711 | 23700 | 7. Sparkle wipe to light world | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 712 | 23733 | 7. Sparkle wipe to light world | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 713 | 23767 | 7. Sparkle wipe to light world | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 714 | 23800 | 7. Sparkle wipe to light world | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 715 | 23833 | 7. Sparkle wipe to light world | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 716 | 23867 | 7. Sparkle wipe to light world | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 717 | 23900 | 7. Sparkle wipe to light world | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 718 | 23933 | 7. Sparkle wipe to light world | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 719 | 23967 | 7. Sparkle wipe to light world | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 720 | 24000 | 7. Sparkle wipe to light world | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 721 | 24033 | 7. Sparkle wipe to light world | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 722 | 24067 | 7. Sparkle wipe to light world | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 723 | 24100 | 7. Sparkle wipe to light world | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 724 | 24133 | 7. Sparkle wipe to light world | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 725 | 24167 | 7. Sparkle wipe to light world | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 726 | 24200 | 7. Sparkle wipe to light world | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 727 | 24233 | 7. Sparkle wipe to light world | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 728 | 24267 | 7. Sparkle wipe to light world | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 729 | 24300 | 7. Sparkle wipe to light world | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 730 | 24333 | 7. Sparkle wipe to light world | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 731 | 24367 | 7. Sparkle wipe to light world | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 732 | 24400 | 7. Sparkle wipe to light world | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 733 | 24433 | 7. Sparkle wipe to light world | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 734 | 24467 | 7. Sparkle wipe to light world | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 735 | 24500 | 7. Sparkle wipe to light world | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 736 | 24533 | 7. Sparkle wipe to light world | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 737 | 24567 | 7. Sparkle wipe to light world | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 738 | 24600 | 7. Sparkle wipe to light world | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 739 | 24633 | 7. Sparkle wipe to light world | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 740 | 24667 | 7. Sparkle wipe to light world | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 741 | 24700 | 7. Sparkle wipe to light world | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 742 | 24733 | 7. Sparkle wipe to light world | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 743 | 24767 | 7. Sparkle wipe to light world | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 744 | 24800 | 7. Sparkle wipe to light world | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 745 | 24833 | 7. Sparkle wipe to light world | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 746 | 24867 | 7. Sparkle wipe to light world | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 747 | 24900 | 7. Sparkle wipe to light world | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 748 | 24933 | 7. Sparkle wipe to light world | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 749 | 24967 | 7. Sparkle wipe to light world | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 750 | 25000 | 7. Sparkle wipe to light world | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 751 | 25033 | 7. Sparkle wipe to light world | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 752 | 25067 | 7. Sparkle wipe to light world | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 753 | 25100 | 7. Sparkle wipe to light world | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 754 | 25133 | 7. Sparkle wipe to light world | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 755 | 25167 | 7. Sparkle wipe to light world | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 756 | 25200 | 7. Sparkle wipe to light world | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 757 | 25233 | 7. Sparkle wipe to light world | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 758 | 25267 | 7. Sparkle wipe to light world | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 759 | 25300 | 7. Sparkle wipe to light world | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 760 | 25333 | 7. Sparkle wipe to light world | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 761 | 25367 | 7. Sparkle wipe to light world | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 762 | 25400 | 7. Sparkle wipe to light world | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 763 | 25433 | 7. Sparkle wipe to light world | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 764 | 25467 | 7. Sparkle wipe to light world | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 765 | 25500 | 7. Sparkle wipe to light world | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 766 | 25533 | 7. Sparkle wipe to light world | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 767 | 25567 | 7. Sparkle wipe to light world | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 768 | 25600 | 7. Sparkle wipe to light world | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 769 | 25633 | 7. Sparkle wipe to light world | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 770 | 25667 | 7. Sparkle wipe to light world | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 771 | 25700 | 7. Sparkle wipe to light world | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 772 | 25733 | 7. Sparkle wipe to light world | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 773 | 25767 | 7. Sparkle wipe to light world | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 774 | 25800 | 7. Sparkle wipe to light world | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 775 | 25833 | 7. Sparkle wipe to light world | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 776 | 25867 | 7. Sparkle wipe to light world | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 777 | 25900 | 7. Sparkle wipe to light world | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 778 | 25933 | 7. Sparkle wipe to light world | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 779 | 25967 | 7. Sparkle wipe to light world | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 780 | 26000 | 7. Sparkle wipe to light world | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 781 | 26033 | 7. Sparkle wipe to light world | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 782 | 26067 | 7. Sparkle wipe to light world | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 783 | 26100 | 7. Sparkle wipe to light world | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 784 | 26133 | 7. Sparkle wipe to light world | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 785 | 26167 | 7. Sparkle wipe to light world | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 786 | 26200 | 7. Sparkle wipe to light world | develop/hold | 78% | drift/hold | one invoice followed end to end |
| 787 | 26233 | 7. Sparkle wipe to light world | payoff/settle | 79% | settle | one invoice followed end to end |
| 788 | 26267 | 7. Sparkle wipe to light world | payoff/settle | 80% | settle | one invoice followed end to end |
| 789 | 26300 | 7. Sparkle wipe to light world | payoff/settle | 81% | settle | one invoice followed end to end |
| 790 | 26333 | 7. Sparkle wipe to light world | payoff/settle | 81% | settle | one invoice followed end to end |
| 791 | 26367 | 7. Sparkle wipe to light world | payoff/settle | 82% | settle | one invoice followed end to end |
| 792 | 26400 | 7. Sparkle wipe to light world | payoff/settle | 83% | settle | one invoice followed end to end |
| 793 | 26433 | 7. Sparkle wipe to light world | payoff/settle | 84% | settle | one invoice followed end to end |
| 794 | 26467 | 7. Sparkle wipe to light world | payoff/settle | 85% | settle | one invoice followed end to end |
| 795 | 26500 | 7. Sparkle wipe to light world | payoff/settle | 86% | settle | one invoice followed end to end |
| 796 | 26533 | 7. Sparkle wipe to light world | payoff/settle | 87% | settle | one invoice followed end to end |
| 797 | 26567 | 7. Sparkle wipe to light world | payoff/settle | 88% | settle | one invoice followed end to end |
| 798 | 26600 | 7. Sparkle wipe to light world | payoff/settle | 89% | settle | one invoice followed end to end |
| 799 | 26633 | 7. Sparkle wipe to light world | payoff/settle | 90% | settle | one invoice followed end to end |
| 800 | 26667 | 7. Sparkle wipe to light world | payoff/settle | 91% | settle | one invoice followed end to end |
| 801 | 26700 | 7. Sparkle wipe to light world | payoff/settle | 92% | settle | one invoice followed end to end |
| 802 | 26733 | 7. Sparkle wipe to light world | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 803 | 26767 | 7. Sparkle wipe to light world | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 804 | 26800 | 7. Sparkle wipe to light world | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 805 | 26833 | 7. Sparkle wipe to light world | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 806 | 26867 | 7. Sparkle wipe to light world | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 807 | 26900 | 7. Sparkle wipe to light world | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 808 | 26933 | 7. Sparkle wipe to light world | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 809 | 26967 | 7. Sparkle wipe to light world | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 810 | 27000 | 8. Dashboard tour | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 811 | 27033 | 8. Dashboard tour | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 812 | 27067 | 8. Dashboard tour | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 813 | 27100 | 8. Dashboard tour | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 814 | 27133 | 8. Dashboard tour | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 815 | 27167 | 8. Dashboard tour | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 816 | 27200 | 8. Dashboard tour | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 817 | 27233 | 8. Dashboard tour | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 818 | 27267 | 8. Dashboard tour | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 819 | 27300 | 8. Dashboard tour | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 820 | 27333 | 8. Dashboard tour | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 821 | 27367 | 8. Dashboard tour | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 822 | 27400 | 8. Dashboard tour | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 823 | 27433 | 8. Dashboard tour | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 824 | 27467 | 8. Dashboard tour | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 825 | 27500 | 8. Dashboard tour | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 826 | 27533 | 8. Dashboard tour | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 827 | 27567 | 8. Dashboard tour | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 828 | 27600 | 8. Dashboard tour | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 829 | 27633 | 8. Dashboard tour | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 830 | 27667 | 8. Dashboard tour | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 831 | 27700 | 8. Dashboard tour | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 832 | 27733 | 8. Dashboard tour | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 833 | 27767 | 8. Dashboard tour | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 834 | 27800 | 8. Dashboard tour | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 835 | 27833 | 8. Dashboard tour | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 836 | 27867 | 8. Dashboard tour | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 837 | 27900 | 8. Dashboard tour | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 838 | 27933 | 8. Dashboard tour | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 839 | 27967 | 8. Dashboard tour | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 840 | 28000 | 8. Dashboard tour | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 841 | 28033 | 8. Dashboard tour | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 842 | 28067 | 8. Dashboard tour | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 843 | 28100 | 8. Dashboard tour | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 844 | 28133 | 8. Dashboard tour | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 845 | 28167 | 8. Dashboard tour | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 846 | 28200 | 8. Dashboard tour | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 847 | 28233 | 8. Dashboard tour | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 848 | 28267 | 8. Dashboard tour | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 849 | 28300 | 8. Dashboard tour | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 850 | 28333 | 8. Dashboard tour | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 851 | 28367 | 8. Dashboard tour | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 852 | 28400 | 8. Dashboard tour | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 853 | 28433 | 8. Dashboard tour | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 854 | 28467 | 8. Dashboard tour | develop/hold | 18% | drift/hold | one invoice followed end to end |
| 855 | 28500 | 8. Dashboard tour | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 856 | 28533 | 8. Dashboard tour | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 857 | 28567 | 8. Dashboard tour | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 858 | 28600 | 8. Dashboard tour | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 859 | 28633 | 8. Dashboard tour | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 860 | 28667 | 8. Dashboard tour | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 861 | 28700 | 8. Dashboard tour | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 862 | 28733 | 8. Dashboard tour | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 863 | 28767 | 8. Dashboard tour | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 864 | 28800 | 8. Dashboard tour | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 865 | 28833 | 8. Dashboard tour | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 866 | 28867 | 8. Dashboard tour | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 867 | 28900 | 8. Dashboard tour | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 868 | 28933 | 8. Dashboard tour | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 869 | 28967 | 8. Dashboard tour | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 870 | 29000 | 8. Dashboard tour | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 871 | 29033 | 8. Dashboard tour | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 872 | 29067 | 8. Dashboard tour | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 873 | 29100 | 8. Dashboard tour | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 874 | 29133 | 8. Dashboard tour | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 875 | 29167 | 8. Dashboard tour | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 876 | 29200 | 8. Dashboard tour | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 877 | 29233 | 8. Dashboard tour | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 878 | 29267 | 8. Dashboard tour | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 879 | 29300 | 8. Dashboard tour | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 880 | 29333 | 8. Dashboard tour | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 881 | 29367 | 8. Dashboard tour | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 882 | 29400 | 8. Dashboard tour | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 883 | 29433 | 8. Dashboard tour | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 884 | 29467 | 8. Dashboard tour | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 885 | 29500 | 8. Dashboard tour | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 886 | 29533 | 8. Dashboard tour | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 887 | 29567 | 8. Dashboard tour | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 888 | 29600 | 8. Dashboard tour | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 889 | 29633 | 8. Dashboard tour | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 890 | 29667 | 8. Dashboard tour | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 891 | 29700 | 8. Dashboard tour | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 892 | 29733 | 8. Dashboard tour | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 893 | 29767 | 8. Dashboard tour | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 894 | 29800 | 8. Dashboard tour | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 895 | 29833 | 8. Dashboard tour | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 896 | 29867 | 8. Dashboard tour | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 897 | 29900 | 8. Dashboard tour | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 898 | 29933 | 8. Dashboard tour | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 899 | 29967 | 8. Dashboard tour | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 900 | 30000 | 8. Dashboard tour | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 901 | 30033 | 8. Dashboard tour | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 902 | 30067 | 8. Dashboard tour | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 903 | 30100 | 8. Dashboard tour | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 904 | 30133 | 8. Dashboard tour | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 905 | 30167 | 8. Dashboard tour | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 906 | 30200 | 8. Dashboard tour | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 907 | 30233 | 8. Dashboard tour | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 908 | 30267 | 8. Dashboard tour | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 909 | 30300 | 8. Dashboard tour | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 910 | 30333 | 8. Dashboard tour | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 911 | 30367 | 8. Dashboard tour | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 912 | 30400 | 8. Dashboard tour | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 913 | 30433 | 8. Dashboard tour | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 914 | 30467 | 8. Dashboard tour | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 915 | 30500 | 8. Dashboard tour | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 916 | 30533 | 8. Dashboard tour | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 917 | 30567 | 8. Dashboard tour | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 918 | 30600 | 8. Dashboard tour | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 919 | 30633 | 8. Dashboard tour | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 920 | 30667 | 8. Dashboard tour | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 921 | 30700 | 8. Dashboard tour | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 922 | 30733 | 8. Dashboard tour | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 923 | 30767 | 8. Dashboard tour | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 924 | 30800 | 8. Dashboard tour | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 925 | 30833 | 8. Dashboard tour | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 926 | 30867 | 8. Dashboard tour | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 927 | 30900 | 8. Dashboard tour | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 928 | 30933 | 8. Dashboard tour | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 929 | 30967 | 8. Dashboard tour | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 930 | 31000 | 8. Dashboard tour | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 931 | 31033 | 8. Dashboard tour | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 932 | 31067 | 8. Dashboard tour | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 933 | 31100 | 8. Dashboard tour | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 934 | 31133 | 8. Dashboard tour | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 935 | 31167 | 8. Dashboard tour | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 936 | 31200 | 8. Dashboard tour | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 937 | 31233 | 8. Dashboard tour | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 938 | 31267 | 8. Dashboard tour | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 939 | 31300 | 8. Dashboard tour | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 940 | 31333 | 8. Dashboard tour | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 941 | 31367 | 8. Dashboard tour | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 942 | 31400 | 8. Dashboard tour | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 943 | 31433 | 8. Dashboard tour | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 944 | 31467 | 8. Dashboard tour | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 945 | 31500 | 8. Dashboard tour | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 946 | 31533 | 8. Dashboard tour | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 947 | 31567 | 8. Dashboard tour | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 948 | 31600 | 8. Dashboard tour | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 949 | 31633 | 8. Dashboard tour | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 950 | 31667 | 8. Dashboard tour | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 951 | 31700 | 8. Dashboard tour | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 952 | 31733 | 8. Dashboard tour | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 953 | 31767 | 8. Dashboard tour | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 954 | 31800 | 8. Dashboard tour | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 955 | 31833 | 8. Dashboard tour | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 956 | 31867 | 8. Dashboard tour | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 957 | 31900 | 8. Dashboard tour | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 958 | 31933 | 8. Dashboard tour | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 959 | 31967 | 8. Dashboard tour | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 960 | 32000 | 8. Dashboard tour | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 961 | 32033 | 8. Dashboard tour | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 962 | 32067 | 8. Dashboard tour | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 963 | 32100 | 8. Dashboard tour | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 964 | 32133 | 8. Dashboard tour | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 965 | 32167 | 8. Dashboard tour | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 966 | 32200 | 8. Dashboard tour | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 967 | 32233 | 8. Dashboard tour | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 968 | 32267 | 8. Dashboard tour | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 969 | 32300 | 8. Dashboard tour | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 970 | 32333 | 8. Dashboard tour | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 971 | 32367 | 8. Dashboard tour | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 972 | 32400 | 8. Dashboard tour | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 973 | 32433 | 8. Dashboard tour | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 974 | 32467 | 8. Dashboard tour | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 975 | 32500 | 8. Dashboard tour | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 976 | 32533 | 8. Dashboard tour | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 977 | 32567 | 8. Dashboard tour | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 978 | 32600 | 8. Dashboard tour | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 979 | 32633 | 8. Dashboard tour | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 980 | 32667 | 8. Dashboard tour | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 981 | 32700 | 8. Dashboard tour | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 982 | 32733 | 8. Dashboard tour | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 983 | 32767 | 8. Dashboard tour | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 984 | 32800 | 8. Dashboard tour | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 985 | 32833 | 8. Dashboard tour | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 986 | 32867 | 8. Dashboard tour | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 987 | 32900 | 8. Dashboard tour | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 988 | 32933 | 8. Dashboard tour | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 989 | 32967 | 8. Dashboard tour | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 990 | 33000 | 8. Dashboard tour | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 991 | 33033 | 8. Dashboard tour | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 992 | 33067 | 8. Dashboard tour | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 993 | 33100 | 8. Dashboard tour | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 994 | 33133 | 8. Dashboard tour | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 995 | 33167 | 8. Dashboard tour | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 996 | 33200 | 8. Dashboard tour | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 997 | 33233 | 8. Dashboard tour | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 998 | 33267 | 8. Dashboard tour | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 999 | 33300 | 8. Dashboard tour | develop/hold | 78% | drift/hold | one invoice followed end to end |
| 1000 | 33333 | 8. Dashboard tour | payoff/settle | 78% | settle | one invoice followed end to end |
| 1001 | 33367 | 8. Dashboard tour | payoff/settle | 79% | settle | one invoice followed end to end |
| 1002 | 33400 | 8. Dashboard tour | payoff/settle | 79% | settle | one invoice followed end to end |
| 1003 | 33433 | 8. Dashboard tour | payoff/settle | 79% | settle | one invoice followed end to end |
| 1004 | 33467 | 8. Dashboard tour | payoff/settle | 80% | settle | one invoice followed end to end |
| 1005 | 33500 | 8. Dashboard tour | payoff/settle | 80% | settle | one invoice followed end to end |
| 1006 | 33533 | 8. Dashboard tour | payoff/settle | 81% | settle | one invoice followed end to end |
| 1007 | 33567 | 8. Dashboard tour | payoff/settle | 81% | settle | one invoice followed end to end |
| 1008 | 33600 | 8. Dashboard tour | payoff/settle | 81% | settle | one invoice followed end to end |
| 1009 | 33633 | 8. Dashboard tour | payoff/settle | 82% | settle | one invoice followed end to end |
| 1010 | 33667 | 8. Dashboard tour | payoff/settle | 82% | settle | one invoice followed end to end |
| 1011 | 33700 | 8. Dashboard tour | payoff/settle | 83% | settle | one invoice followed end to end |
| 1012 | 33733 | 8. Dashboard tour | payoff/settle | 83% | settle | one invoice followed end to end |
| 1013 | 33767 | 8. Dashboard tour | payoff/settle | 84% | settle | one invoice followed end to end |
| 1014 | 33800 | 8. Dashboard tour | payoff/settle | 84% | settle | one invoice followed end to end |
| 1015 | 33833 | 8. Dashboard tour | payoff/settle | 84% | settle | one invoice followed end to end |
| 1016 | 33867 | 8. Dashboard tour | payoff/settle | 85% | settle | one invoice followed end to end |
| 1017 | 33900 | 8. Dashboard tour | payoff/settle | 85% | settle | one invoice followed end to end |
| 1018 | 33933 | 8. Dashboard tour | payoff/settle | 86% | settle | one invoice followed end to end |
| 1019 | 33967 | 8. Dashboard tour | payoff/settle | 86% | settle | one invoice followed end to end |
| 1020 | 34000 | 8. Dashboard tour | payoff/settle | 86% | settle | one invoice followed end to end |
| 1021 | 34033 | 8. Dashboard tour | payoff/settle | 87% | settle | one invoice followed end to end |
| 1022 | 34067 | 8. Dashboard tour | payoff/settle | 87% | settle | one invoice followed end to end |
| 1023 | 34100 | 8. Dashboard tour | payoff/settle | 88% | settle | one invoice followed end to end |
| 1024 | 34133 | 8. Dashboard tour | payoff/settle | 88% | settle | one invoice followed end to end |
| 1025 | 34167 | 8. Dashboard tour | payoff/settle | 88% | settle | one invoice followed end to end |
| 1026 | 34200 | 8. Dashboard tour | payoff/settle | 89% | settle | one invoice followed end to end |
| 1027 | 34233 | 8. Dashboard tour | payoff/settle | 89% | settle | one invoice followed end to end |
| 1028 | 34267 | 8. Dashboard tour | payoff/settle | 90% | settle | one invoice followed end to end |
| 1029 | 34300 | 8. Dashboard tour | payoff/settle | 90% | settle | one invoice followed end to end |
| 1030 | 34333 | 8. Dashboard tour | payoff/settle | 91% | settle | one invoice followed end to end |
| 1031 | 34367 | 8. Dashboard tour | payoff/settle | 91% | settle | one invoice followed end to end |
| 1032 | 34400 | 8. Dashboard tour | payoff/settle | 91% | settle | one invoice followed end to end |
| 1033 | 34433 | 8. Dashboard tour | payoff/settle | 92% | settle | one invoice followed end to end |
| 1034 | 34467 | 8. Dashboard tour | exit/overlap | 92% | exit fast + overlap | one invoice followed end to end |
| 1035 | 34500 | 8. Dashboard tour | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 1036 | 34533 | 8. Dashboard tour | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 1037 | 34567 | 8. Dashboard tour | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 1038 | 34600 | 8. Dashboard tour | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 1039 | 34633 | 8. Dashboard tour | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 1040 | 34667 | 8. Dashboard tour | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1041 | 34700 | 8. Dashboard tour | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1042 | 34733 | 8. Dashboard tour | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1043 | 34767 | 8. Dashboard tour | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 1044 | 34800 | 8. Dashboard tour | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 1045 | 34833 | 8. Dashboard tour | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 1046 | 34867 | 8. Dashboard tour | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 1047 | 34900 | 8. Dashboard tour | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 1048 | 34933 | 8. Dashboard tour | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 1049 | 34967 | 8. Dashboard tour | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 1050 | 35000 | 8. Dashboard tour | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 1051 | 35033 | 8. Dashboard tour | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 1052 | 35067 | 8. Dashboard tour | exit/overlap | 100% | exit fast + overlap | one invoice followed end to end |
| 1053 | 35100 | 9. Approvers + pill morph to check | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 1054 | 35133 | 9. Approvers + pill morph to check | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 1055 | 35167 | 9. Approvers + pill morph to check | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 1056 | 35200 | 9. Approvers + pill morph to check | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 1057 | 35233 | 9. Approvers + pill morph to check | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 1058 | 35267 | 9. Approvers + pill morph to check | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 1059 | 35300 | 9. Approvers + pill morph to check | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 1060 | 35333 | 9. Approvers + pill morph to check | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 1061 | 35367 | 9. Approvers + pill morph to check | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 1062 | 35400 | 9. Approvers + pill morph to check | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 1063 | 35433 | 9. Approvers + pill morph to check | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 1064 | 35467 | 9. Approvers + pill morph to check | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 1065 | 35500 | 9. Approvers + pill morph to check | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 1066 | 35533 | 9. Approvers + pill morph to check | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 1067 | 35567 | 9. Approvers + pill morph to check | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 1068 | 35600 | 9. Approvers + pill morph to check | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 1069 | 35633 | 9. Approvers + pill morph to check | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 1070 | 35667 | 9. Approvers + pill morph to check | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 1071 | 35700 | 9. Approvers + pill morph to check | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 1072 | 35733 | 9. Approvers + pill morph to check | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 1073 | 35767 | 9. Approvers + pill morph to check | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 1074 | 35800 | 9. Approvers + pill morph to check | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 1075 | 35833 | 9. Approvers + pill morph to check | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 1076 | 35867 | 9. Approvers + pill morph to check | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 1077 | 35900 | 9. Approvers + pill morph to check | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 1078 | 35933 | 9. Approvers + pill morph to check | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 1079 | 35967 | 9. Approvers + pill morph to check | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 1080 | 36000 | 9. Approvers + pill morph to check | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 1081 | 36033 | 9. Approvers + pill morph to check | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 1082 | 36067 | 9. Approvers + pill morph to check | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 1083 | 36100 | 9. Approvers + pill morph to check | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 1084 | 36133 | 9. Approvers + pill morph to check | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 1085 | 36167 | 9. Approvers + pill morph to check | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 1086 | 36200 | 9. Approvers + pill morph to check | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 1087 | 36233 | 9. Approvers + pill morph to check | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 1088 | 36267 | 9. Approvers + pill morph to check | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 1089 | 36300 | 9. Approvers + pill morph to check | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 1090 | 36333 | 9. Approvers + pill morph to check | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 1091 | 36367 | 9. Approvers + pill morph to check | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 1092 | 36400 | 9. Approvers + pill morph to check | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 1093 | 36433 | 9. Approvers + pill morph to check | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 1094 | 36467 | 9. Approvers + pill morph to check | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 1095 | 36500 | 9. Approvers + pill morph to check | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 1096 | 36533 | 9. Approvers + pill morph to check | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 1097 | 36567 | 9. Approvers + pill morph to check | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 1098 | 36600 | 9. Approvers + pill morph to check | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 1099 | 36633 | 9. Approvers + pill morph to check | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 1100 | 36667 | 9. Approvers + pill morph to check | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 1101 | 36700 | 9. Approvers + pill morph to check | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 1102 | 36733 | 9. Approvers + pill morph to check | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 1103 | 36767 | 9. Approvers + pill morph to check | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 1104 | 36800 | 9. Approvers + pill morph to check | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 1105 | 36833 | 9. Approvers + pill morph to check | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 1106 | 36867 | 9. Approvers + pill morph to check | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 1107 | 36900 | 9. Approvers + pill morph to check | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 1108 | 36933 | 9. Approvers + pill morph to check | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 1109 | 36967 | 9. Approvers + pill morph to check | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 1110 | 37000 | 9. Approvers + pill morph to check | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 1111 | 37033 | 9. Approvers + pill morph to check | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 1112 | 37067 | 9. Approvers + pill morph to check | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 1113 | 37100 | 9. Approvers + pill morph to check | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 1114 | 37133 | 9. Approvers + pill morph to check | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 1115 | 37167 | 9. Approvers + pill morph to check | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 1116 | 37200 | 9. Approvers + pill morph to check | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 1117 | 37233 | 9. Approvers + pill morph to check | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 1118 | 37267 | 9. Approvers + pill morph to check | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 1119 | 37300 | 9. Approvers + pill morph to check | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 1120 | 37333 | 9. Approvers + pill morph to check | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 1121 | 37367 | 9. Approvers + pill morph to check | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 1122 | 37400 | 9. Approvers + pill morph to check | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 1123 | 37433 | 9. Approvers + pill morph to check | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 1124 | 37467 | 9. Approvers + pill morph to check | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 1125 | 37500 | 9. Approvers + pill morph to check | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 1126 | 37533 | 9. Approvers + pill morph to check | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 1127 | 37567 | 9. Approvers + pill morph to check | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 1128 | 37600 | 9. Approvers + pill morph to check | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 1129 | 37633 | 9. Approvers + pill morph to check | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 1130 | 37667 | 9. Approvers + pill morph to check | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 1131 | 37700 | 9. Approvers + pill morph to check | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 1132 | 37733 | 9. Approvers + pill morph to check | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 1133 | 37767 | 9. Approvers + pill morph to check | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 1134 | 37800 | 9. Approvers + pill morph to check | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 1135 | 37833 | 9. Approvers + pill morph to check | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 1136 | 37867 | 9. Approvers + pill morph to check | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 1137 | 37900 | 9. Approvers + pill morph to check | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 1138 | 37933 | 9. Approvers + pill morph to check | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 1139 | 37967 | 9. Approvers + pill morph to check | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 1140 | 38000 | 9. Approvers + pill morph to check | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 1141 | 38033 | 9. Approvers + pill morph to check | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 1142 | 38067 | 9. Approvers + pill morph to check | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 1143 | 38100 | 9. Approvers + pill morph to check | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 1144 | 38133 | 9. Approvers + pill morph to check | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 1145 | 38167 | 9. Approvers + pill morph to check | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 1146 | 38200 | 9. Approvers + pill morph to check | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 1147 | 38233 | 9. Approvers + pill morph to check | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 1148 | 38267 | 9. Approvers + pill morph to check | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 1149 | 38300 | 9. Approvers + pill morph to check | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 1150 | 38333 | 9. Approvers + pill morph to check | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 1151 | 38367 | 9. Approvers + pill morph to check | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 1152 | 38400 | 9. Approvers + pill morph to check | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 1153 | 38433 | 9. Approvers + pill morph to check | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 1154 | 38467 | 9. Approvers + pill morph to check | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 1155 | 38500 | 9. Approvers + pill morph to check | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 1156 | 38533 | 9. Approvers + pill morph to check | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 1157 | 38567 | 9. Approvers + pill morph to check | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 1158 | 38600 | 9. Approvers + pill morph to check | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 1159 | 38633 | 9. Approvers + pill morph to check | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 1160 | 38667 | 9. Approvers + pill morph to check | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 1161 | 38700 | 9. Approvers + pill morph to check | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 1162 | 38733 | 9. Approvers + pill morph to check | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 1163 | 38767 | 9. Approvers + pill morph to check | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 1164 | 38800 | 9. Approvers + pill morph to check | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 1165 | 38833 | 9. Approvers + pill morph to check | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 1166 | 38867 | 9. Approvers + pill morph to check | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 1167 | 38900 | 9. Approvers + pill morph to check | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 1168 | 38933 | 9. Approvers + pill morph to check | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 1169 | 38967 | 9. Approvers + pill morph to check | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 1170 | 39000 | 9. Approvers + pill morph to check | develop/hold | 78% | drift/hold | one invoice followed end to end |
| 1171 | 39033 | 9. Approvers + pill morph to check | payoff/settle | 79% | settle | one invoice followed end to end |
| 1172 | 39067 | 9. Approvers + pill morph to check | payoff/settle | 79% | settle | one invoice followed end to end |
| 1173 | 39100 | 9. Approvers + pill morph to check | payoff/settle | 80% | settle | one invoice followed end to end |
| 1174 | 39133 | 9. Approvers + pill morph to check | payoff/settle | 81% | settle | one invoice followed end to end |
| 1175 | 39167 | 9. Approvers + pill morph to check | payoff/settle | 81% | settle | one invoice followed end to end |
| 1176 | 39200 | 9. Approvers + pill morph to check | payoff/settle | 82% | settle | one invoice followed end to end |
| 1177 | 39233 | 9. Approvers + pill morph to check | payoff/settle | 83% | settle | one invoice followed end to end |
| 1178 | 39267 | 9. Approvers + pill morph to check | payoff/settle | 83% | settle | one invoice followed end to end |
| 1179 | 39300 | 9. Approvers + pill morph to check | payoff/settle | 84% | settle | one invoice followed end to end |
| 1180 | 39333 | 9. Approvers + pill morph to check | payoff/settle | 85% | settle | one invoice followed end to end |
| 1181 | 39367 | 9. Approvers + pill morph to check | payoff/settle | 85% | settle | one invoice followed end to end |
| 1182 | 39400 | 9. Approvers + pill morph to check | payoff/settle | 86% | settle | one invoice followed end to end |
| 1183 | 39433 | 9. Approvers + pill morph to check | payoff/settle | 87% | settle | one invoice followed end to end |
| 1184 | 39467 | 9. Approvers + pill morph to check | payoff/settle | 87% | settle | one invoice followed end to end |
| 1185 | 39500 | 9. Approvers + pill morph to check | payoff/settle | 88% | settle | one invoice followed end to end |
| 1186 | 39533 | 9. Approvers + pill morph to check | payoff/settle | 89% | settle | one invoice followed end to end |
| 1187 | 39567 | 9. Approvers + pill morph to check | payoff/settle | 89% | settle | one invoice followed end to end |
| 1188 | 39600 | 9. Approvers + pill morph to check | payoff/settle | 90% | settle | one invoice followed end to end |
| 1189 | 39633 | 9. Approvers + pill morph to check | payoff/settle | 91% | settle | one invoice followed end to end |
| 1190 | 39667 | 9. Approvers + pill morph to check | payoff/settle | 91% | settle | one invoice followed end to end |
| 1191 | 39700 | 9. Approvers + pill morph to check | exit/overlap | 92% | exit fast + overlap | one invoice followed end to end |
| 1192 | 39733 | 9. Approvers + pill morph to check | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 1193 | 39767 | 9. Approvers + pill morph to check | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 1194 | 39800 | 9. Approvers + pill morph to check | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 1195 | 39833 | 9. Approvers + pill morph to check | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1196 | 39867 | 9. Approvers + pill morph to check | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1197 | 39900 | 9. Approvers + pill morph to check | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 1198 | 39933 | 9. Approvers + pill morph to check | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 1199 | 39967 | 9. Approvers + pill morph to check | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 1200 | 40000 | 9. Approvers + pill morph to check | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 1201 | 40033 | 9. Approvers + pill morph to check | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 1202 | 40067 | 9. Approvers + pill morph to check | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 1203 | 40100 | 10. Benefit lines + lockup | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 1204 | 40133 | 10. Benefit lines + lockup | entrance | 0% | spike (ease-out) | one invoice followed end to end |
| 1205 | 40167 | 10. Benefit lines + lockup | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 1206 | 40200 | 10. Benefit lines + lockup | entrance | 1% | spike (ease-out) | one invoice followed end to end |
| 1207 | 40233 | 10. Benefit lines + lockup | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 1208 | 40267 | 10. Benefit lines + lockup | entrance | 2% | spike (ease-out) | one invoice followed end to end |
| 1209 | 40300 | 10. Benefit lines + lockup | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 1210 | 40333 | 10. Benefit lines + lockup | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 1211 | 40367 | 10. Benefit lines + lockup | entrance | 3% | spike (ease-out) | one invoice followed end to end |
| 1212 | 40400 | 10. Benefit lines + lockup | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 1213 | 40433 | 10. Benefit lines + lockup | entrance | 4% | spike (ease-out) | one invoice followed end to end |
| 1214 | 40467 | 10. Benefit lines + lockup | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 1215 | 40500 | 10. Benefit lines + lockup | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 1216 | 40533 | 10. Benefit lines + lockup | entrance | 5% | spike (ease-out) | one invoice followed end to end |
| 1217 | 40567 | 10. Benefit lines + lockup | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 1218 | 40600 | 10. Benefit lines + lockup | entrance | 6% | spike (ease-out) | one invoice followed end to end |
| 1219 | 40633 | 10. Benefit lines + lockup | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 1220 | 40667 | 10. Benefit lines + lockup | entrance | 7% | spike (ease-out) | one invoice followed end to end |
| 1221 | 40700 | 10. Benefit lines + lockup | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 1222 | 40733 | 10. Benefit lines + lockup | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 1223 | 40767 | 10. Benefit lines + lockup | entrance | 8% | spike (ease-out) | one invoice followed end to end |
| 1224 | 40800 | 10. Benefit lines + lockup | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 1225 | 40833 | 10. Benefit lines + lockup | entrance | 9% | spike (ease-out) | one invoice followed end to end |
| 1226 | 40867 | 10. Benefit lines + lockup | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 1227 | 40900 | 10. Benefit lines + lockup | entrance | 10% | spike (ease-out) | one invoice followed end to end |
| 1228 | 40933 | 10. Benefit lines + lockup | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 1229 | 40967 | 10. Benefit lines + lockup | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 1230 | 41000 | 10. Benefit lines + lockup | entrance | 11% | spike (ease-out) | one invoice followed end to end |
| 1231 | 41033 | 10. Benefit lines + lockup | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 1232 | 41067 | 10. Benefit lines + lockup | entrance | 12% | spike (ease-out) | one invoice followed end to end |
| 1233 | 41100 | 10. Benefit lines + lockup | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 1234 | 41133 | 10. Benefit lines + lockup | entrance | 13% | spike (ease-out) | one invoice followed end to end |
| 1235 | 41167 | 10. Benefit lines + lockup | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 1236 | 41200 | 10. Benefit lines + lockup | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 1237 | 41233 | 10. Benefit lines + lockup | entrance | 14% | spike (ease-out) | one invoice followed end to end |
| 1238 | 41267 | 10. Benefit lines + lockup | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 1239 | 41300 | 10. Benefit lines + lockup | entrance | 15% | spike (ease-out) | one invoice followed end to end |
| 1240 | 41333 | 10. Benefit lines + lockup | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 1241 | 41367 | 10. Benefit lines + lockup | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 1242 | 41400 | 10. Benefit lines + lockup | entrance | 16% | spike (ease-out) | one invoice followed end to end |
| 1243 | 41433 | 10. Benefit lines + lockup | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 1244 | 41467 | 10. Benefit lines + lockup | entrance | 17% | spike (ease-out) | one invoice followed end to end |
| 1245 | 41500 | 10. Benefit lines + lockup | entrance | 18% | spike (ease-out) | one invoice followed end to end |
| 1246 | 41533 | 10. Benefit lines + lockup | develop/hold | 18% | drift/hold | one invoice followed end to end |
| 1247 | 41567 | 10. Benefit lines + lockup | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 1248 | 41600 | 10. Benefit lines + lockup | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 1249 | 41633 | 10. Benefit lines + lockup | develop/hold | 19% | drift/hold | one invoice followed end to end |
| 1250 | 41667 | 10. Benefit lines + lockup | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 1251 | 41700 | 10. Benefit lines + lockup | develop/hold | 20% | drift/hold | one invoice followed end to end |
| 1252 | 41733 | 10. Benefit lines + lockup | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 1253 | 41767 | 10. Benefit lines + lockup | develop/hold | 21% | drift/hold | one invoice followed end to end |
| 1254 | 41800 | 10. Benefit lines + lockup | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 1255 | 41833 | 10. Benefit lines + lockup | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 1256 | 41867 | 10. Benefit lines + lockup | develop/hold | 22% | drift/hold | one invoice followed end to end |
| 1257 | 41900 | 10. Benefit lines + lockup | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 1258 | 41933 | 10. Benefit lines + lockup | develop/hold | 23% | drift/hold | one invoice followed end to end |
| 1259 | 41967 | 10. Benefit lines + lockup | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 1260 | 42000 | 10. Benefit lines + lockup | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 1261 | 42033 | 10. Benefit lines + lockup | develop/hold | 24% | drift/hold | one invoice followed end to end |
| 1262 | 42067 | 10. Benefit lines + lockup | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 1263 | 42100 | 10. Benefit lines + lockup | develop/hold | 25% | drift/hold | one invoice followed end to end |
| 1264 | 42133 | 10. Benefit lines + lockup | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 1265 | 42167 | 10. Benefit lines + lockup | develop/hold | 26% | drift/hold | one invoice followed end to end |
| 1266 | 42200 | 10. Benefit lines + lockup | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 1267 | 42233 | 10. Benefit lines + lockup | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 1268 | 42267 | 10. Benefit lines + lockup | develop/hold | 27% | drift/hold | one invoice followed end to end |
| 1269 | 42300 | 10. Benefit lines + lockup | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 1270 | 42333 | 10. Benefit lines + lockup | develop/hold | 28% | drift/hold | one invoice followed end to end |
| 1271 | 42367 | 10. Benefit lines + lockup | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 1272 | 42400 | 10. Benefit lines + lockup | develop/hold | 29% | drift/hold | one invoice followed end to end |
| 1273 | 42433 | 10. Benefit lines + lockup | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 1274 | 42467 | 10. Benefit lines + lockup | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 1275 | 42500 | 10. Benefit lines + lockup | develop/hold | 30% | drift/hold | one invoice followed end to end |
| 1276 | 42533 | 10. Benefit lines + lockup | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 1277 | 42567 | 10. Benefit lines + lockup | develop/hold | 31% | drift/hold | one invoice followed end to end |
| 1278 | 42600 | 10. Benefit lines + lockup | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 1279 | 42633 | 10. Benefit lines + lockup | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 1280 | 42667 | 10. Benefit lines + lockup | develop/hold | 32% | drift/hold | one invoice followed end to end |
| 1281 | 42700 | 10. Benefit lines + lockup | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 1282 | 42733 | 10. Benefit lines + lockup | develop/hold | 33% | drift/hold | one invoice followed end to end |
| 1283 | 42767 | 10. Benefit lines + lockup | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 1284 | 42800 | 10. Benefit lines + lockup | develop/hold | 34% | drift/hold | one invoice followed end to end |
| 1285 | 42833 | 10. Benefit lines + lockup | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 1286 | 42867 | 10. Benefit lines + lockup | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 1287 | 42900 | 10. Benefit lines + lockup | develop/hold | 35% | drift/hold | one invoice followed end to end |
| 1288 | 42933 | 10. Benefit lines + lockup | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 1289 | 42967 | 10. Benefit lines + lockup | develop/hold | 36% | drift/hold | one invoice followed end to end |
| 1290 | 43000 | 10. Benefit lines + lockup | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 1291 | 43033 | 10. Benefit lines + lockup | develop/hold | 37% | drift/hold | one invoice followed end to end |
| 1292 | 43067 | 10. Benefit lines + lockup | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 1293 | 43100 | 10. Benefit lines + lockup | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 1294 | 43133 | 10. Benefit lines + lockup | develop/hold | 38% | drift/hold | one invoice followed end to end |
| 1295 | 43167 | 10. Benefit lines + lockup | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 1296 | 43200 | 10. Benefit lines + lockup | develop/hold | 39% | drift/hold | one invoice followed end to end |
| 1297 | 43233 | 10. Benefit lines + lockup | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 1298 | 43267 | 10. Benefit lines + lockup | develop/hold | 40% | drift/hold | one invoice followed end to end |
| 1299 | 43300 | 10. Benefit lines + lockup | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 1300 | 43333 | 10. Benefit lines + lockup | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 1301 | 43367 | 10. Benefit lines + lockup | develop/hold | 41% | drift/hold | one invoice followed end to end |
| 1302 | 43400 | 10. Benefit lines + lockup | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 1303 | 43433 | 10. Benefit lines + lockup | develop/hold | 42% | drift/hold | one invoice followed end to end |
| 1304 | 43467 | 10. Benefit lines + lockup | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 1305 | 43500 | 10. Benefit lines + lockup | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 1306 | 43533 | 10. Benefit lines + lockup | develop/hold | 43% | drift/hold | one invoice followed end to end |
| 1307 | 43567 | 10. Benefit lines + lockup | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 1308 | 43600 | 10. Benefit lines + lockup | develop/hold | 44% | drift/hold | one invoice followed end to end |
| 1309 | 43633 | 10. Benefit lines + lockup | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 1310 | 43667 | 10. Benefit lines + lockup | develop/hold | 45% | drift/hold | one invoice followed end to end |
| 1311 | 43700 | 10. Benefit lines + lockup | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 1312 | 43733 | 10. Benefit lines + lockup | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 1313 | 43767 | 10. Benefit lines + lockup | develop/hold | 46% | drift/hold | one invoice followed end to end |
| 1314 | 43800 | 10. Benefit lines + lockup | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 1315 | 43833 | 10. Benefit lines + lockup | develop/hold | 47% | drift/hold | one invoice followed end to end |
| 1316 | 43867 | 10. Benefit lines + lockup | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 1317 | 43900 | 10. Benefit lines + lockup | develop/hold | 48% | drift/hold | one invoice followed end to end |
| 1318 | 43933 | 10. Benefit lines + lockup | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 1319 | 43967 | 10. Benefit lines + lockup | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 1320 | 44000 | 10. Benefit lines + lockup | develop/hold | 49% | drift/hold | one invoice followed end to end |
| 1321 | 44033 | 10. Benefit lines + lockup | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 1322 | 44067 | 10. Benefit lines + lockup | develop/hold | 50% | drift/hold | one invoice followed end to end |
| 1323 | 44100 | 10. Benefit lines + lockup | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 1324 | 44133 | 10. Benefit lines + lockup | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 1325 | 44167 | 10. Benefit lines + lockup | develop/hold | 51% | drift/hold | one invoice followed end to end |
| 1326 | 44200 | 10. Benefit lines + lockup | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 1327 | 44233 | 10. Benefit lines + lockup | develop/hold | 52% | drift/hold | one invoice followed end to end |
| 1328 | 44267 | 10. Benefit lines + lockup | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 1329 | 44300 | 10. Benefit lines + lockup | develop/hold | 53% | drift/hold | one invoice followed end to end |
| 1330 | 44333 | 10. Benefit lines + lockup | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 1331 | 44367 | 10. Benefit lines + lockup | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 1332 | 44400 | 10. Benefit lines + lockup | develop/hold | 54% | drift/hold | one invoice followed end to end |
| 1333 | 44433 | 10. Benefit lines + lockup | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 1334 | 44467 | 10. Benefit lines + lockup | develop/hold | 55% | drift/hold | one invoice followed end to end |
| 1335 | 44500 | 10. Benefit lines + lockup | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 1336 | 44533 | 10. Benefit lines + lockup | develop/hold | 56% | drift/hold | one invoice followed end to end |
| 1337 | 44567 | 10. Benefit lines + lockup | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 1338 | 44600 | 10. Benefit lines + lockup | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 1339 | 44633 | 10. Benefit lines + lockup | develop/hold | 57% | drift/hold | one invoice followed end to end |
| 1340 | 44667 | 10. Benefit lines + lockup | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 1341 | 44700 | 10. Benefit lines + lockup | develop/hold | 58% | drift/hold | one invoice followed end to end |
| 1342 | 44733 | 10. Benefit lines + lockup | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 1343 | 44767 | 10. Benefit lines + lockup | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 1344 | 44800 | 10. Benefit lines + lockup | develop/hold | 59% | drift/hold | one invoice followed end to end |
| 1345 | 44833 | 10. Benefit lines + lockup | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 1346 | 44867 | 10. Benefit lines + lockup | develop/hold | 60% | drift/hold | one invoice followed end to end |
| 1347 | 44900 | 10. Benefit lines + lockup | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 1348 | 44933 | 10. Benefit lines + lockup | develop/hold | 61% | drift/hold | one invoice followed end to end |
| 1349 | 44967 | 10. Benefit lines + lockup | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 1350 | 45000 | 10. Benefit lines + lockup | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 1351 | 45033 | 10. Benefit lines + lockup | develop/hold | 62% | drift/hold | one invoice followed end to end |
| 1352 | 45067 | 10. Benefit lines + lockup | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 1353 | 45100 | 10. Benefit lines + lockup | develop/hold | 63% | drift/hold | one invoice followed end to end |
| 1354 | 45133 | 10. Benefit lines + lockup | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 1355 | 45167 | 10. Benefit lines + lockup | develop/hold | 64% | drift/hold | one invoice followed end to end |
| 1356 | 45200 | 10. Benefit lines + lockup | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 1357 | 45233 | 10. Benefit lines + lockup | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 1358 | 45267 | 10. Benefit lines + lockup | develop/hold | 65% | drift/hold | one invoice followed end to end |
| 1359 | 45300 | 10. Benefit lines + lockup | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 1360 | 45333 | 10. Benefit lines + lockup | develop/hold | 66% | drift/hold | one invoice followed end to end |
| 1361 | 45367 | 10. Benefit lines + lockup | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 1362 | 45400 | 10. Benefit lines + lockup | develop/hold | 67% | drift/hold | one invoice followed end to end |
| 1363 | 45433 | 10. Benefit lines + lockup | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 1364 | 45467 | 10. Benefit lines + lockup | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 1365 | 45500 | 10. Benefit lines + lockup | develop/hold | 68% | drift/hold | one invoice followed end to end |
| 1366 | 45533 | 10. Benefit lines + lockup | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 1367 | 45567 | 10. Benefit lines + lockup | develop/hold | 69% | drift/hold | one invoice followed end to end |
| 1368 | 45600 | 10. Benefit lines + lockup | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 1369 | 45633 | 10. Benefit lines + lockup | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 1370 | 45667 | 10. Benefit lines + lockup | develop/hold | 70% | drift/hold | one invoice followed end to end |
| 1371 | 45700 | 10. Benefit lines + lockup | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 1372 | 45733 | 10. Benefit lines + lockup | develop/hold | 71% | drift/hold | one invoice followed end to end |
| 1373 | 45767 | 10. Benefit lines + lockup | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 1374 | 45800 | 10. Benefit lines + lockup | develop/hold | 72% | drift/hold | one invoice followed end to end |
| 1375 | 45833 | 10. Benefit lines + lockup | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 1376 | 45867 | 10. Benefit lines + lockup | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 1377 | 45900 | 10. Benefit lines + lockup | develop/hold | 73% | drift/hold | one invoice followed end to end |
| 1378 | 45933 | 10. Benefit lines + lockup | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 1379 | 45967 | 10. Benefit lines + lockup | develop/hold | 74% | drift/hold | one invoice followed end to end |
| 1380 | 46000 | 10. Benefit lines + lockup | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 1381 | 46033 | 10. Benefit lines + lockup | develop/hold | 75% | drift/hold | one invoice followed end to end |
| 1382 | 46067 | 10. Benefit lines + lockup | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 1383 | 46100 | 10. Benefit lines + lockup | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 1384 | 46133 | 10. Benefit lines + lockup | develop/hold | 76% | drift/hold | one invoice followed end to end |
| 1385 | 46167 | 10. Benefit lines + lockup | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 1386 | 46200 | 10. Benefit lines + lockup | develop/hold | 77% | drift/hold | one invoice followed end to end |
| 1387 | 46233 | 10. Benefit lines + lockup | develop/hold | 78% | drift/hold | one invoice followed end to end |
| 1388 | 46267 | 10. Benefit lines + lockup | payoff/settle | 78% | settle | one invoice followed end to end |
| 1389 | 46300 | 10. Benefit lines + lockup | payoff/settle | 78% | settle | one invoice followed end to end |
| 1390 | 46333 | 10. Benefit lines + lockup | payoff/settle | 79% | settle | one invoice followed end to end |
| 1391 | 46367 | 10. Benefit lines + lockup | payoff/settle | 79% | settle | one invoice followed end to end |
| 1392 | 46400 | 10. Benefit lines + lockup | payoff/settle | 80% | settle | one invoice followed end to end |
| 1393 | 46433 | 10. Benefit lines + lockup | payoff/settle | 80% | settle | one invoice followed end to end |
| 1394 | 46467 | 10. Benefit lines + lockup | payoff/settle | 81% | settle | one invoice followed end to end |
| 1395 | 46500 | 10. Benefit lines + lockup | payoff/settle | 81% | settle | one invoice followed end to end |
| 1396 | 46533 | 10. Benefit lines + lockup | payoff/settle | 81% | settle | one invoice followed end to end |
| 1397 | 46567 | 10. Benefit lines + lockup | payoff/settle | 82% | settle | one invoice followed end to end |
| 1398 | 46600 | 10. Benefit lines + lockup | payoff/settle | 82% | settle | one invoice followed end to end |
| 1399 | 46633 | 10. Benefit lines + lockup | payoff/settle | 83% | settle | one invoice followed end to end |
| 1400 | 46667 | 10. Benefit lines + lockup | payoff/settle | 83% | settle | one invoice followed end to end |
| 1401 | 46700 | 10. Benefit lines + lockup | payoff/settle | 84% | settle | one invoice followed end to end |
| 1402 | 46733 | 10. Benefit lines + lockup | payoff/settle | 84% | settle | one invoice followed end to end |
| 1403 | 46767 | 10. Benefit lines + lockup | payoff/settle | 84% | settle | one invoice followed end to end |
| 1404 | 46800 | 10. Benefit lines + lockup | payoff/settle | 85% | settle | one invoice followed end to end |
| 1405 | 46833 | 10. Benefit lines + lockup | payoff/settle | 85% | settle | one invoice followed end to end |
| 1406 | 46867 | 10. Benefit lines + lockup | payoff/settle | 86% | settle | one invoice followed end to end |
| 1407 | 46900 | 10. Benefit lines + lockup | payoff/settle | 86% | settle | one invoice followed end to end |
| 1408 | 46933 | 10. Benefit lines + lockup | payoff/settle | 86% | settle | one invoice followed end to end |
| 1409 | 46967 | 10. Benefit lines + lockup | payoff/settle | 87% | settle | one invoice followed end to end |
| 1410 | 47000 | 10. Benefit lines + lockup | payoff/settle | 87% | settle | one invoice followed end to end |
| 1411 | 47033 | 10. Benefit lines + lockup | payoff/settle | 88% | settle | one invoice followed end to end |
| 1412 | 47067 | 10. Benefit lines + lockup | payoff/settle | 88% | settle | one invoice followed end to end |
| 1413 | 47100 | 10. Benefit lines + lockup | payoff/settle | 89% | settle | one invoice followed end to end |
| 1414 | 47133 | 10. Benefit lines + lockup | payoff/settle | 89% | settle | one invoice followed end to end |
| 1415 | 47167 | 10. Benefit lines + lockup | payoff/settle | 89% | settle | one invoice followed end to end |
| 1416 | 47200 | 10. Benefit lines + lockup | payoff/settle | 90% | settle | one invoice followed end to end |
| 1417 | 47233 | 10. Benefit lines + lockup | payoff/settle | 90% | settle | one invoice followed end to end |
| 1418 | 47267 | 10. Benefit lines + lockup | payoff/settle | 91% | settle | one invoice followed end to end |
| 1419 | 47300 | 10. Benefit lines + lockup | payoff/settle | 91% | settle | one invoice followed end to end |
| 1420 | 47333 | 10. Benefit lines + lockup | payoff/settle | 92% | settle | one invoice followed end to end |
| 1421 | 47367 | 10. Benefit lines + lockup | payoff/settle | 92% | settle | one invoice followed end to end |
| 1422 | 47400 | 10. Benefit lines + lockup | exit/overlap | 92% | exit fast + overlap | one invoice followed end to end |
| 1423 | 47433 | 10. Benefit lines + lockup | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 1424 | 47467 | 10. Benefit lines + lockup | exit/overlap | 93% | exit fast + overlap | one invoice followed end to end |
| 1425 | 47500 | 10. Benefit lines + lockup | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 1426 | 47533 | 10. Benefit lines + lockup | exit/overlap | 94% | exit fast + overlap | one invoice followed end to end |
| 1427 | 47567 | 10. Benefit lines + lockup | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1428 | 47600 | 10. Benefit lines + lockup | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1429 | 47633 | 10. Benefit lines + lockup | exit/overlap | 95% | exit fast + overlap | one invoice followed end to end |
| 1430 | 47667 | 10. Benefit lines + lockup | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 1431 | 47700 | 10. Benefit lines + lockup | exit/overlap | 96% | exit fast + overlap | one invoice followed end to end |
| 1432 | 47733 | 10. Benefit lines + lockup | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 1433 | 47767 | 10. Benefit lines + lockup | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 1434 | 47800 | 10. Benefit lines + lockup | exit/overlap | 97% | exit fast + overlap | one invoice followed end to end |
| 1435 | 47833 | 10. Benefit lines + lockup | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 1436 | 47867 | 10. Benefit lines + lockup | exit/overlap | 98% | exit fast + overlap | one invoice followed end to end |
| 1437 | 47900 | 10. Benefit lines + lockup | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 1438 | 47933 | 10. Benefit lines + lockup | exit/overlap | 99% | exit fast + overlap | one invoice followed end to end |
| 1439 | 47967 | 10. Benefit lines + lockup | exit/overlap | 100% | exit fast + overlap | one invoice followed end to end |
| 1440 | 48000 | 10. Benefit lines + lockup | exit/overlap | 100% | exit fast + overlap | one invoice followed end to end |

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

