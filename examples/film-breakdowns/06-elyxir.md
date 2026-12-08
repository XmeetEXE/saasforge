# Film breakdown — Elyxir (88.4s, 60fps)

Reference (link only, video not included; rights stay with owners): https://www.youtube.com/watch?v=h9SkN-0lOTI

Learn the patterns; never copy assets, layouts, copy, logos or UI. Timings are measured from frame analysis at native fps, ±1 frame. Easing names are equivalents inferred from spacing/blur, not project files. Colours read from compressed frames. Audio loudness only where stated; VO/SFX sync unverified unless noted.

- **World:** black + emerald glass
- **Protagonist:** glass card deck + progress-bar-turned-light-beam; mascot Alvin
- **Accent discipline:** emerald/mint green; occasional blue secondary signal; grey beats reset the eye
- **Duration / frames:** 88400 ms / ~5304 frames at 60fps (16.7 ms/frame)
- **Beats:** 10 measured beats below

## Essence

Model overload shown as a glass card deck the camera travels along; 'you just need one'; orbit ring of model icons around the logo; chat demo where a progress bar becomes a light beam that carries the caption into a model stack; prompt-pill wall; 'Same place. Same flow.'; projects demo; 'Built for Humans. Not just Engineers'; CTA. Longest film in the set, 60 fps.

## Colour system

Emerald/mint + teal on black; glassmorphism cards with green edge-glow; white type, green keyword; occasional blue (progress bars, Create New) as secondary signal. Green floor-glow anchors every scene (light from below = stage). Grey/monochrome beats reset the eye so green returns feel like events. Green wash flash 100-200 ms masks a big scene change.

Rules to extract: one accent owns identity; semantic colour only for state (success/alarm/warning); a warm colour used once in a cool film is a plot event; colour change = state change, never decoration; consistent light direction; glow/glass/gradient is the depth system; background is an actor with slow drift, never frozen, never competing.

## Typography

Word-by-word dim to white, keyword green; ghost-word vertical roll behind the real word ('Same place/flow'); underline draws under keyword; italic accent word occasionally. Exits: words spread apart + fade (tracking-out) or shrink to corner as next scene grows.

General law: kinetic type is the caption. Sentence case, one idea per line, keyword in accent, pain word warm, brand word accent. Arriving text tinted/blurred, settled neutral. Exits blur+drift, tracking-out, shrink-to-corner or camera move, never plain fade alone. Small type + generous negative space = confidence.

## Camera

60 fps, very smooth; slow orbit/dolly on 3D objects (deck, chip, glass layers), push-ins on UI, pull-back reveals (pills wall to workflow lines). Long calm type holds 1000-2000 ms vs 250-400 ms morphs.

General law: calm camera, energetic objects. Slow push/pull/pan/orbit/tracking, dive to click target, pull back to reveal system. Whip is punctuation. UI planes enter 3D-tilted (perspective ~1200px, rotationY -15..-35deg, rotationX 8-18deg) and correct to front; cards lift toward camera 100-200 ms stagger; exit past camera with blur.

## Sound

Loudness not the measured focus here; assume nothing. Target about -14 LUFS, TP <= -1 dBTP. Sparse cues: typing, deck fan whoosh, beam hum/riser, wash, chip land, CTA. 60 fps picture does not need denser sound.

## Beat timeline (ms)

| # | Start ms | End ms | Dur ms | % of film | Beat | Visual | Technique (measured) | Typography | Camera | Transition in |
|---|---|---|---|---|---|---|---|---|---|---|

| 1 | 0 | 4000 | 4000 | 4.5% | Typing pill hook | 'Everyone has the best AI model these days' types in a pill whose outline draws itself; pill whips away, becomes card deck | First char ~100 ms; outline draw ~167 ms concurrent with typing; typing ~50 ms/char; sentence complete ~1750 ms, hold ~400 ms, whip-out ~50 ms (exit faster than entrance) | Typed line, caret + glow trail | Locked, then whip | Pill becomes deck (object continuity) |
| 2 | 4000 | 12000 | 8000 | 9.0% | Glass card deck of models | Dozens of glass cards fan in 3D arc; highlighted card pops per task label (Analysis/Research/Image/Writing/Coding); camera tracks along deck | Deck build ~367 ms to full fan after whip, card stagger 15-20 ms; quantity = overwhelm shown physically; hard cut candidate 8800 ms inside act | Task labels pop like station signs | Tracking dolly along deck | Camera travel; one cut masked by motion |
| 3 | 12000 | 18000 | 6000 | 6.8% | You just need one + logo on tile wall | Deck resolves to one; logo on tile wall; orbit ring of model icons around logo | Morph deck to single; ring orbit slow; logo centre = positioning | Short claim, keyword green | Pull-back reveal | Morph to logo, orbit build |
| 4 | 18000 | 26500 | 8500 | 9.6% | Built for 1 purpose / accessible | 3D glass '1' in ring; 'make AI accessible'; Meet Alvin mascot rises with type | Numeral hero scale; mascot rise synced to type; cut candidate 26480 ms | Claim lines, keyword green | Slow orbit on glass | Wash/cut at chapter boundary |
| 5 | 26500 | 39400 | 12899 | 14.6% | Chat demo: beam chain | Upload, analysing pill progress fills, becomes horizontal light beam carrying caption, beam feeds model stack; mascot shrinks to avatar dot | Cursor drags file; upload icon pulses; progress to beam to caption to stack chain; every UI state change is a transition; green wash 100-200 ms masks change at 39350 ms | Caption rides the beam | Push-in on UI, beam leads eye | State-change transitions; colour wash mask |
| 6 | 39400 | 48000 | 8600 | 9.7% | Prompt pills wall | Prompt pills wall (grey beat), pull-back to workflow lines | Pills stagger build; grey/monochrome reset so green return is an event; pull-back reveals system | Pill text as texture + readable heroes | Pull-back reveal | Scale reveal |
| 7 | 48000 | 57600 | 9600 | 10.9% | Same place. Same flow. | Ghost-word roll captions; underline draws under keywords; chip beat | 'Same' to 'place' resolve ~333 ms ghost roll; place-to-flow swap ~200 ms after ~1300 ms hold (hold:swap about 6:1); cut candidate 57630 ms | Ghost words roll behind real word | Locked; type moves | Roll swap, underline draw |
| 8 | 57600 | 68000 | 10399 | 11.8% | No more choosing, just results + projects | Claim line; projects demo UI performed by cursor | Cut candidate 61500 ms; UI states performed, not screenshotted; keyword underline | Claim then proof | Push-in, tilt correct | Chapter cut masked, then continuity |
| 9 | 68000 | 78000 | 10000 | 11.3% | Model list scroll + single prompt | Model list scrolls; single prompt input hero | List scroll with highlight travel; prompt pill hero scale | Input text typed | Pan/push along list | Scroll continuity |
| 10 | 78000 | 88400 | 10400 | 11.8% | Built for Humans + CTA | Image cards assemble into ring around 'Built for Humans.' then re-form for 'Engineers'; CTA 'Start your first task for free' + URL | Same objects, new meaning (ring re-form); grey ring beat; CTA lockup hold 2000 ms+ | Humans/Engineers contrast lines | Slow orbit ring, then locked CTA | Ring re-form morph to lockup |

## Beat-by-beat deep notes

### Beat 1: Typing pill hook (0-4000 ms, 4000 ms)

- **What is on screen:** 'Everyone has the best AI model these days' types in a pill whose outline draws itself; pill whips away, becomes card deck.
- **Technique / measured timing:** First char ~100 ms; outline draw ~167 ms concurrent with typing; typing ~50 ms/char; sentence complete ~1750 ms, hold ~400 ms, whip-out ~50 ms (exit faster than entrance).
- **Typography role:** Typed line, caret + glow trail.
- **Camera:** Locked, then whip.
- **Transition in:** Pill becomes deck (object continuity).
- **Narrative job:** hook/recognition at 0-5% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 2: Glass card deck of models (4000-12000 ms, 8000 ms)

- **What is on screen:** Dozens of glass cards fan in 3D arc; highlighted card pops per task label (Analysis/Research/Image/Writing/Coding); camera tracks along deck.
- **Technique / measured timing:** Deck build ~367 ms to full fan after whip, card stagger 15-20 ms; quantity = overwhelm shown physically; hard cut candidate 8800 ms inside act.
- **Typography role:** Task labels pop like station signs.
- **Camera:** Tracking dolly along deck.
- **Transition in:** Camera travel; one cut masked by motion.
- **Narrative job:** claim, demonstration or proof at 5-14% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 3: You just need one + logo on tile wall (12000-18000 ms, 6000 ms)

- **What is on screen:** Deck resolves to one; logo on tile wall; orbit ring of model icons around logo.
- **Technique / measured timing:** Morph deck to single; ring orbit slow; logo centre = positioning.
- **Typography role:** Short claim, keyword green.
- **Camera:** Pull-back reveal.
- **Transition in:** Morph to logo, orbit build.
- **Narrative job:** claim, demonstration or proof at 14-20% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 4: Built for 1 purpose / accessible (18000-26500 ms, 8500 ms)

- **What is on screen:** 3D glass '1' in ring; 'make AI accessible'; Meet Alvin mascot rises with type.
- **Technique / measured timing:** Numeral hero scale; mascot rise synced to type; cut candidate 26480 ms.
- **Typography role:** Claim lines, keyword green.
- **Camera:** Slow orbit on glass.
- **Transition in:** Wash/cut at chapter boundary.
- **Narrative job:** claim, demonstration or proof at 20-30% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 5: Chat demo: beam chain (26500-39400 ms, 12900 ms)

- **What is on screen:** Upload, analysing pill progress fills, becomes horizontal light beam carrying caption, beam feeds model stack; mascot shrinks to avatar dot.
- **Technique / measured timing:** Cursor drags file; upload icon pulses; progress to beam to caption to stack chain; every UI state change is a transition; green wash 100-200 ms masks change at 39350 ms.
- **Typography role:** Caption rides the beam.
- **Camera:** Push-in on UI, beam leads eye.
- **Transition in:** State-change transitions; colour wash mask.
- **Narrative job:** claim, demonstration or proof at 30-45% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 6: Prompt pills wall (39400-48000 ms, 8600 ms)

- **What is on screen:** Prompt pills wall (grey beat), pull-back to workflow lines.
- **Technique / measured timing:** Pills stagger build; grey/monochrome reset so green return is an event; pull-back reveals system.
- **Typography role:** Pill text as texture + readable heroes.
- **Camera:** Pull-back reveal.
- **Transition in:** Scale reveal.
- **Narrative job:** claim, demonstration or proof at 45-54% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 7: Same place. Same flow. (48000-57600 ms, 9600 ms)

- **What is on screen:** Ghost-word roll captions; underline draws under keywords; chip beat.
- **Technique / measured timing:** 'Same' to 'place' resolve ~333 ms ghost roll; place-to-flow swap ~200 ms after ~1300 ms hold (hold:swap about 6:1); cut candidate 57630 ms.
- **Typography role:** Ghost words roll behind real word.
- **Camera:** Locked; type moves.
- **Transition in:** Roll swap, underline draw.
- **Narrative job:** claim, demonstration or proof at 54-65% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 8: No more choosing, just results + projects (57600-68000 ms, 10400 ms)

- **What is on screen:** Claim line; projects demo UI performed by cursor.
- **Technique / measured timing:** Cut candidate 61500 ms; UI states performed, not screenshotted; keyword underline.
- **Typography role:** Claim then proof.
- **Camera:** Push-in, tilt correct.
- **Transition in:** Chapter cut masked, then continuity.
- **Narrative job:** claim, demonstration or proof at 65-77% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 9: Model list scroll + single prompt (68000-78000 ms, 10000 ms)

- **What is on screen:** Model list scrolls; single prompt input hero.
- **Technique / measured timing:** List scroll with highlight travel; prompt pill hero scale.
- **Typography role:** Input text typed.
- **Camera:** Pan/push along list.
- **Transition in:** Scroll continuity.
- **Narrative job:** claim, demonstration or proof at 77-88% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 10: Built for Humans + CTA (78000-88400 ms, 10400 ms)

- **What is on screen:** Image cards assemble into ring around 'Built for Humans.' then re-form for 'Engineers'; CTA 'Start your first task for free' + URL.
- **Technique / measured timing:** Same objects, new meaning (ring re-form); grey ring beat; CTA lockup hold 2000 ms+.
- **Typography role:** Humans/Engineers contrast lines.
- **Camera:** Slow orbit ring, then locked CTA.
- **Transition in:** Ring re-form morph to lockup.
- **Narrative job:** lockup/memory at 88-100% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

## Transitions catalogue (this film)

- Beat 1 in: Pill becomes deck (object continuity). Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 2 in: Camera travel; one cut masked by motion. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 3 in: Morph to logo, orbit build. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 4 in: Wash/cut at chapter boundary. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 5 in: State-change transitions; colour wash mask. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 6 in: Scale reveal. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 7 in: Roll swap, underline draw. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 8 in: Chapter cut masked, then continuity. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 9 in: Scroll continuity. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 10 in: Ring re-form morph to lockup. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.

## Steals (patterns, adapted — never assets)

1. **Model overload = physical glass deck you travel along; task labels pop like station signs.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
2. **Progress bar to light beam to caption carrier to model stack: one element, four jobs.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
3. **Ghost-word roll: rejected words visible = editing process shown.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
4. **Logo centre of orbiting competitor icons: positioning diagram as animation.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
5. **'1' as 3D glass numeral inside a ring for 'built for 1 purpose'.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
6. **Mascot rises with type, later shrinks into avatar dot in chat: character continuity.**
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

| 0 | 0 | 1. Typing pill hook | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1 | 17 | 1. Typing pill hook | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2 | 33 | 1. Typing pill hook | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3 | 50 | 1. Typing pill hook | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4 | 67 | 1. Typing pill hook | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5 | 83 | 1. Typing pill hook | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 6 | 100 | 1. Typing pill hook | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 7 | 117 | 1. Typing pill hook | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 8 | 133 | 1. Typing pill hook | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 9 | 150 | 1. Typing pill hook | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 10 | 167 | 1. Typing pill hook | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 11 | 183 | 1. Typing pill hook | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 12 | 200 | 1. Typing pill hook | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 13 | 217 | 1. Typing pill hook | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 14 | 233 | 1. Typing pill hook | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 15 | 250 | 1. Typing pill hook | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 16 | 267 | 1. Typing pill hook | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 17 | 283 | 1. Typing pill hook | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 18 | 300 | 1. Typing pill hook | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 19 | 317 | 1. Typing pill hook | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 20 | 333 | 1. Typing pill hook | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 21 | 350 | 1. Typing pill hook | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 22 | 367 | 1. Typing pill hook | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 23 | 383 | 1. Typing pill hook | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 24 | 400 | 1. Typing pill hook | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 25 | 417 | 1. Typing pill hook | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 26 | 433 | 1. Typing pill hook | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 27 | 450 | 1. Typing pill hook | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 28 | 467 | 1. Typing pill hook | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 29 | 483 | 1. Typing pill hook | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 30 | 500 | 1. Typing pill hook | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 31 | 517 | 1. Typing pill hook | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 32 | 533 | 1. Typing pill hook | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 33 | 550 | 1. Typing pill hook | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 34 | 567 | 1. Typing pill hook | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 35 | 583 | 1. Typing pill hook | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 36 | 600 | 1. Typing pill hook | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 37 | 617 | 1. Typing pill hook | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 38 | 633 | 1. Typing pill hook | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 39 | 650 | 1. Typing pill hook | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 40 | 667 | 1. Typing pill hook | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 41 | 683 | 1. Typing pill hook | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 42 | 700 | 1. Typing pill hook | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 43 | 717 | 1. Typing pill hook | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 44 | 733 | 1. Typing pill hook | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 45 | 750 | 1. Typing pill hook | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 46 | 767 | 1. Typing pill hook | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 47 | 783 | 1. Typing pill hook | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 48 | 800 | 1. Typing pill hook | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 49 | 817 | 1. Typing pill hook | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 50 | 833 | 1. Typing pill hook | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 51 | 850 | 1. Typing pill hook | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 52 | 867 | 1. Typing pill hook | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 53 | 883 | 1. Typing pill hook | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 54 | 900 | 1. Typing pill hook | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 55 | 917 | 1. Typing pill hook | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 56 | 933 | 1. Typing pill hook | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 57 | 950 | 1. Typing pill hook | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 58 | 967 | 1. Typing pill hook | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 59 | 983 | 1. Typing pill hook | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 60 | 1000 | 1. Typing pill hook | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 61 | 1017 | 1. Typing pill hook | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 62 | 1033 | 1. Typing pill hook | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 63 | 1050 | 1. Typing pill hook | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 64 | 1067 | 1. Typing pill hook | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 65 | 1083 | 1. Typing pill hook | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 66 | 1100 | 1. Typing pill hook | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 67 | 1117 | 1. Typing pill hook | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 68 | 1133 | 1. Typing pill hook | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 69 | 1150 | 1. Typing pill hook | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 70 | 1167 | 1. Typing pill hook | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 71 | 1183 | 1. Typing pill hook | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 72 | 1200 | 1. Typing pill hook | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 73 | 1217 | 1. Typing pill hook | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 74 | 1233 | 1. Typing pill hook | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 75 | 1250 | 1. Typing pill hook | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 76 | 1267 | 1. Typing pill hook | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 77 | 1283 | 1. Typing pill hook | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 78 | 1300 | 1. Typing pill hook | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 79 | 1317 | 1. Typing pill hook | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 80 | 1333 | 1. Typing pill hook | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 81 | 1350 | 1. Typing pill hook | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 82 | 1367 | 1. Typing pill hook | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 83 | 1383 | 1. Typing pill hook | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 84 | 1400 | 1. Typing pill hook | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 85 | 1417 | 1. Typing pill hook | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 86 | 1433 | 1. Typing pill hook | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 87 | 1450 | 1. Typing pill hook | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 88 | 1467 | 1. Typing pill hook | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 89 | 1483 | 1. Typing pill hook | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 90 | 1500 | 1. Typing pill hook | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 91 | 1517 | 1. Typing pill hook | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 92 | 1533 | 1. Typing pill hook | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 93 | 1550 | 1. Typing pill hook | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 94 | 1567 | 1. Typing pill hook | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 95 | 1583 | 1. Typing pill hook | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 96 | 1600 | 1. Typing pill hook | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 97 | 1617 | 1. Typing pill hook | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 98 | 1633 | 1. Typing pill hook | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 99 | 1650 | 1. Typing pill hook | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 100 | 1667 | 1. Typing pill hook | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 101 | 1683 | 1. Typing pill hook | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 102 | 1700 | 1. Typing pill hook | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 103 | 1717 | 1. Typing pill hook | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 104 | 1733 | 1. Typing pill hook | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 105 | 1750 | 1. Typing pill hook | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 106 | 1767 | 1. Typing pill hook | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 107 | 1783 | 1. Typing pill hook | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 108 | 1800 | 1. Typing pill hook | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 109 | 1817 | 1. Typing pill hook | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 110 | 1833 | 1. Typing pill hook | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 111 | 1850 | 1. Typing pill hook | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 112 | 1867 | 1. Typing pill hook | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 113 | 1883 | 1. Typing pill hook | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 114 | 1900 | 1. Typing pill hook | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 115 | 1917 | 1. Typing pill hook | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 116 | 1933 | 1. Typing pill hook | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 117 | 1950 | 1. Typing pill hook | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 118 | 1967 | 1. Typing pill hook | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 119 | 1983 | 1. Typing pill hook | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 120 | 2000 | 1. Typing pill hook | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 121 | 2017 | 1. Typing pill hook | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 122 | 2033 | 1. Typing pill hook | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 123 | 2050 | 1. Typing pill hook | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 124 | 2067 | 1. Typing pill hook | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 125 | 2083 | 1. Typing pill hook | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 126 | 2100 | 1. Typing pill hook | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 127 | 2117 | 1. Typing pill hook | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 128 | 2133 | 1. Typing pill hook | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 129 | 2150 | 1. Typing pill hook | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 130 | 2167 | 1. Typing pill hook | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 131 | 2183 | 1. Typing pill hook | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 132 | 2200 | 1. Typing pill hook | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 133 | 2217 | 1. Typing pill hook | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 134 | 2233 | 1. Typing pill hook | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 135 | 2250 | 1. Typing pill hook | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 136 | 2267 | 1. Typing pill hook | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 137 | 2283 | 1. Typing pill hook | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 138 | 2300 | 1. Typing pill hook | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 139 | 2317 | 1. Typing pill hook | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 140 | 2333 | 1. Typing pill hook | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 141 | 2350 | 1. Typing pill hook | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 142 | 2367 | 1. Typing pill hook | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 143 | 2383 | 1. Typing pill hook | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 144 | 2400 | 1. Typing pill hook | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 145 | 2417 | 1. Typing pill hook | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 146 | 2433 | 1. Typing pill hook | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 147 | 2450 | 1. Typing pill hook | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 148 | 2467 | 1. Typing pill hook | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 149 | 2483 | 1. Typing pill hook | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 150 | 2500 | 1. Typing pill hook | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 151 | 2517 | 1. Typing pill hook | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 152 | 2533 | 1. Typing pill hook | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 153 | 2550 | 1. Typing pill hook | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 154 | 2567 | 1. Typing pill hook | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 155 | 2583 | 1. Typing pill hook | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 156 | 2600 | 1. Typing pill hook | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 157 | 2617 | 1. Typing pill hook | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 158 | 2633 | 1. Typing pill hook | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 159 | 2650 | 1. Typing pill hook | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 160 | 2667 | 1. Typing pill hook | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 161 | 2683 | 1. Typing pill hook | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 162 | 2700 | 1. Typing pill hook | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 163 | 2717 | 1. Typing pill hook | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 164 | 2733 | 1. Typing pill hook | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 165 | 2750 | 1. Typing pill hook | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 166 | 2767 | 1. Typing pill hook | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 167 | 2783 | 1. Typing pill hook | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 168 | 2800 | 1. Typing pill hook | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 169 | 2817 | 1. Typing pill hook | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 170 | 2833 | 1. Typing pill hook | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 171 | 2850 | 1. Typing pill hook | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 172 | 2867 | 1. Typing pill hook | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 173 | 2883 | 1. Typing pill hook | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 174 | 2900 | 1. Typing pill hook | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 175 | 2917 | 1. Typing pill hook | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 176 | 2933 | 1. Typing pill hook | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 177 | 2950 | 1. Typing pill hook | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 178 | 2967 | 1. Typing pill hook | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 179 | 2983 | 1. Typing pill hook | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 180 | 3000 | 1. Typing pill hook | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 181 | 3017 | 1. Typing pill hook | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 182 | 3033 | 1. Typing pill hook | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 183 | 3050 | 1. Typing pill hook | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 184 | 3067 | 1. Typing pill hook | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 185 | 3083 | 1. Typing pill hook | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 186 | 3100 | 1. Typing pill hook | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 187 | 3117 | 1. Typing pill hook | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 188 | 3133 | 1. Typing pill hook | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 189 | 3150 | 1. Typing pill hook | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 190 | 3167 | 1. Typing pill hook | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 191 | 3183 | 1. Typing pill hook | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 192 | 3200 | 1. Typing pill hook | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 193 | 3217 | 1. Typing pill hook | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 194 | 3233 | 1. Typing pill hook | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 195 | 3250 | 1. Typing pill hook | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 196 | 3267 | 1. Typing pill hook | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 197 | 3283 | 1. Typing pill hook | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 198 | 3300 | 1. Typing pill hook | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 199 | 3317 | 1. Typing pill hook | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 200 | 3333 | 1. Typing pill hook | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 201 | 3350 | 1. Typing pill hook | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 202 | 3367 | 1. Typing pill hook | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 203 | 3383 | 1. Typing pill hook | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 204 | 3400 | 1. Typing pill hook | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 205 | 3417 | 1. Typing pill hook | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 206 | 3433 | 1. Typing pill hook | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 207 | 3450 | 1. Typing pill hook | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 208 | 3467 | 1. Typing pill hook | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 209 | 3483 | 1. Typing pill hook | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 210 | 3500 | 1. Typing pill hook | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 211 | 3517 | 1. Typing pill hook | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 212 | 3533 | 1. Typing pill hook | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 213 | 3550 | 1. Typing pill hook | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 214 | 3567 | 1. Typing pill hook | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 215 | 3583 | 1. Typing pill hook | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 216 | 3600 | 1. Typing pill hook | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 217 | 3617 | 1. Typing pill hook | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 218 | 3633 | 1. Typing pill hook | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 219 | 3650 | 1. Typing pill hook | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 220 | 3667 | 1. Typing pill hook | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 221 | 3683 | 1. Typing pill hook | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 222 | 3700 | 1. Typing pill hook | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 223 | 3717 | 1. Typing pill hook | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 224 | 3733 | 1. Typing pill hook | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 225 | 3750 | 1. Typing pill hook | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 226 | 3767 | 1. Typing pill hook | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 227 | 3783 | 1. Typing pill hook | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 228 | 3800 | 1. Typing pill hook | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 229 | 3817 | 1. Typing pill hook | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 230 | 3833 | 1. Typing pill hook | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 231 | 3850 | 1. Typing pill hook | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 232 | 3867 | 1. Typing pill hook | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 233 | 3883 | 1. Typing pill hook | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 234 | 3900 | 1. Typing pill hook | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 235 | 3917 | 1. Typing pill hook | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 236 | 3933 | 1. Typing pill hook | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 237 | 3950 | 1. Typing pill hook | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 238 | 3967 | 1. Typing pill hook | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 239 | 3983 | 1. Typing pill hook | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 240 | 4000 | 2. Glass card deck of models | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 241 | 4017 | 2. Glass card deck of models | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 242 | 4033 | 2. Glass card deck of models | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 243 | 4050 | 2. Glass card deck of models | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 244 | 4067 | 2. Glass card deck of models | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 245 | 4083 | 2. Glass card deck of models | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 246 | 4100 | 2. Glass card deck of models | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 247 | 4117 | 2. Glass card deck of models | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 248 | 4133 | 2. Glass card deck of models | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 249 | 4150 | 2. Glass card deck of models | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 250 | 4167 | 2. Glass card deck of models | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 251 | 4183 | 2. Glass card deck of models | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 252 | 4200 | 2. Glass card deck of models | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 253 | 4217 | 2. Glass card deck of models | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 254 | 4233 | 2. Glass card deck of models | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 255 | 4250 | 2. Glass card deck of models | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 256 | 4267 | 2. Glass card deck of models | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 257 | 4283 | 2. Glass card deck of models | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 258 | 4300 | 2. Glass card deck of models | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 259 | 4317 | 2. Glass card deck of models | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 260 | 4333 | 2. Glass card deck of models | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 261 | 4350 | 2. Glass card deck of models | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 262 | 4367 | 2. Glass card deck of models | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 263 | 4383 | 2. Glass card deck of models | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 264 | 4400 | 2. Glass card deck of models | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 265 | 4417 | 2. Glass card deck of models | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 266 | 4433 | 2. Glass card deck of models | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 267 | 4450 | 2. Glass card deck of models | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 268 | 4467 | 2. Glass card deck of models | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 269 | 4483 | 2. Glass card deck of models | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 270 | 4500 | 2. Glass card deck of models | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 271 | 4517 | 2. Glass card deck of models | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 272 | 4533 | 2. Glass card deck of models | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 273 | 4550 | 2. Glass card deck of models | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 274 | 4567 | 2. Glass card deck of models | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 275 | 4583 | 2. Glass card deck of models | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 276 | 4600 | 2. Glass card deck of models | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 277 | 4617 | 2. Glass card deck of models | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 278 | 4633 | 2. Glass card deck of models | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 279 | 4650 | 2. Glass card deck of models | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 280 | 4667 | 2. Glass card deck of models | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 281 | 4683 | 2. Glass card deck of models | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 282 | 4700 | 2. Glass card deck of models | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 283 | 4717 | 2. Glass card deck of models | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 284 | 4733 | 2. Glass card deck of models | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 285 | 4750 | 2. Glass card deck of models | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 286 | 4767 | 2. Glass card deck of models | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 287 | 4783 | 2. Glass card deck of models | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 288 | 4800 | 2. Glass card deck of models | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 289 | 4817 | 2. Glass card deck of models | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 290 | 4833 | 2. Glass card deck of models | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 291 | 4850 | 2. Glass card deck of models | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 292 | 4867 | 2. Glass card deck of models | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 293 | 4883 | 2. Glass card deck of models | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 294 | 4900 | 2. Glass card deck of models | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 295 | 4917 | 2. Glass card deck of models | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 296 | 4933 | 2. Glass card deck of models | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 297 | 4950 | 2. Glass card deck of models | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 298 | 4967 | 2. Glass card deck of models | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 299 | 4983 | 2. Glass card deck of models | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 300 | 5000 | 2. Glass card deck of models | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 301 | 5017 | 2. Glass card deck of models | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 302 | 5033 | 2. Glass card deck of models | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 303 | 5050 | 2. Glass card deck of models | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 304 | 5067 | 2. Glass card deck of models | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 305 | 5083 | 2. Glass card deck of models | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 306 | 5100 | 2. Glass card deck of models | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 307 | 5117 | 2. Glass card deck of models | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 308 | 5133 | 2. Glass card deck of models | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 309 | 5150 | 2. Glass card deck of models | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 310 | 5167 | 2. Glass card deck of models | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 311 | 5183 | 2. Glass card deck of models | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 312 | 5200 | 2. Glass card deck of models | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 313 | 5217 | 2. Glass card deck of models | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 314 | 5233 | 2. Glass card deck of models | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 315 | 5250 | 2. Glass card deck of models | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 316 | 5267 | 2. Glass card deck of models | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 317 | 5283 | 2. Glass card deck of models | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 318 | 5300 | 2. Glass card deck of models | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 319 | 5317 | 2. Glass card deck of models | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 320 | 5333 | 2. Glass card deck of models | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 321 | 5350 | 2. Glass card deck of models | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 322 | 5367 | 2. Glass card deck of models | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 323 | 5383 | 2. Glass card deck of models | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 324 | 5400 | 2. Glass card deck of models | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 325 | 5417 | 2. Glass card deck of models | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 326 | 5433 | 2. Glass card deck of models | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 327 | 5450 | 2. Glass card deck of models | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 328 | 5467 | 2. Glass card deck of models | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 329 | 5483 | 2. Glass card deck of models | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 330 | 5500 | 2. Glass card deck of models | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 331 | 5517 | 2. Glass card deck of models | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 332 | 5533 | 2. Glass card deck of models | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 333 | 5550 | 2. Glass card deck of models | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 334 | 5567 | 2. Glass card deck of models | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 335 | 5583 | 2. Glass card deck of models | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 336 | 5600 | 2. Glass card deck of models | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 337 | 5617 | 2. Glass card deck of models | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 338 | 5633 | 2. Glass card deck of models | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 339 | 5650 | 2. Glass card deck of models | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 340 | 5667 | 2. Glass card deck of models | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 341 | 5683 | 2. Glass card deck of models | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 342 | 5700 | 2. Glass card deck of models | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 343 | 5717 | 2. Glass card deck of models | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 344 | 5733 | 2. Glass card deck of models | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 345 | 5750 | 2. Glass card deck of models | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 346 | 5767 | 2. Glass card deck of models | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 347 | 5783 | 2. Glass card deck of models | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 348 | 5800 | 2. Glass card deck of models | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 349 | 5817 | 2. Glass card deck of models | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 350 | 5833 | 2. Glass card deck of models | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 351 | 5850 | 2. Glass card deck of models | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 352 | 5867 | 2. Glass card deck of models | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 353 | 5883 | 2. Glass card deck of models | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 354 | 5900 | 2. Glass card deck of models | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 355 | 5917 | 2. Glass card deck of models | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 356 | 5933 | 2. Glass card deck of models | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 357 | 5950 | 2. Glass card deck of models | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 358 | 5967 | 2. Glass card deck of models | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 359 | 5983 | 2. Glass card deck of models | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 360 | 6000 | 2. Glass card deck of models | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 361 | 6017 | 2. Glass card deck of models | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 362 | 6033 | 2. Glass card deck of models | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 363 | 6050 | 2. Glass card deck of models | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 364 | 6067 | 2. Glass card deck of models | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 365 | 6083 | 2. Glass card deck of models | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 366 | 6100 | 2. Glass card deck of models | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 367 | 6117 | 2. Glass card deck of models | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 368 | 6133 | 2. Glass card deck of models | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 369 | 6150 | 2. Glass card deck of models | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 370 | 6167 | 2. Glass card deck of models | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 371 | 6183 | 2. Glass card deck of models | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 372 | 6200 | 2. Glass card deck of models | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 373 | 6217 | 2. Glass card deck of models | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 374 | 6233 | 2. Glass card deck of models | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 375 | 6250 | 2. Glass card deck of models | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 376 | 6267 | 2. Glass card deck of models | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 377 | 6283 | 2. Glass card deck of models | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 378 | 6300 | 2. Glass card deck of models | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 379 | 6317 | 2. Glass card deck of models | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 380 | 6333 | 2. Glass card deck of models | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 381 | 6350 | 2. Glass card deck of models | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 382 | 6367 | 2. Glass card deck of models | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 383 | 6383 | 2. Glass card deck of models | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 384 | 6400 | 2. Glass card deck of models | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 385 | 6417 | 2. Glass card deck of models | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 386 | 6433 | 2. Glass card deck of models | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 387 | 6450 | 2. Glass card deck of models | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 388 | 6467 | 2. Glass card deck of models | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 389 | 6483 | 2. Glass card deck of models | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 390 | 6500 | 2. Glass card deck of models | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 391 | 6517 | 2. Glass card deck of models | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 392 | 6533 | 2. Glass card deck of models | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 393 | 6550 | 2. Glass card deck of models | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 394 | 6567 | 2. Glass card deck of models | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 395 | 6583 | 2. Glass card deck of models | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 396 | 6600 | 2. Glass card deck of models | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 397 | 6617 | 2. Glass card deck of models | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 398 | 6633 | 2. Glass card deck of models | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 399 | 6650 | 2. Glass card deck of models | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 400 | 6667 | 2. Glass card deck of models | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 401 | 6683 | 2. Glass card deck of models | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 402 | 6700 | 2. Glass card deck of models | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 403 | 6717 | 2. Glass card deck of models | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 404 | 6733 | 2. Glass card deck of models | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 405 | 6750 | 2. Glass card deck of models | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 406 | 6767 | 2. Glass card deck of models | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 407 | 6783 | 2. Glass card deck of models | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 408 | 6800 | 2. Glass card deck of models | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 409 | 6817 | 2. Glass card deck of models | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 410 | 6833 | 2. Glass card deck of models | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 411 | 6850 | 2. Glass card deck of models | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 412 | 6867 | 2. Glass card deck of models | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 413 | 6883 | 2. Glass card deck of models | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 414 | 6900 | 2. Glass card deck of models | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 415 | 6917 | 2. Glass card deck of models | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 416 | 6933 | 2. Glass card deck of models | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 417 | 6950 | 2. Glass card deck of models | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 418 | 6967 | 2. Glass card deck of models | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 419 | 6983 | 2. Glass card deck of models | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 420 | 7000 | 2. Glass card deck of models | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 421 | 7017 | 2. Glass card deck of models | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 422 | 7033 | 2. Glass card deck of models | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 423 | 7050 | 2. Glass card deck of models | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 424 | 7067 | 2. Glass card deck of models | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 425 | 7083 | 2. Glass card deck of models | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 426 | 7100 | 2. Glass card deck of models | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 427 | 7117 | 2. Glass card deck of models | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 428 | 7133 | 2. Glass card deck of models | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 429 | 7150 | 2. Glass card deck of models | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 430 | 7167 | 2. Glass card deck of models | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 431 | 7183 | 2. Glass card deck of models | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 432 | 7200 | 2. Glass card deck of models | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 433 | 7217 | 2. Glass card deck of models | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 434 | 7233 | 2. Glass card deck of models | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 435 | 7250 | 2. Glass card deck of models | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 436 | 7267 | 2. Glass card deck of models | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 437 | 7283 | 2. Glass card deck of models | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 438 | 7300 | 2. Glass card deck of models | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 439 | 7317 | 2. Glass card deck of models | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 440 | 7333 | 2. Glass card deck of models | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 441 | 7350 | 2. Glass card deck of models | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 442 | 7367 | 2. Glass card deck of models | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 443 | 7383 | 2. Glass card deck of models | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 444 | 7400 | 2. Glass card deck of models | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 445 | 7417 | 2. Glass card deck of models | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 446 | 7433 | 2. Glass card deck of models | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 447 | 7450 | 2. Glass card deck of models | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 448 | 7467 | 2. Glass card deck of models | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 449 | 7483 | 2. Glass card deck of models | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 450 | 7500 | 2. Glass card deck of models | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 451 | 7517 | 2. Glass card deck of models | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 452 | 7533 | 2. Glass card deck of models | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 453 | 7550 | 2. Glass card deck of models | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 454 | 7567 | 2. Glass card deck of models | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 455 | 7583 | 2. Glass card deck of models | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 456 | 7600 | 2. Glass card deck of models | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 457 | 7617 | 2. Glass card deck of models | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 458 | 7633 | 2. Glass card deck of models | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 459 | 7650 | 2. Glass card deck of models | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 460 | 7667 | 2. Glass card deck of models | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 461 | 7683 | 2. Glass card deck of models | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 462 | 7700 | 2. Glass card deck of models | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 463 | 7717 | 2. Glass card deck of models | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 464 | 7733 | 2. Glass card deck of models | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 465 | 7750 | 2. Glass card deck of models | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 466 | 7767 | 2. Glass card deck of models | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 467 | 7783 | 2. Glass card deck of models | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 468 | 7800 | 2. Glass card deck of models | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 469 | 7817 | 2. Glass card deck of models | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 470 | 7833 | 2. Glass card deck of models | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 471 | 7850 | 2. Glass card deck of models | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 472 | 7867 | 2. Glass card deck of models | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 473 | 7883 | 2. Glass card deck of models | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 474 | 7900 | 2. Glass card deck of models | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 475 | 7917 | 2. Glass card deck of models | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 476 | 7933 | 2. Glass card deck of models | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 477 | 7950 | 2. Glass card deck of models | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 478 | 7967 | 2. Glass card deck of models | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 479 | 7983 | 2. Glass card deck of models | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 480 | 8000 | 2. Glass card deck of models | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 481 | 8017 | 2. Glass card deck of models | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 482 | 8033 | 2. Glass card deck of models | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 483 | 8050 | 2. Glass card deck of models | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 484 | 8067 | 2. Glass card deck of models | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 485 | 8083 | 2. Glass card deck of models | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 486 | 8100 | 2. Glass card deck of models | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 487 | 8117 | 2. Glass card deck of models | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 488 | 8133 | 2. Glass card deck of models | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 489 | 8150 | 2. Glass card deck of models | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 490 | 8167 | 2. Glass card deck of models | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 491 | 8183 | 2. Glass card deck of models | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 492 | 8200 | 2. Glass card deck of models | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 493 | 8217 | 2. Glass card deck of models | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 494 | 8233 | 2. Glass card deck of models | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 495 | 8250 | 2. Glass card deck of models | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 496 | 8267 | 2. Glass card deck of models | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 497 | 8283 | 2. Glass card deck of models | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 498 | 8300 | 2. Glass card deck of models | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 499 | 8317 | 2. Glass card deck of models | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 500 | 8333 | 2. Glass card deck of models | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 501 | 8350 | 2. Glass card deck of models | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 502 | 8367 | 2. Glass card deck of models | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 503 | 8383 | 2. Glass card deck of models | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 504 | 8400 | 2. Glass card deck of models | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 505 | 8417 | 2. Glass card deck of models | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 506 | 8433 | 2. Glass card deck of models | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 507 | 8450 | 2. Glass card deck of models | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 508 | 8467 | 2. Glass card deck of models | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 509 | 8483 | 2. Glass card deck of models | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 510 | 8500 | 2. Glass card deck of models | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 511 | 8517 | 2. Glass card deck of models | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 512 | 8533 | 2. Glass card deck of models | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 513 | 8550 | 2. Glass card deck of models | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 514 | 8567 | 2. Glass card deck of models | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 515 | 8583 | 2. Glass card deck of models | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 516 | 8600 | 2. Glass card deck of models | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 517 | 8617 | 2. Glass card deck of models | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 518 | 8633 | 2. Glass card deck of models | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 519 | 8650 | 2. Glass card deck of models | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 520 | 8667 | 2. Glass card deck of models | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 521 | 8683 | 2. Glass card deck of models | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 522 | 8700 | 2. Glass card deck of models | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 523 | 8717 | 2. Glass card deck of models | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 524 | 8733 | 2. Glass card deck of models | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 525 | 8750 | 2. Glass card deck of models | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 526 | 8767 | 2. Glass card deck of models | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 527 | 8783 | 2. Glass card deck of models | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 528 | 8800 | 2. Glass card deck of models | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 529 | 8817 | 2. Glass card deck of models | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 530 | 8833 | 2. Glass card deck of models | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 531 | 8850 | 2. Glass card deck of models | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 532 | 8867 | 2. Glass card deck of models | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 533 | 8883 | 2. Glass card deck of models | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 534 | 8900 | 2. Glass card deck of models | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 535 | 8917 | 2. Glass card deck of models | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 536 | 8933 | 2. Glass card deck of models | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 537 | 8950 | 2. Glass card deck of models | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 538 | 8967 | 2. Glass card deck of models | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 539 | 8983 | 2. Glass card deck of models | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 540 | 9000 | 2. Glass card deck of models | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 541 | 9017 | 2. Glass card deck of models | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 542 | 9033 | 2. Glass card deck of models | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 543 | 9050 | 2. Glass card deck of models | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 544 | 9067 | 2. Glass card deck of models | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 545 | 9083 | 2. Glass card deck of models | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 546 | 9100 | 2. Glass card deck of models | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 547 | 9117 | 2. Glass card deck of models | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 548 | 9133 | 2. Glass card deck of models | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 549 | 9150 | 2. Glass card deck of models | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 550 | 9167 | 2. Glass card deck of models | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 551 | 9183 | 2. Glass card deck of models | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 552 | 9200 | 2. Glass card deck of models | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 553 | 9217 | 2. Glass card deck of models | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 554 | 9233 | 2. Glass card deck of models | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 555 | 9250 | 2. Glass card deck of models | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 556 | 9267 | 2. Glass card deck of models | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 557 | 9283 | 2. Glass card deck of models | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 558 | 9300 | 2. Glass card deck of models | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 559 | 9317 | 2. Glass card deck of models | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 560 | 9333 | 2. Glass card deck of models | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 561 | 9350 | 2. Glass card deck of models | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 562 | 9367 | 2. Glass card deck of models | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 563 | 9383 | 2. Glass card deck of models | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 564 | 9400 | 2. Glass card deck of models | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 565 | 9417 | 2. Glass card deck of models | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 566 | 9433 | 2. Glass card deck of models | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 567 | 9450 | 2. Glass card deck of models | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 568 | 9467 | 2. Glass card deck of models | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 569 | 9483 | 2. Glass card deck of models | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 570 | 9500 | 2. Glass card deck of models | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 571 | 9517 | 2. Glass card deck of models | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 572 | 9533 | 2. Glass card deck of models | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 573 | 9550 | 2. Glass card deck of models | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 574 | 9567 | 2. Glass card deck of models | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 575 | 9583 | 2. Glass card deck of models | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 576 | 9600 | 2. Glass card deck of models | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 577 | 9617 | 2. Glass card deck of models | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 578 | 9633 | 2. Glass card deck of models | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 579 | 9650 | 2. Glass card deck of models | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 580 | 9667 | 2. Glass card deck of models | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 581 | 9683 | 2. Glass card deck of models | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 582 | 9700 | 2. Glass card deck of models | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 583 | 9717 | 2. Glass card deck of models | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 584 | 9733 | 2. Glass card deck of models | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 585 | 9750 | 2. Glass card deck of models | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 586 | 9767 | 2. Glass card deck of models | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 587 | 9783 | 2. Glass card deck of models | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 588 | 9800 | 2. Glass card deck of models | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 589 | 9817 | 2. Glass card deck of models | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 590 | 9833 | 2. Glass card deck of models | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 591 | 9850 | 2. Glass card deck of models | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 592 | 9867 | 2. Glass card deck of models | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 593 | 9883 | 2. Glass card deck of models | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 594 | 9900 | 2. Glass card deck of models | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 595 | 9917 | 2. Glass card deck of models | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 596 | 9933 | 2. Glass card deck of models | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 597 | 9950 | 2. Glass card deck of models | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 598 | 9967 | 2. Glass card deck of models | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 599 | 9983 | 2. Glass card deck of models | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 600 | 10000 | 2. Glass card deck of models | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 601 | 10017 | 2. Glass card deck of models | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 602 | 10033 | 2. Glass card deck of models | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 603 | 10050 | 2. Glass card deck of models | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 604 | 10067 | 2. Glass card deck of models | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 605 | 10083 | 2. Glass card deck of models | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 606 | 10100 | 2. Glass card deck of models | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 607 | 10117 | 2. Glass card deck of models | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 608 | 10133 | 2. Glass card deck of models | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 609 | 10150 | 2. Glass card deck of models | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 610 | 10167 | 2. Glass card deck of models | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 611 | 10183 | 2. Glass card deck of models | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 612 | 10200 | 2. Glass card deck of models | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 613 | 10217 | 2. Glass card deck of models | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 614 | 10233 | 2. Glass card deck of models | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 615 | 10250 | 2. Glass card deck of models | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 616 | 10267 | 2. Glass card deck of models | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 617 | 10283 | 2. Glass card deck of models | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 618 | 10300 | 2. Glass card deck of models | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 619 | 10317 | 2. Glass card deck of models | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 620 | 10333 | 2. Glass card deck of models | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 621 | 10350 | 2. Glass card deck of models | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 622 | 10367 | 2. Glass card deck of models | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 623 | 10383 | 2. Glass card deck of models | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 624 | 10400 | 2. Glass card deck of models | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 625 | 10417 | 2. Glass card deck of models | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 626 | 10433 | 2. Glass card deck of models | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 627 | 10450 | 2. Glass card deck of models | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 628 | 10467 | 2. Glass card deck of models | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 629 | 10483 | 2. Glass card deck of models | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 630 | 10500 | 2. Glass card deck of models | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 631 | 10517 | 2. Glass card deck of models | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 632 | 10533 | 2. Glass card deck of models | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 633 | 10550 | 2. Glass card deck of models | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 634 | 10567 | 2. Glass card deck of models | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 635 | 10583 | 2. Glass card deck of models | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 636 | 10600 | 2. Glass card deck of models | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 637 | 10617 | 2. Glass card deck of models | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 638 | 10633 | 2. Glass card deck of models | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 639 | 10650 | 2. Glass card deck of models | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 640 | 10667 | 2. Glass card deck of models | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 641 | 10683 | 2. Glass card deck of models | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 642 | 10700 | 2. Glass card deck of models | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 643 | 10717 | 2. Glass card deck of models | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 644 | 10733 | 2. Glass card deck of models | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 645 | 10750 | 2. Glass card deck of models | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 646 | 10767 | 2. Glass card deck of models | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 647 | 10783 | 2. Glass card deck of models | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 648 | 10800 | 2. Glass card deck of models | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 649 | 10817 | 2. Glass card deck of models | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 650 | 10833 | 2. Glass card deck of models | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 651 | 10850 | 2. Glass card deck of models | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 652 | 10867 | 2. Glass card deck of models | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 653 | 10883 | 2. Glass card deck of models | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 654 | 10900 | 2. Glass card deck of models | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 655 | 10917 | 2. Glass card deck of models | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 656 | 10933 | 2. Glass card deck of models | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 657 | 10950 | 2. Glass card deck of models | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 658 | 10967 | 2. Glass card deck of models | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 659 | 10983 | 2. Glass card deck of models | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 660 | 11000 | 2. Glass card deck of models | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 661 | 11017 | 2. Glass card deck of models | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 662 | 11033 | 2. Glass card deck of models | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 663 | 11050 | 2. Glass card deck of models | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 664 | 11067 | 2. Glass card deck of models | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 665 | 11083 | 2. Glass card deck of models | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 666 | 11100 | 2. Glass card deck of models | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 667 | 11117 | 2. Glass card deck of models | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 668 | 11133 | 2. Glass card deck of models | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 669 | 11150 | 2. Glass card deck of models | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 670 | 11167 | 2. Glass card deck of models | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 671 | 11183 | 2. Glass card deck of models | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 672 | 11200 | 2. Glass card deck of models | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 673 | 11217 | 2. Glass card deck of models | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 674 | 11233 | 2. Glass card deck of models | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 675 | 11250 | 2. Glass card deck of models | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 676 | 11267 | 2. Glass card deck of models | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 677 | 11283 | 2. Glass card deck of models | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 678 | 11300 | 2. Glass card deck of models | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 679 | 11317 | 2. Glass card deck of models | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 680 | 11333 | 2. Glass card deck of models | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 681 | 11350 | 2. Glass card deck of models | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 682 | 11367 | 2. Glass card deck of models | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 683 | 11383 | 2. Glass card deck of models | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 684 | 11400 | 2. Glass card deck of models | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 685 | 11417 | 2. Glass card deck of models | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 686 | 11433 | 2. Glass card deck of models | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 687 | 11450 | 2. Glass card deck of models | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 688 | 11467 | 2. Glass card deck of models | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 689 | 11483 | 2. Glass card deck of models | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 690 | 11500 | 2. Glass card deck of models | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 691 | 11517 | 2. Glass card deck of models | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 692 | 11533 | 2. Glass card deck of models | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 693 | 11550 | 2. Glass card deck of models | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 694 | 11567 | 2. Glass card deck of models | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 695 | 11583 | 2. Glass card deck of models | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 696 | 11600 | 2. Glass card deck of models | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 697 | 11617 | 2. Glass card deck of models | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 698 | 11633 | 2. Glass card deck of models | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 699 | 11650 | 2. Glass card deck of models | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 700 | 11667 | 2. Glass card deck of models | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 701 | 11683 | 2. Glass card deck of models | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 702 | 11700 | 2. Glass card deck of models | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 703 | 11717 | 2. Glass card deck of models | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 704 | 11733 | 2. Glass card deck of models | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 705 | 11750 | 2. Glass card deck of models | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 706 | 11767 | 2. Glass card deck of models | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 707 | 11783 | 2. Glass card deck of models | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 708 | 11800 | 2. Glass card deck of models | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 709 | 11817 | 2. Glass card deck of models | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 710 | 11833 | 2. Glass card deck of models | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 711 | 11850 | 2. Glass card deck of models | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 712 | 11867 | 2. Glass card deck of models | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 713 | 11883 | 2. Glass card deck of models | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 714 | 11900 | 2. Glass card deck of models | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 715 | 11917 | 2. Glass card deck of models | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 716 | 11933 | 2. Glass card deck of models | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 717 | 11950 | 2. Glass card deck of models | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 718 | 11967 | 2. Glass card deck of models | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 719 | 11983 | 2. Glass card deck of models | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 720 | 12000 | 3. You just need one + logo on tile wall | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 721 | 12017 | 3. You just need one + logo on tile wall | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 722 | 12033 | 3. You just need one + logo on tile wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 723 | 12050 | 3. You just need one + logo on tile wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 724 | 12067 | 3. You just need one + logo on tile wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 725 | 12083 | 3. You just need one + logo on tile wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 726 | 12100 | 3. You just need one + logo on tile wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 727 | 12117 | 3. You just need one + logo on tile wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 728 | 12133 | 3. You just need one + logo on tile wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 729 | 12150 | 3. You just need one + logo on tile wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 730 | 12167 | 3. You just need one + logo on tile wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 731 | 12183 | 3. You just need one + logo on tile wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 732 | 12200 | 3. You just need one + logo on tile wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 733 | 12217 | 3. You just need one + logo on tile wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 734 | 12233 | 3. You just need one + logo on tile wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 735 | 12250 | 3. You just need one + logo on tile wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 736 | 12267 | 3. You just need one + logo on tile wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 737 | 12283 | 3. You just need one + logo on tile wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 738 | 12300 | 3. You just need one + logo on tile wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 739 | 12317 | 3. You just need one + logo on tile wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 740 | 12333 | 3. You just need one + logo on tile wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 741 | 12350 | 3. You just need one + logo on tile wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 742 | 12367 | 3. You just need one + logo on tile wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 743 | 12383 | 3. You just need one + logo on tile wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 744 | 12400 | 3. You just need one + logo on tile wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 745 | 12417 | 3. You just need one + logo on tile wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 746 | 12433 | 3. You just need one + logo on tile wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 747 | 12450 | 3. You just need one + logo on tile wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 748 | 12467 | 3. You just need one + logo on tile wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 749 | 12483 | 3. You just need one + logo on tile wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 750 | 12500 | 3. You just need one + logo on tile wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 751 | 12517 | 3. You just need one + logo on tile wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 752 | 12533 | 3. You just need one + logo on tile wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 753 | 12550 | 3. You just need one + logo on tile wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 754 | 12567 | 3. You just need one + logo on tile wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 755 | 12583 | 3. You just need one + logo on tile wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 756 | 12600 | 3. You just need one + logo on tile wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 757 | 12617 | 3. You just need one + logo on tile wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 758 | 12633 | 3. You just need one + logo on tile wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 759 | 12650 | 3. You just need one + logo on tile wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 760 | 12667 | 3. You just need one + logo on tile wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 761 | 12683 | 3. You just need one + logo on tile wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 762 | 12700 | 3. You just need one + logo on tile wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 763 | 12717 | 3. You just need one + logo on tile wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 764 | 12733 | 3. You just need one + logo on tile wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 765 | 12750 | 3. You just need one + logo on tile wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 766 | 12767 | 3. You just need one + logo on tile wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 767 | 12783 | 3. You just need one + logo on tile wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 768 | 12800 | 3. You just need one + logo on tile wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 769 | 12817 | 3. You just need one + logo on tile wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 770 | 12833 | 3. You just need one + logo on tile wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 771 | 12850 | 3. You just need one + logo on tile wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 772 | 12867 | 3. You just need one + logo on tile wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 773 | 12883 | 3. You just need one + logo on tile wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 774 | 12900 | 3. You just need one + logo on tile wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 775 | 12917 | 3. You just need one + logo on tile wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 776 | 12933 | 3. You just need one + logo on tile wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 777 | 12950 | 3. You just need one + logo on tile wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 778 | 12967 | 3. You just need one + logo on tile wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 779 | 12983 | 3. You just need one + logo on tile wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 780 | 13000 | 3. You just need one + logo on tile wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 781 | 13017 | 3. You just need one + logo on tile wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 782 | 13033 | 3. You just need one + logo on tile wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 783 | 13050 | 3. You just need one + logo on tile wall | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 784 | 13067 | 3. You just need one + logo on tile wall | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 785 | 13083 | 3. You just need one + logo on tile wall | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 786 | 13100 | 3. You just need one + logo on tile wall | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 787 | 13117 | 3. You just need one + logo on tile wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 788 | 13133 | 3. You just need one + logo on tile wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 789 | 13150 | 3. You just need one + logo on tile wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 790 | 13167 | 3. You just need one + logo on tile wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 791 | 13183 | 3. You just need one + logo on tile wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 792 | 13200 | 3. You just need one + logo on tile wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 793 | 13217 | 3. You just need one + logo on tile wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 794 | 13233 | 3. You just need one + logo on tile wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 795 | 13250 | 3. You just need one + logo on tile wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 796 | 13267 | 3. You just need one + logo on tile wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 797 | 13283 | 3. You just need one + logo on tile wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 798 | 13300 | 3. You just need one + logo on tile wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 799 | 13317 | 3. You just need one + logo on tile wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 800 | 13333 | 3. You just need one + logo on tile wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 801 | 13350 | 3. You just need one + logo on tile wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 802 | 13367 | 3. You just need one + logo on tile wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 803 | 13383 | 3. You just need one + logo on tile wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 804 | 13400 | 3. You just need one + logo on tile wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 805 | 13417 | 3. You just need one + logo on tile wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 806 | 13433 | 3. You just need one + logo on tile wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 807 | 13450 | 3. You just need one + logo on tile wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 808 | 13467 | 3. You just need one + logo on tile wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 809 | 13483 | 3. You just need one + logo on tile wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 810 | 13500 | 3. You just need one + logo on tile wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 811 | 13517 | 3. You just need one + logo on tile wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 812 | 13533 | 3. You just need one + logo on tile wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 813 | 13550 | 3. You just need one + logo on tile wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 814 | 13567 | 3. You just need one + logo on tile wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 815 | 13583 | 3. You just need one + logo on tile wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 816 | 13600 | 3. You just need one + logo on tile wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 817 | 13617 | 3. You just need one + logo on tile wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 818 | 13633 | 3. You just need one + logo on tile wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 819 | 13650 | 3. You just need one + logo on tile wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 820 | 13667 | 3. You just need one + logo on tile wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 821 | 13683 | 3. You just need one + logo on tile wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 822 | 13700 | 3. You just need one + logo on tile wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 823 | 13717 | 3. You just need one + logo on tile wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 824 | 13733 | 3. You just need one + logo on tile wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 825 | 13750 | 3. You just need one + logo on tile wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 826 | 13767 | 3. You just need one + logo on tile wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 827 | 13783 | 3. You just need one + logo on tile wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 828 | 13800 | 3. You just need one + logo on tile wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 829 | 13817 | 3. You just need one + logo on tile wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 830 | 13833 | 3. You just need one + logo on tile wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 831 | 13850 | 3. You just need one + logo on tile wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 832 | 13867 | 3. You just need one + logo on tile wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 833 | 13883 | 3. You just need one + logo on tile wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 834 | 13900 | 3. You just need one + logo on tile wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 835 | 13917 | 3. You just need one + logo on tile wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 836 | 13933 | 3. You just need one + logo on tile wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 837 | 13950 | 3. You just need one + logo on tile wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 838 | 13967 | 3. You just need one + logo on tile wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 839 | 13983 | 3. You just need one + logo on tile wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 840 | 14000 | 3. You just need one + logo on tile wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 841 | 14017 | 3. You just need one + logo on tile wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 842 | 14033 | 3. You just need one + logo on tile wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 843 | 14050 | 3. You just need one + logo on tile wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 844 | 14067 | 3. You just need one + logo on tile wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 845 | 14083 | 3. You just need one + logo on tile wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 846 | 14100 | 3. You just need one + logo on tile wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 847 | 14117 | 3. You just need one + logo on tile wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 848 | 14133 | 3. You just need one + logo on tile wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 849 | 14150 | 3. You just need one + logo on tile wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 850 | 14167 | 3. You just need one + logo on tile wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 851 | 14183 | 3. You just need one + logo on tile wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 852 | 14200 | 3. You just need one + logo on tile wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 853 | 14217 | 3. You just need one + logo on tile wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 854 | 14233 | 3. You just need one + logo on tile wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 855 | 14250 | 3. You just need one + logo on tile wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 856 | 14267 | 3. You just need one + logo on tile wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 857 | 14283 | 3. You just need one + logo on tile wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 858 | 14300 | 3. You just need one + logo on tile wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 859 | 14317 | 3. You just need one + logo on tile wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 860 | 14333 | 3. You just need one + logo on tile wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 861 | 14350 | 3. You just need one + logo on tile wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 862 | 14367 | 3. You just need one + logo on tile wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 863 | 14383 | 3. You just need one + logo on tile wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 864 | 14400 | 3. You just need one + logo on tile wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 865 | 14417 | 3. You just need one + logo on tile wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 866 | 14433 | 3. You just need one + logo on tile wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 867 | 14450 | 3. You just need one + logo on tile wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 868 | 14467 | 3. You just need one + logo on tile wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 869 | 14483 | 3. You just need one + logo on tile wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 870 | 14500 | 3. You just need one + logo on tile wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 871 | 14517 | 3. You just need one + logo on tile wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 872 | 14533 | 3. You just need one + logo on tile wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 873 | 14550 | 3. You just need one + logo on tile wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 874 | 14567 | 3. You just need one + logo on tile wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 875 | 14583 | 3. You just need one + logo on tile wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 876 | 14600 | 3. You just need one + logo on tile wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 877 | 14617 | 3. You just need one + logo on tile wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 878 | 14633 | 3. You just need one + logo on tile wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 879 | 14650 | 3. You just need one + logo on tile wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 880 | 14667 | 3. You just need one + logo on tile wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 881 | 14683 | 3. You just need one + logo on tile wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 882 | 14700 | 3. You just need one + logo on tile wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 883 | 14717 | 3. You just need one + logo on tile wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 884 | 14733 | 3. You just need one + logo on tile wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 885 | 14750 | 3. You just need one + logo on tile wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 886 | 14767 | 3. You just need one + logo on tile wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 887 | 14783 | 3. You just need one + logo on tile wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 888 | 14800 | 3. You just need one + logo on tile wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 889 | 14817 | 3. You just need one + logo on tile wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 890 | 14833 | 3. You just need one + logo on tile wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 891 | 14850 | 3. You just need one + logo on tile wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 892 | 14867 | 3. You just need one + logo on tile wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 893 | 14883 | 3. You just need one + logo on tile wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 894 | 14900 | 3. You just need one + logo on tile wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 895 | 14917 | 3. You just need one + logo on tile wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 896 | 14933 | 3. You just need one + logo on tile wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 897 | 14950 | 3. You just need one + logo on tile wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 898 | 14967 | 3. You just need one + logo on tile wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 899 | 14983 | 3. You just need one + logo on tile wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 900 | 15000 | 3. You just need one + logo on tile wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 901 | 15017 | 3. You just need one + logo on tile wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 902 | 15033 | 3. You just need one + logo on tile wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 903 | 15050 | 3. You just need one + logo on tile wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 904 | 15067 | 3. You just need one + logo on tile wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 905 | 15083 | 3. You just need one + logo on tile wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 906 | 15100 | 3. You just need one + logo on tile wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 907 | 15117 | 3. You just need one + logo on tile wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 908 | 15133 | 3. You just need one + logo on tile wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 909 | 15150 | 3. You just need one + logo on tile wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 910 | 15167 | 3. You just need one + logo on tile wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 911 | 15183 | 3. You just need one + logo on tile wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 912 | 15200 | 3. You just need one + logo on tile wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 913 | 15217 | 3. You just need one + logo on tile wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 914 | 15233 | 3. You just need one + logo on tile wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 915 | 15250 | 3. You just need one + logo on tile wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 916 | 15267 | 3. You just need one + logo on tile wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 917 | 15283 | 3. You just need one + logo on tile wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 918 | 15300 | 3. You just need one + logo on tile wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 919 | 15317 | 3. You just need one + logo on tile wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 920 | 15333 | 3. You just need one + logo on tile wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 921 | 15350 | 3. You just need one + logo on tile wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 922 | 15367 | 3. You just need one + logo on tile wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 923 | 15383 | 3. You just need one + logo on tile wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 924 | 15400 | 3. You just need one + logo on tile wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 925 | 15417 | 3. You just need one + logo on tile wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 926 | 15433 | 3. You just need one + logo on tile wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 927 | 15450 | 3. You just need one + logo on tile wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 928 | 15467 | 3. You just need one + logo on tile wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 929 | 15483 | 3. You just need one + logo on tile wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 930 | 15500 | 3. You just need one + logo on tile wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 931 | 15517 | 3. You just need one + logo on tile wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 932 | 15533 | 3. You just need one + logo on tile wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 933 | 15550 | 3. You just need one + logo on tile wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 934 | 15567 | 3. You just need one + logo on tile wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 935 | 15583 | 3. You just need one + logo on tile wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 936 | 15600 | 3. You just need one + logo on tile wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 937 | 15617 | 3. You just need one + logo on tile wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 938 | 15633 | 3. You just need one + logo on tile wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 939 | 15650 | 3. You just need one + logo on tile wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 940 | 15667 | 3. You just need one + logo on tile wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 941 | 15683 | 3. You just need one + logo on tile wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 942 | 15700 | 3. You just need one + logo on tile wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 943 | 15717 | 3. You just need one + logo on tile wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 944 | 15733 | 3. You just need one + logo on tile wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 945 | 15750 | 3. You just need one + logo on tile wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 946 | 15767 | 3. You just need one + logo on tile wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 947 | 15783 | 3. You just need one + logo on tile wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 948 | 15800 | 3. You just need one + logo on tile wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 949 | 15817 | 3. You just need one + logo on tile wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 950 | 15833 | 3. You just need one + logo on tile wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 951 | 15850 | 3. You just need one + logo on tile wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 952 | 15867 | 3. You just need one + logo on tile wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 953 | 15883 | 3. You just need one + logo on tile wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 954 | 15900 | 3. You just need one + logo on tile wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 955 | 15917 | 3. You just need one + logo on tile wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 956 | 15933 | 3. You just need one + logo on tile wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 957 | 15950 | 3. You just need one + logo on tile wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 958 | 15967 | 3. You just need one + logo on tile wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 959 | 15983 | 3. You just need one + logo on tile wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 960 | 16000 | 3. You just need one + logo on tile wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 961 | 16017 | 3. You just need one + logo on tile wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 962 | 16033 | 3. You just need one + logo on tile wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 963 | 16050 | 3. You just need one + logo on tile wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 964 | 16067 | 3. You just need one + logo on tile wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 965 | 16083 | 3. You just need one + logo on tile wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 966 | 16100 | 3. You just need one + logo on tile wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 967 | 16117 | 3. You just need one + logo on tile wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 968 | 16133 | 3. You just need one + logo on tile wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 969 | 16150 | 3. You just need one + logo on tile wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 970 | 16167 | 3. You just need one + logo on tile wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 971 | 16183 | 3. You just need one + logo on tile wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 972 | 16200 | 3. You just need one + logo on tile wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 973 | 16217 | 3. You just need one + logo on tile wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 974 | 16233 | 3. You just need one + logo on tile wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 975 | 16250 | 3. You just need one + logo on tile wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 976 | 16267 | 3. You just need one + logo on tile wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 977 | 16283 | 3. You just need one + logo on tile wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 978 | 16300 | 3. You just need one + logo on tile wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 979 | 16317 | 3. You just need one + logo on tile wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 980 | 16333 | 3. You just need one + logo on tile wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 981 | 16350 | 3. You just need one + logo on tile wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 982 | 16367 | 3. You just need one + logo on tile wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 983 | 16383 | 3. You just need one + logo on tile wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 984 | 16400 | 3. You just need one + logo on tile wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 985 | 16417 | 3. You just need one + logo on tile wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 986 | 16433 | 3. You just need one + logo on tile wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 987 | 16450 | 3. You just need one + logo on tile wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 988 | 16467 | 3. You just need one + logo on tile wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 989 | 16483 | 3. You just need one + logo on tile wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 990 | 16500 | 3. You just need one + logo on tile wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 991 | 16517 | 3. You just need one + logo on tile wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 992 | 16533 | 3. You just need one + logo on tile wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 993 | 16550 | 3. You just need one + logo on tile wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 994 | 16567 | 3. You just need one + logo on tile wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 995 | 16583 | 3. You just need one + logo on tile wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 996 | 16600 | 3. You just need one + logo on tile wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 997 | 16617 | 3. You just need one + logo on tile wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 998 | 16633 | 3. You just need one + logo on tile wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 999 | 16650 | 3. You just need one + logo on tile wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1000 | 16667 | 3. You just need one + logo on tile wall | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1001 | 16683 | 3. You just need one + logo on tile wall | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1002 | 16700 | 3. You just need one + logo on tile wall | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1003 | 16717 | 3. You just need one + logo on tile wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1004 | 16733 | 3. You just need one + logo on tile wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1005 | 16750 | 3. You just need one + logo on tile wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1006 | 16767 | 3. You just need one + logo on tile wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1007 | 16783 | 3. You just need one + logo on tile wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1008 | 16800 | 3. You just need one + logo on tile wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1009 | 16817 | 3. You just need one + logo on tile wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1010 | 16833 | 3. You just need one + logo on tile wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1011 | 16850 | 3. You just need one + logo on tile wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1012 | 16867 | 3. You just need one + logo on tile wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1013 | 16883 | 3. You just need one + logo on tile wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1014 | 16900 | 3. You just need one + logo on tile wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1015 | 16917 | 3. You just need one + logo on tile wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1016 | 16933 | 3. You just need one + logo on tile wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1017 | 16950 | 3. You just need one + logo on tile wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1018 | 16967 | 3. You just need one + logo on tile wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1019 | 16983 | 3. You just need one + logo on tile wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1020 | 17000 | 3. You just need one + logo on tile wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1021 | 17017 | 3. You just need one + logo on tile wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1022 | 17033 | 3. You just need one + logo on tile wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1023 | 17050 | 3. You just need one + logo on tile wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1024 | 17067 | 3. You just need one + logo on tile wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1025 | 17083 | 3. You just need one + logo on tile wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1026 | 17100 | 3. You just need one + logo on tile wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1027 | 17117 | 3. You just need one + logo on tile wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1028 | 17133 | 3. You just need one + logo on tile wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1029 | 17150 | 3. You just need one + logo on tile wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1030 | 17167 | 3. You just need one + logo on tile wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1031 | 17183 | 3. You just need one + logo on tile wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1032 | 17200 | 3. You just need one + logo on tile wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1033 | 17217 | 3. You just need one + logo on tile wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1034 | 17233 | 3. You just need one + logo on tile wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1035 | 17250 | 3. You just need one + logo on tile wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1036 | 17267 | 3. You just need one + logo on tile wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1037 | 17283 | 3. You just need one + logo on tile wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1038 | 17300 | 3. You just need one + logo on tile wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1039 | 17317 | 3. You just need one + logo on tile wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1040 | 17333 | 3. You just need one + logo on tile wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1041 | 17350 | 3. You just need one + logo on tile wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1042 | 17367 | 3. You just need one + logo on tile wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1043 | 17383 | 3. You just need one + logo on tile wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1044 | 17400 | 3. You just need one + logo on tile wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1045 | 17417 | 3. You just need one + logo on tile wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1046 | 17433 | 3. You just need one + logo on tile wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1047 | 17450 | 3. You just need one + logo on tile wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1048 | 17467 | 3. You just need one + logo on tile wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1049 | 17483 | 3. You just need one + logo on tile wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1050 | 17500 | 3. You just need one + logo on tile wall | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1051 | 17517 | 3. You just need one + logo on tile wall | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1052 | 17533 | 3. You just need one + logo on tile wall | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1053 | 17550 | 3. You just need one + logo on tile wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1054 | 17567 | 3. You just need one + logo on tile wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1055 | 17583 | 3. You just need one + logo on tile wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1056 | 17600 | 3. You just need one + logo on tile wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1057 | 17617 | 3. You just need one + logo on tile wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1058 | 17633 | 3. You just need one + logo on tile wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1059 | 17650 | 3. You just need one + logo on tile wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1060 | 17667 | 3. You just need one + logo on tile wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1061 | 17683 | 3. You just need one + logo on tile wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1062 | 17700 | 3. You just need one + logo on tile wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1063 | 17717 | 3. You just need one + logo on tile wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1064 | 17733 | 3. You just need one + logo on tile wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1065 | 17750 | 3. You just need one + logo on tile wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1066 | 17767 | 3. You just need one + logo on tile wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1067 | 17783 | 3. You just need one + logo on tile wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1068 | 17800 | 3. You just need one + logo on tile wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1069 | 17817 | 3. You just need one + logo on tile wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1070 | 17833 | 3. You just need one + logo on tile wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1071 | 17850 | 3. You just need one + logo on tile wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1072 | 17867 | 3. You just need one + logo on tile wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1073 | 17883 | 3. You just need one + logo on tile wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1074 | 17900 | 3. You just need one + logo on tile wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1075 | 17917 | 3. You just need one + logo on tile wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1076 | 17933 | 3. You just need one + logo on tile wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1077 | 17950 | 3. You just need one + logo on tile wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1078 | 17967 | 3. You just need one + logo on tile wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1079 | 17983 | 3. You just need one + logo on tile wall | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1080 | 18000 | 4. Built for 1 purpose / accessible | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1081 | 18017 | 4. Built for 1 purpose / accessible | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1082 | 18033 | 4. Built for 1 purpose / accessible | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1083 | 18050 | 4. Built for 1 purpose / accessible | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1084 | 18067 | 4. Built for 1 purpose / accessible | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1085 | 18083 | 4. Built for 1 purpose / accessible | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1086 | 18100 | 4. Built for 1 purpose / accessible | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1087 | 18117 | 4. Built for 1 purpose / accessible | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1088 | 18133 | 4. Built for 1 purpose / accessible | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1089 | 18150 | 4. Built for 1 purpose / accessible | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1090 | 18167 | 4. Built for 1 purpose / accessible | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1091 | 18183 | 4. Built for 1 purpose / accessible | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1092 | 18200 | 4. Built for 1 purpose / accessible | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1093 | 18217 | 4. Built for 1 purpose / accessible | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1094 | 18233 | 4. Built for 1 purpose / accessible | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1095 | 18250 | 4. Built for 1 purpose / accessible | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1096 | 18267 | 4. Built for 1 purpose / accessible | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1097 | 18283 | 4. Built for 1 purpose / accessible | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1098 | 18300 | 4. Built for 1 purpose / accessible | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1099 | 18317 | 4. Built for 1 purpose / accessible | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1100 | 18333 | 4. Built for 1 purpose / accessible | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1101 | 18350 | 4. Built for 1 purpose / accessible | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1102 | 18367 | 4. Built for 1 purpose / accessible | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1103 | 18383 | 4. Built for 1 purpose / accessible | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1104 | 18400 | 4. Built for 1 purpose / accessible | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1105 | 18417 | 4. Built for 1 purpose / accessible | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1106 | 18433 | 4. Built for 1 purpose / accessible | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1107 | 18450 | 4. Built for 1 purpose / accessible | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1108 | 18467 | 4. Built for 1 purpose / accessible | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1109 | 18483 | 4. Built for 1 purpose / accessible | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1110 | 18500 | 4. Built for 1 purpose / accessible | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1111 | 18517 | 4. Built for 1 purpose / accessible | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1112 | 18533 | 4. Built for 1 purpose / accessible | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1113 | 18550 | 4. Built for 1 purpose / accessible | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1114 | 18567 | 4. Built for 1 purpose / accessible | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1115 | 18583 | 4. Built for 1 purpose / accessible | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1116 | 18600 | 4. Built for 1 purpose / accessible | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1117 | 18617 | 4. Built for 1 purpose / accessible | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1118 | 18633 | 4. Built for 1 purpose / accessible | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1119 | 18650 | 4. Built for 1 purpose / accessible | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1120 | 18667 | 4. Built for 1 purpose / accessible | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1121 | 18683 | 4. Built for 1 purpose / accessible | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1122 | 18700 | 4. Built for 1 purpose / accessible | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1123 | 18717 | 4. Built for 1 purpose / accessible | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1124 | 18733 | 4. Built for 1 purpose / accessible | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1125 | 18750 | 4. Built for 1 purpose / accessible | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1126 | 18767 | 4. Built for 1 purpose / accessible | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1127 | 18783 | 4. Built for 1 purpose / accessible | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1128 | 18800 | 4. Built for 1 purpose / accessible | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1129 | 18817 | 4. Built for 1 purpose / accessible | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1130 | 18833 | 4. Built for 1 purpose / accessible | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1131 | 18850 | 4. Built for 1 purpose / accessible | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1132 | 18867 | 4. Built for 1 purpose / accessible | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1133 | 18883 | 4. Built for 1 purpose / accessible | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1134 | 18900 | 4. Built for 1 purpose / accessible | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1135 | 18917 | 4. Built for 1 purpose / accessible | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1136 | 18933 | 4. Built for 1 purpose / accessible | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1137 | 18950 | 4. Built for 1 purpose / accessible | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1138 | 18967 | 4. Built for 1 purpose / accessible | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1139 | 18983 | 4. Built for 1 purpose / accessible | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1140 | 19000 | 4. Built for 1 purpose / accessible | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1141 | 19017 | 4. Built for 1 purpose / accessible | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1142 | 19033 | 4. Built for 1 purpose / accessible | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1143 | 19050 | 4. Built for 1 purpose / accessible | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1144 | 19067 | 4. Built for 1 purpose / accessible | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1145 | 19083 | 4. Built for 1 purpose / accessible | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1146 | 19100 | 4. Built for 1 purpose / accessible | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1147 | 19117 | 4. Built for 1 purpose / accessible | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1148 | 19133 | 4. Built for 1 purpose / accessible | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1149 | 19150 | 4. Built for 1 purpose / accessible | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1150 | 19167 | 4. Built for 1 purpose / accessible | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1151 | 19183 | 4. Built for 1 purpose / accessible | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1152 | 19200 | 4. Built for 1 purpose / accessible | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1153 | 19217 | 4. Built for 1 purpose / accessible | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1154 | 19233 | 4. Built for 1 purpose / accessible | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1155 | 19250 | 4. Built for 1 purpose / accessible | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1156 | 19267 | 4. Built for 1 purpose / accessible | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1157 | 19283 | 4. Built for 1 purpose / accessible | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1158 | 19300 | 4. Built for 1 purpose / accessible | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1159 | 19317 | 4. Built for 1 purpose / accessible | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1160 | 19333 | 4. Built for 1 purpose / accessible | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1161 | 19350 | 4. Built for 1 purpose / accessible | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1162 | 19367 | 4. Built for 1 purpose / accessible | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1163 | 19383 | 4. Built for 1 purpose / accessible | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1164 | 19400 | 4. Built for 1 purpose / accessible | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1165 | 19417 | 4. Built for 1 purpose / accessible | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1166 | 19433 | 4. Built for 1 purpose / accessible | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1167 | 19450 | 4. Built for 1 purpose / accessible | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1168 | 19467 | 4. Built for 1 purpose / accessible | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1169 | 19483 | 4. Built for 1 purpose / accessible | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1170 | 19500 | 4. Built for 1 purpose / accessible | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1171 | 19517 | 4. Built for 1 purpose / accessible | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1172 | 19533 | 4. Built for 1 purpose / accessible | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1173 | 19550 | 4. Built for 1 purpose / accessible | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1174 | 19567 | 4. Built for 1 purpose / accessible | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1175 | 19583 | 4. Built for 1 purpose / accessible | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1176 | 19600 | 4. Built for 1 purpose / accessible | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1177 | 19617 | 4. Built for 1 purpose / accessible | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1178 | 19633 | 4. Built for 1 purpose / accessible | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1179 | 19650 | 4. Built for 1 purpose / accessible | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1180 | 19667 | 4. Built for 1 purpose / accessible | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1181 | 19683 | 4. Built for 1 purpose / accessible | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1182 | 19700 | 4. Built for 1 purpose / accessible | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1183 | 19717 | 4. Built for 1 purpose / accessible | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1184 | 19733 | 4. Built for 1 purpose / accessible | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1185 | 19750 | 4. Built for 1 purpose / accessible | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1186 | 19767 | 4. Built for 1 purpose / accessible | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1187 | 19783 | 4. Built for 1 purpose / accessible | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1188 | 19800 | 4. Built for 1 purpose / accessible | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1189 | 19817 | 4. Built for 1 purpose / accessible | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1190 | 19833 | 4. Built for 1 purpose / accessible | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1191 | 19850 | 4. Built for 1 purpose / accessible | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1192 | 19867 | 4. Built for 1 purpose / accessible | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1193 | 19883 | 4. Built for 1 purpose / accessible | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1194 | 19900 | 4. Built for 1 purpose / accessible | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1195 | 19917 | 4. Built for 1 purpose / accessible | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1196 | 19933 | 4. Built for 1 purpose / accessible | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1197 | 19950 | 4. Built for 1 purpose / accessible | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1198 | 19967 | 4. Built for 1 purpose / accessible | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1199 | 19983 | 4. Built for 1 purpose / accessible | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1200 | 20000 | 4. Built for 1 purpose / accessible | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1201 | 20017 | 4. Built for 1 purpose / accessible | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1202 | 20033 | 4. Built for 1 purpose / accessible | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1203 | 20050 | 4. Built for 1 purpose / accessible | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1204 | 20067 | 4. Built for 1 purpose / accessible | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1205 | 20083 | 4. Built for 1 purpose / accessible | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1206 | 20100 | 4. Built for 1 purpose / accessible | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1207 | 20117 | 4. Built for 1 purpose / accessible | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1208 | 20133 | 4. Built for 1 purpose / accessible | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1209 | 20150 | 4. Built for 1 purpose / accessible | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1210 | 20167 | 4. Built for 1 purpose / accessible | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1211 | 20183 | 4. Built for 1 purpose / accessible | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1212 | 20200 | 4. Built for 1 purpose / accessible | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1213 | 20217 | 4. Built for 1 purpose / accessible | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1214 | 20233 | 4. Built for 1 purpose / accessible | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1215 | 20250 | 4. Built for 1 purpose / accessible | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1216 | 20267 | 4. Built for 1 purpose / accessible | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1217 | 20283 | 4. Built for 1 purpose / accessible | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1218 | 20300 | 4. Built for 1 purpose / accessible | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1219 | 20317 | 4. Built for 1 purpose / accessible | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1220 | 20333 | 4. Built for 1 purpose / accessible | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1221 | 20350 | 4. Built for 1 purpose / accessible | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1222 | 20367 | 4. Built for 1 purpose / accessible | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1223 | 20383 | 4. Built for 1 purpose / accessible | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1224 | 20400 | 4. Built for 1 purpose / accessible | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1225 | 20417 | 4. Built for 1 purpose / accessible | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1226 | 20433 | 4. Built for 1 purpose / accessible | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1227 | 20450 | 4. Built for 1 purpose / accessible | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1228 | 20467 | 4. Built for 1 purpose / accessible | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1229 | 20483 | 4. Built for 1 purpose / accessible | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1230 | 20500 | 4. Built for 1 purpose / accessible | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1231 | 20517 | 4. Built for 1 purpose / accessible | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1232 | 20533 | 4. Built for 1 purpose / accessible | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1233 | 20550 | 4. Built for 1 purpose / accessible | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1234 | 20567 | 4. Built for 1 purpose / accessible | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1235 | 20583 | 4. Built for 1 purpose / accessible | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1236 | 20600 | 4. Built for 1 purpose / accessible | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1237 | 20617 | 4. Built for 1 purpose / accessible | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1238 | 20633 | 4. Built for 1 purpose / accessible | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1239 | 20650 | 4. Built for 1 purpose / accessible | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1240 | 20667 | 4. Built for 1 purpose / accessible | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1241 | 20683 | 4. Built for 1 purpose / accessible | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1242 | 20700 | 4. Built for 1 purpose / accessible | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1243 | 20717 | 4. Built for 1 purpose / accessible | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1244 | 20733 | 4. Built for 1 purpose / accessible | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1245 | 20750 | 4. Built for 1 purpose / accessible | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1246 | 20767 | 4. Built for 1 purpose / accessible | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1247 | 20783 | 4. Built for 1 purpose / accessible | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1248 | 20800 | 4. Built for 1 purpose / accessible | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1249 | 20817 | 4. Built for 1 purpose / accessible | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1250 | 20833 | 4. Built for 1 purpose / accessible | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1251 | 20850 | 4. Built for 1 purpose / accessible | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1252 | 20867 | 4. Built for 1 purpose / accessible | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1253 | 20883 | 4. Built for 1 purpose / accessible | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1254 | 20900 | 4. Built for 1 purpose / accessible | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1255 | 20917 | 4. Built for 1 purpose / accessible | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1256 | 20933 | 4. Built for 1 purpose / accessible | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1257 | 20950 | 4. Built for 1 purpose / accessible | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1258 | 20967 | 4. Built for 1 purpose / accessible | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1259 | 20983 | 4. Built for 1 purpose / accessible | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1260 | 21000 | 4. Built for 1 purpose / accessible | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1261 | 21017 | 4. Built for 1 purpose / accessible | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1262 | 21033 | 4. Built for 1 purpose / accessible | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1263 | 21050 | 4. Built for 1 purpose / accessible | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1264 | 21067 | 4. Built for 1 purpose / accessible | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1265 | 21083 | 4. Built for 1 purpose / accessible | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1266 | 21100 | 4. Built for 1 purpose / accessible | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1267 | 21117 | 4. Built for 1 purpose / accessible | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1268 | 21133 | 4. Built for 1 purpose / accessible | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1269 | 21150 | 4. Built for 1 purpose / accessible | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1270 | 21167 | 4. Built for 1 purpose / accessible | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1271 | 21183 | 4. Built for 1 purpose / accessible | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1272 | 21200 | 4. Built for 1 purpose / accessible | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1273 | 21217 | 4. Built for 1 purpose / accessible | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1274 | 21233 | 4. Built for 1 purpose / accessible | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1275 | 21250 | 4. Built for 1 purpose / accessible | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1276 | 21267 | 4. Built for 1 purpose / accessible | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1277 | 21283 | 4. Built for 1 purpose / accessible | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1278 | 21300 | 4. Built for 1 purpose / accessible | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1279 | 21317 | 4. Built for 1 purpose / accessible | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1280 | 21333 | 4. Built for 1 purpose / accessible | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1281 | 21350 | 4. Built for 1 purpose / accessible | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1282 | 21367 | 4. Built for 1 purpose / accessible | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1283 | 21383 | 4. Built for 1 purpose / accessible | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1284 | 21400 | 4. Built for 1 purpose / accessible | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1285 | 21417 | 4. Built for 1 purpose / accessible | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1286 | 21433 | 4. Built for 1 purpose / accessible | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1287 | 21450 | 4. Built for 1 purpose / accessible | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1288 | 21467 | 4. Built for 1 purpose / accessible | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1289 | 21483 | 4. Built for 1 purpose / accessible | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1290 | 21500 | 4. Built for 1 purpose / accessible | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1291 | 21517 | 4. Built for 1 purpose / accessible | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1292 | 21533 | 4. Built for 1 purpose / accessible | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1293 | 21550 | 4. Built for 1 purpose / accessible | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1294 | 21567 | 4. Built for 1 purpose / accessible | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1295 | 21583 | 4. Built for 1 purpose / accessible | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1296 | 21600 | 4. Built for 1 purpose / accessible | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1297 | 21617 | 4. Built for 1 purpose / accessible | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1298 | 21633 | 4. Built for 1 purpose / accessible | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1299 | 21650 | 4. Built for 1 purpose / accessible | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1300 | 21667 | 4. Built for 1 purpose / accessible | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1301 | 21683 | 4. Built for 1 purpose / accessible | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1302 | 21700 | 4. Built for 1 purpose / accessible | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1303 | 21717 | 4. Built for 1 purpose / accessible | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1304 | 21733 | 4. Built for 1 purpose / accessible | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1305 | 21750 | 4. Built for 1 purpose / accessible | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1306 | 21767 | 4. Built for 1 purpose / accessible | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1307 | 21783 | 4. Built for 1 purpose / accessible | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1308 | 21800 | 4. Built for 1 purpose / accessible | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1309 | 21817 | 4. Built for 1 purpose / accessible | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1310 | 21833 | 4. Built for 1 purpose / accessible | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1311 | 21850 | 4. Built for 1 purpose / accessible | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1312 | 21867 | 4. Built for 1 purpose / accessible | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1313 | 21883 | 4. Built for 1 purpose / accessible | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1314 | 21900 | 4. Built for 1 purpose / accessible | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1315 | 21917 | 4. Built for 1 purpose / accessible | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1316 | 21933 | 4. Built for 1 purpose / accessible | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1317 | 21950 | 4. Built for 1 purpose / accessible | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1318 | 21967 | 4. Built for 1 purpose / accessible | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1319 | 21983 | 4. Built for 1 purpose / accessible | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1320 | 22000 | 4. Built for 1 purpose / accessible | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1321 | 22017 | 4. Built for 1 purpose / accessible | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1322 | 22033 | 4. Built for 1 purpose / accessible | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1323 | 22050 | 4. Built for 1 purpose / accessible | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1324 | 22067 | 4. Built for 1 purpose / accessible | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1325 | 22083 | 4. Built for 1 purpose / accessible | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1326 | 22100 | 4. Built for 1 purpose / accessible | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1327 | 22117 | 4. Built for 1 purpose / accessible | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1328 | 22133 | 4. Built for 1 purpose / accessible | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1329 | 22150 | 4. Built for 1 purpose / accessible | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1330 | 22167 | 4. Built for 1 purpose / accessible | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1331 | 22183 | 4. Built for 1 purpose / accessible | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1332 | 22200 | 4. Built for 1 purpose / accessible | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1333 | 22217 | 4. Built for 1 purpose / accessible | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1334 | 22233 | 4. Built for 1 purpose / accessible | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1335 | 22250 | 4. Built for 1 purpose / accessible | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1336 | 22267 | 4. Built for 1 purpose / accessible | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1337 | 22283 | 4. Built for 1 purpose / accessible | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1338 | 22300 | 4. Built for 1 purpose / accessible | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1339 | 22317 | 4. Built for 1 purpose / accessible | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1340 | 22333 | 4. Built for 1 purpose / accessible | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1341 | 22350 | 4. Built for 1 purpose / accessible | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1342 | 22367 | 4. Built for 1 purpose / accessible | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1343 | 22383 | 4. Built for 1 purpose / accessible | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1344 | 22400 | 4. Built for 1 purpose / accessible | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1345 | 22417 | 4. Built for 1 purpose / accessible | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1346 | 22433 | 4. Built for 1 purpose / accessible | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1347 | 22450 | 4. Built for 1 purpose / accessible | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1348 | 22467 | 4. Built for 1 purpose / accessible | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1349 | 22483 | 4. Built for 1 purpose / accessible | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1350 | 22500 | 4. Built for 1 purpose / accessible | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1351 | 22517 | 4. Built for 1 purpose / accessible | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1352 | 22533 | 4. Built for 1 purpose / accessible | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1353 | 22550 | 4. Built for 1 purpose / accessible | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1354 | 22567 | 4. Built for 1 purpose / accessible | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1355 | 22583 | 4. Built for 1 purpose / accessible | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1356 | 22600 | 4. Built for 1 purpose / accessible | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1357 | 22617 | 4. Built for 1 purpose / accessible | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1358 | 22633 | 4. Built for 1 purpose / accessible | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1359 | 22650 | 4. Built for 1 purpose / accessible | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1360 | 22667 | 4. Built for 1 purpose / accessible | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1361 | 22683 | 4. Built for 1 purpose / accessible | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1362 | 22700 | 4. Built for 1 purpose / accessible | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1363 | 22717 | 4. Built for 1 purpose / accessible | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1364 | 22733 | 4. Built for 1 purpose / accessible | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1365 | 22750 | 4. Built for 1 purpose / accessible | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1366 | 22767 | 4. Built for 1 purpose / accessible | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1367 | 22783 | 4. Built for 1 purpose / accessible | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1368 | 22800 | 4. Built for 1 purpose / accessible | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1369 | 22817 | 4. Built for 1 purpose / accessible | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1370 | 22833 | 4. Built for 1 purpose / accessible | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1371 | 22850 | 4. Built for 1 purpose / accessible | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1372 | 22867 | 4. Built for 1 purpose / accessible | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1373 | 22883 | 4. Built for 1 purpose / accessible | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1374 | 22900 | 4. Built for 1 purpose / accessible | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1375 | 22917 | 4. Built for 1 purpose / accessible | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1376 | 22933 | 4. Built for 1 purpose / accessible | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1377 | 22950 | 4. Built for 1 purpose / accessible | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1378 | 22967 | 4. Built for 1 purpose / accessible | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1379 | 22983 | 4. Built for 1 purpose / accessible | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1380 | 23000 | 4. Built for 1 purpose / accessible | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1381 | 23017 | 4. Built for 1 purpose / accessible | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1382 | 23033 | 4. Built for 1 purpose / accessible | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1383 | 23050 | 4. Built for 1 purpose / accessible | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1384 | 23067 | 4. Built for 1 purpose / accessible | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1385 | 23083 | 4. Built for 1 purpose / accessible | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1386 | 23100 | 4. Built for 1 purpose / accessible | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1387 | 23117 | 4. Built for 1 purpose / accessible | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1388 | 23133 | 4. Built for 1 purpose / accessible | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1389 | 23150 | 4. Built for 1 purpose / accessible | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1390 | 23167 | 4. Built for 1 purpose / accessible | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1391 | 23183 | 4. Built for 1 purpose / accessible | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1392 | 23200 | 4. Built for 1 purpose / accessible | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1393 | 23217 | 4. Built for 1 purpose / accessible | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1394 | 23233 | 4. Built for 1 purpose / accessible | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1395 | 23250 | 4. Built for 1 purpose / accessible | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1396 | 23267 | 4. Built for 1 purpose / accessible | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1397 | 23283 | 4. Built for 1 purpose / accessible | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1398 | 23300 | 4. Built for 1 purpose / accessible | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1399 | 23317 | 4. Built for 1 purpose / accessible | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1400 | 23333 | 4. Built for 1 purpose / accessible | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1401 | 23350 | 4. Built for 1 purpose / accessible | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1402 | 23367 | 4. Built for 1 purpose / accessible | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1403 | 23383 | 4. Built for 1 purpose / accessible | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1404 | 23400 | 4. Built for 1 purpose / accessible | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1405 | 23417 | 4. Built for 1 purpose / accessible | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1406 | 23433 | 4. Built for 1 purpose / accessible | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1407 | 23450 | 4. Built for 1 purpose / accessible | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1408 | 23467 | 4. Built for 1 purpose / accessible | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1409 | 23483 | 4. Built for 1 purpose / accessible | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1410 | 23500 | 4. Built for 1 purpose / accessible | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1411 | 23517 | 4. Built for 1 purpose / accessible | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1412 | 23533 | 4. Built for 1 purpose / accessible | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1413 | 23550 | 4. Built for 1 purpose / accessible | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1414 | 23567 | 4. Built for 1 purpose / accessible | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1415 | 23583 | 4. Built for 1 purpose / accessible | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1416 | 23600 | 4. Built for 1 purpose / accessible | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1417 | 23617 | 4. Built for 1 purpose / accessible | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1418 | 23633 | 4. Built for 1 purpose / accessible | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1419 | 23650 | 4. Built for 1 purpose / accessible | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1420 | 23667 | 4. Built for 1 purpose / accessible | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1421 | 23683 | 4. Built for 1 purpose / accessible | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1422 | 23700 | 4. Built for 1 purpose / accessible | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1423 | 23717 | 4. Built for 1 purpose / accessible | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1424 | 23733 | 4. Built for 1 purpose / accessible | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1425 | 23750 | 4. Built for 1 purpose / accessible | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1426 | 23767 | 4. Built for 1 purpose / accessible | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1427 | 23783 | 4. Built for 1 purpose / accessible | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1428 | 23800 | 4. Built for 1 purpose / accessible | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1429 | 23817 | 4. Built for 1 purpose / accessible | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1430 | 23833 | 4. Built for 1 purpose / accessible | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1431 | 23850 | 4. Built for 1 purpose / accessible | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1432 | 23867 | 4. Built for 1 purpose / accessible | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1433 | 23883 | 4. Built for 1 purpose / accessible | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1434 | 23900 | 4. Built for 1 purpose / accessible | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1435 | 23917 | 4. Built for 1 purpose / accessible | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1436 | 23933 | 4. Built for 1 purpose / accessible | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1437 | 23950 | 4. Built for 1 purpose / accessible | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1438 | 23967 | 4. Built for 1 purpose / accessible | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1439 | 23983 | 4. Built for 1 purpose / accessible | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1440 | 24000 | 4. Built for 1 purpose / accessible | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1441 | 24017 | 4. Built for 1 purpose / accessible | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1442 | 24033 | 4. Built for 1 purpose / accessible | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1443 | 24050 | 4. Built for 1 purpose / accessible | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1444 | 24067 | 4. Built for 1 purpose / accessible | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1445 | 24083 | 4. Built for 1 purpose / accessible | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1446 | 24100 | 4. Built for 1 purpose / accessible | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1447 | 24117 | 4. Built for 1 purpose / accessible | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1448 | 24133 | 4. Built for 1 purpose / accessible | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1449 | 24150 | 4. Built for 1 purpose / accessible | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1450 | 24167 | 4. Built for 1 purpose / accessible | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1451 | 24183 | 4. Built for 1 purpose / accessible | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1452 | 24200 | 4. Built for 1 purpose / accessible | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1453 | 24217 | 4. Built for 1 purpose / accessible | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1454 | 24233 | 4. Built for 1 purpose / accessible | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1455 | 24250 | 4. Built for 1 purpose / accessible | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1456 | 24267 | 4. Built for 1 purpose / accessible | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1457 | 24283 | 4. Built for 1 purpose / accessible | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1458 | 24300 | 4. Built for 1 purpose / accessible | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1459 | 24317 | 4. Built for 1 purpose / accessible | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1460 | 24333 | 4. Built for 1 purpose / accessible | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1461 | 24350 | 4. Built for 1 purpose / accessible | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1462 | 24367 | 4. Built for 1 purpose / accessible | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1463 | 24383 | 4. Built for 1 purpose / accessible | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1464 | 24400 | 4. Built for 1 purpose / accessible | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1465 | 24417 | 4. Built for 1 purpose / accessible | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1466 | 24433 | 4. Built for 1 purpose / accessible | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1467 | 24450 | 4. Built for 1 purpose / accessible | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1468 | 24467 | 4. Built for 1 purpose / accessible | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1469 | 24483 | 4. Built for 1 purpose / accessible | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1470 | 24500 | 4. Built for 1 purpose / accessible | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1471 | 24517 | 4. Built for 1 purpose / accessible | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1472 | 24533 | 4. Built for 1 purpose / accessible | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1473 | 24550 | 4. Built for 1 purpose / accessible | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1474 | 24567 | 4. Built for 1 purpose / accessible | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1475 | 24583 | 4. Built for 1 purpose / accessible | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1476 | 24600 | 4. Built for 1 purpose / accessible | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1477 | 24617 | 4. Built for 1 purpose / accessible | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1478 | 24633 | 4. Built for 1 purpose / accessible | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1479 | 24650 | 4. Built for 1 purpose / accessible | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1480 | 24667 | 4. Built for 1 purpose / accessible | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1481 | 24683 | 4. Built for 1 purpose / accessible | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1482 | 24700 | 4. Built for 1 purpose / accessible | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1483 | 24717 | 4. Built for 1 purpose / accessible | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1484 | 24733 | 4. Built for 1 purpose / accessible | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1485 | 24750 | 4. Built for 1 purpose / accessible | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1486 | 24767 | 4. Built for 1 purpose / accessible | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1487 | 24783 | 4. Built for 1 purpose / accessible | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1488 | 24800 | 4. Built for 1 purpose / accessible | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1489 | 24817 | 4. Built for 1 purpose / accessible | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1490 | 24833 | 4. Built for 1 purpose / accessible | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1491 | 24850 | 4. Built for 1 purpose / accessible | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1492 | 24867 | 4. Built for 1 purpose / accessible | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1493 | 24883 | 4. Built for 1 purpose / accessible | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1494 | 24900 | 4. Built for 1 purpose / accessible | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1495 | 24917 | 4. Built for 1 purpose / accessible | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1496 | 24933 | 4. Built for 1 purpose / accessible | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1497 | 24950 | 4. Built for 1 purpose / accessible | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1498 | 24967 | 4. Built for 1 purpose / accessible | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1499 | 24983 | 4. Built for 1 purpose / accessible | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1500 | 25000 | 4. Built for 1 purpose / accessible | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1501 | 25017 | 4. Built for 1 purpose / accessible | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1502 | 25033 | 4. Built for 1 purpose / accessible | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1503 | 25050 | 4. Built for 1 purpose / accessible | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1504 | 25067 | 4. Built for 1 purpose / accessible | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1505 | 25083 | 4. Built for 1 purpose / accessible | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1506 | 25100 | 4. Built for 1 purpose / accessible | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1507 | 25117 | 4. Built for 1 purpose / accessible | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1508 | 25133 | 4. Built for 1 purpose / accessible | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1509 | 25150 | 4. Built for 1 purpose / accessible | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1510 | 25167 | 4. Built for 1 purpose / accessible | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1511 | 25183 | 4. Built for 1 purpose / accessible | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1512 | 25200 | 4. Built for 1 purpose / accessible | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1513 | 25217 | 4. Built for 1 purpose / accessible | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1514 | 25233 | 4. Built for 1 purpose / accessible | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1515 | 25250 | 4. Built for 1 purpose / accessible | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1516 | 25267 | 4. Built for 1 purpose / accessible | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1517 | 25283 | 4. Built for 1 purpose / accessible | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1518 | 25300 | 4. Built for 1 purpose / accessible | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1519 | 25317 | 4. Built for 1 purpose / accessible | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1520 | 25333 | 4. Built for 1 purpose / accessible | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1521 | 25350 | 4. Built for 1 purpose / accessible | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1522 | 25367 | 4. Built for 1 purpose / accessible | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1523 | 25383 | 4. Built for 1 purpose / accessible | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1524 | 25400 | 4. Built for 1 purpose / accessible | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1525 | 25417 | 4. Built for 1 purpose / accessible | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1526 | 25433 | 4. Built for 1 purpose / accessible | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1527 | 25450 | 4. Built for 1 purpose / accessible | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1528 | 25467 | 4. Built for 1 purpose / accessible | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1529 | 25483 | 4. Built for 1 purpose / accessible | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1530 | 25500 | 4. Built for 1 purpose / accessible | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1531 | 25517 | 4. Built for 1 purpose / accessible | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1532 | 25533 | 4. Built for 1 purpose / accessible | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1533 | 25550 | 4. Built for 1 purpose / accessible | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1534 | 25567 | 4. Built for 1 purpose / accessible | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1535 | 25583 | 4. Built for 1 purpose / accessible | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1536 | 25600 | 4. Built for 1 purpose / accessible | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1537 | 25617 | 4. Built for 1 purpose / accessible | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1538 | 25633 | 4. Built for 1 purpose / accessible | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1539 | 25650 | 4. Built for 1 purpose / accessible | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1540 | 25667 | 4. Built for 1 purpose / accessible | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1541 | 25683 | 4. Built for 1 purpose / accessible | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1542 | 25700 | 4. Built for 1 purpose / accessible | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1543 | 25717 | 4. Built for 1 purpose / accessible | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1544 | 25733 | 4. Built for 1 purpose / accessible | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1545 | 25750 | 4. Built for 1 purpose / accessible | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1546 | 25767 | 4. Built for 1 purpose / accessible | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1547 | 25783 | 4. Built for 1 purpose / accessible | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1548 | 25800 | 4. Built for 1 purpose / accessible | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1549 | 25817 | 4. Built for 1 purpose / accessible | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1550 | 25833 | 4. Built for 1 purpose / accessible | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1551 | 25850 | 4. Built for 1 purpose / accessible | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1552 | 25867 | 4. Built for 1 purpose / accessible | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1553 | 25883 | 4. Built for 1 purpose / accessible | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1554 | 25900 | 4. Built for 1 purpose / accessible | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1555 | 25917 | 4. Built for 1 purpose / accessible | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1556 | 25933 | 4. Built for 1 purpose / accessible | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1557 | 25950 | 4. Built for 1 purpose / accessible | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1558 | 25967 | 4. Built for 1 purpose / accessible | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1559 | 25983 | 4. Built for 1 purpose / accessible | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1560 | 26000 | 4. Built for 1 purpose / accessible | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1561 | 26017 | 4. Built for 1 purpose / accessible | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1562 | 26033 | 4. Built for 1 purpose / accessible | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1563 | 26050 | 4. Built for 1 purpose / accessible | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1564 | 26067 | 4. Built for 1 purpose / accessible | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1565 | 26083 | 4. Built for 1 purpose / accessible | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1566 | 26100 | 4. Built for 1 purpose / accessible | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1567 | 26117 | 4. Built for 1 purpose / accessible | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1568 | 26133 | 4. Built for 1 purpose / accessible | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1569 | 26150 | 4. Built for 1 purpose / accessible | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1570 | 26167 | 4. Built for 1 purpose / accessible | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1571 | 26183 | 4. Built for 1 purpose / accessible | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1572 | 26200 | 4. Built for 1 purpose / accessible | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1573 | 26217 | 4. Built for 1 purpose / accessible | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1574 | 26233 | 4. Built for 1 purpose / accessible | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1575 | 26250 | 4. Built for 1 purpose / accessible | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1576 | 26267 | 4. Built for 1 purpose / accessible | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1577 | 26283 | 4. Built for 1 purpose / accessible | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1578 | 26300 | 4. Built for 1 purpose / accessible | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1579 | 26317 | 4. Built for 1 purpose / accessible | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1580 | 26333 | 4. Built for 1 purpose / accessible | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1581 | 26350 | 4. Built for 1 purpose / accessible | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1582 | 26367 | 4. Built for 1 purpose / accessible | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1583 | 26383 | 4. Built for 1 purpose / accessible | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1584 | 26400 | 4. Built for 1 purpose / accessible | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1585 | 26417 | 4. Built for 1 purpose / accessible | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1586 | 26433 | 4. Built for 1 purpose / accessible | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1587 | 26450 | 4. Built for 1 purpose / accessible | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1588 | 26467 | 4. Built for 1 purpose / accessible | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1589 | 26483 | 4. Built for 1 purpose / accessible | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1590 | 26500 | 5. Chat demo: beam chain | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1591 | 26517 | 5. Chat demo: beam chain | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1592 | 26533 | 5. Chat demo: beam chain | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1593 | 26550 | 5. Chat demo: beam chain | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1594 | 26567 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1595 | 26583 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1596 | 26600 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1597 | 26617 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1598 | 26633 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1599 | 26650 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1600 | 26667 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1601 | 26683 | 5. Chat demo: beam chain | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1602 | 26700 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1603 | 26717 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1604 | 26733 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1605 | 26750 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1606 | 26767 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1607 | 26783 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1608 | 26800 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1609 | 26817 | 5. Chat demo: beam chain | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1610 | 26833 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1611 | 26850 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1612 | 26867 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1613 | 26883 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1614 | 26900 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1615 | 26917 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1616 | 26933 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1617 | 26950 | 5. Chat demo: beam chain | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1618 | 26967 | 5. Chat demo: beam chain | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1619 | 26983 | 5. Chat demo: beam chain | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1620 | 27000 | 5. Chat demo: beam chain | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1621 | 27017 | 5. Chat demo: beam chain | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1622 | 27033 | 5. Chat demo: beam chain | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1623 | 27050 | 5. Chat demo: beam chain | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1624 | 27067 | 5. Chat demo: beam chain | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1625 | 27083 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1626 | 27100 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1627 | 27117 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1628 | 27133 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1629 | 27150 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1630 | 27167 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1631 | 27183 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1632 | 27200 | 5. Chat demo: beam chain | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1633 | 27217 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1634 | 27233 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1635 | 27250 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1636 | 27267 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1637 | 27283 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1638 | 27300 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1639 | 27317 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1640 | 27333 | 5. Chat demo: beam chain | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1641 | 27350 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1642 | 27367 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1643 | 27383 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1644 | 27400 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1645 | 27417 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1646 | 27433 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1647 | 27450 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1648 | 27467 | 5. Chat demo: beam chain | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1649 | 27483 | 5. Chat demo: beam chain | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1650 | 27500 | 5. Chat demo: beam chain | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1651 | 27517 | 5. Chat demo: beam chain | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1652 | 27533 | 5. Chat demo: beam chain | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1653 | 27550 | 5. Chat demo: beam chain | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1654 | 27567 | 5. Chat demo: beam chain | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1655 | 27583 | 5. Chat demo: beam chain | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1656 | 27600 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1657 | 27617 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1658 | 27633 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1659 | 27650 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1660 | 27667 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1661 | 27683 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1662 | 27700 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1663 | 27717 | 5. Chat demo: beam chain | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1664 | 27733 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1665 | 27750 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1666 | 27767 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1667 | 27783 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1668 | 27800 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1669 | 27817 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1670 | 27833 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1671 | 27850 | 5. Chat demo: beam chain | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1672 | 27867 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1673 | 27883 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1674 | 27900 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1675 | 27917 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1676 | 27933 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1677 | 27950 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1678 | 27967 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1679 | 27983 | 5. Chat demo: beam chain | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1680 | 28000 | 5. Chat demo: beam chain | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1681 | 28017 | 5. Chat demo: beam chain | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1682 | 28033 | 5. Chat demo: beam chain | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1683 | 28050 | 5. Chat demo: beam chain | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1684 | 28067 | 5. Chat demo: beam chain | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1685 | 28083 | 5. Chat demo: beam chain | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1686 | 28100 | 5. Chat demo: beam chain | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1687 | 28117 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1688 | 28133 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1689 | 28150 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1690 | 28167 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1691 | 28183 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1692 | 28200 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1693 | 28217 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1694 | 28233 | 5. Chat demo: beam chain | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1695 | 28250 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1696 | 28267 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1697 | 28283 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1698 | 28300 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1699 | 28317 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1700 | 28333 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1701 | 28350 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1702 | 28367 | 5. Chat demo: beam chain | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1703 | 28383 | 5. Chat demo: beam chain | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1704 | 28400 | 5. Chat demo: beam chain | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1705 | 28417 | 5. Chat demo: beam chain | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1706 | 28433 | 5. Chat demo: beam chain | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1707 | 28450 | 5. Chat demo: beam chain | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1708 | 28467 | 5. Chat demo: beam chain | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1709 | 28483 | 5. Chat demo: beam chain | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1710 | 28500 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1711 | 28517 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1712 | 28533 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1713 | 28550 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1714 | 28567 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1715 | 28583 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1716 | 28600 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1717 | 28617 | 5. Chat demo: beam chain | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1718 | 28633 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1719 | 28650 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1720 | 28667 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1721 | 28683 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1722 | 28700 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1723 | 28717 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1724 | 28733 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1725 | 28750 | 5. Chat demo: beam chain | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1726 | 28767 | 5. Chat demo: beam chain | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1727 | 28783 | 5. Chat demo: beam chain | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1728 | 28800 | 5. Chat demo: beam chain | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1729 | 28817 | 5. Chat demo: beam chain | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1730 | 28833 | 5. Chat demo: beam chain | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1731 | 28850 | 5. Chat demo: beam chain | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1732 | 28867 | 5. Chat demo: beam chain | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1733 | 28883 | 5. Chat demo: beam chain | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1734 | 28900 | 5. Chat demo: beam chain | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1735 | 28917 | 5. Chat demo: beam chain | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1736 | 28933 | 5. Chat demo: beam chain | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1737 | 28950 | 5. Chat demo: beam chain | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1738 | 28967 | 5. Chat demo: beam chain | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1739 | 28983 | 5. Chat demo: beam chain | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1740 | 29000 | 5. Chat demo: beam chain | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1741 | 29017 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1742 | 29033 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1743 | 29050 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1744 | 29067 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1745 | 29083 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1746 | 29100 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1747 | 29117 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1748 | 29133 | 5. Chat demo: beam chain | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1749 | 29150 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1750 | 29167 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1751 | 29183 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1752 | 29200 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1753 | 29217 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1754 | 29233 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1755 | 29250 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1756 | 29267 | 5. Chat demo: beam chain | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1757 | 29283 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1758 | 29300 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1759 | 29317 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1760 | 29333 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1761 | 29350 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1762 | 29367 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1763 | 29383 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1764 | 29400 | 5. Chat demo: beam chain | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1765 | 29417 | 5. Chat demo: beam chain | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1766 | 29433 | 5. Chat demo: beam chain | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1767 | 29450 | 5. Chat demo: beam chain | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1768 | 29467 | 5. Chat demo: beam chain | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1769 | 29483 | 5. Chat demo: beam chain | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1770 | 29500 | 5. Chat demo: beam chain | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1771 | 29517 | 5. Chat demo: beam chain | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1772 | 29533 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1773 | 29550 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1774 | 29567 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1775 | 29583 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1776 | 29600 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1777 | 29617 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1778 | 29633 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1779 | 29650 | 5. Chat demo: beam chain | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1780 | 29667 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1781 | 29683 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1782 | 29700 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1783 | 29717 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1784 | 29733 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1785 | 29750 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1786 | 29767 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1787 | 29783 | 5. Chat demo: beam chain | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1788 | 29800 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1789 | 29817 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1790 | 29833 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1791 | 29850 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1792 | 29867 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1793 | 29883 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1794 | 29900 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1795 | 29917 | 5. Chat demo: beam chain | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1796 | 29933 | 5. Chat demo: beam chain | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1797 | 29950 | 5. Chat demo: beam chain | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1798 | 29967 | 5. Chat demo: beam chain | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1799 | 29983 | 5. Chat demo: beam chain | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1800 | 30000 | 5. Chat demo: beam chain | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1801 | 30017 | 5. Chat demo: beam chain | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1802 | 30033 | 5. Chat demo: beam chain | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1803 | 30050 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1804 | 30067 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1805 | 30083 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1806 | 30100 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1807 | 30117 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1808 | 30133 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1809 | 30150 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1810 | 30167 | 5. Chat demo: beam chain | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1811 | 30183 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1812 | 30200 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1813 | 30217 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1814 | 30233 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1815 | 30250 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1816 | 30267 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1817 | 30283 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1818 | 30300 | 5. Chat demo: beam chain | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1819 | 30317 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1820 | 30333 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1821 | 30350 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1822 | 30367 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1823 | 30383 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1824 | 30400 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1825 | 30417 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1826 | 30433 | 5. Chat demo: beam chain | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1827 | 30450 | 5. Chat demo: beam chain | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1828 | 30467 | 5. Chat demo: beam chain | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1829 | 30483 | 5. Chat demo: beam chain | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1830 | 30500 | 5. Chat demo: beam chain | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1831 | 30517 | 5. Chat demo: beam chain | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1832 | 30533 | 5. Chat demo: beam chain | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1833 | 30550 | 5. Chat demo: beam chain | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1834 | 30567 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1835 | 30583 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1836 | 30600 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1837 | 30617 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1838 | 30633 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1839 | 30650 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1840 | 30667 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1841 | 30683 | 5. Chat demo: beam chain | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1842 | 30700 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1843 | 30717 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1844 | 30733 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1845 | 30750 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1846 | 30767 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1847 | 30783 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1848 | 30800 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1849 | 30817 | 5. Chat demo: beam chain | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1850 | 30833 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1851 | 30850 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1852 | 30867 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1853 | 30883 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1854 | 30900 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1855 | 30917 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1856 | 30933 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1857 | 30950 | 5. Chat demo: beam chain | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1858 | 30967 | 5. Chat demo: beam chain | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1859 | 30983 | 5. Chat demo: beam chain | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1860 | 31000 | 5. Chat demo: beam chain | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1861 | 31017 | 5. Chat demo: beam chain | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1862 | 31033 | 5. Chat demo: beam chain | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1863 | 31050 | 5. Chat demo: beam chain | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1864 | 31067 | 5. Chat demo: beam chain | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1865 | 31083 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1866 | 31100 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1867 | 31117 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1868 | 31133 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1869 | 31150 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1870 | 31167 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1871 | 31183 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1872 | 31200 | 5. Chat demo: beam chain | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1873 | 31217 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1874 | 31233 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1875 | 31250 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1876 | 31267 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1877 | 31283 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1878 | 31300 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1879 | 31317 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1880 | 31333 | 5. Chat demo: beam chain | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1881 | 31350 | 5. Chat demo: beam chain | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1882 | 31367 | 5. Chat demo: beam chain | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1883 | 31383 | 5. Chat demo: beam chain | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1884 | 31400 | 5. Chat demo: beam chain | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1885 | 31417 | 5. Chat demo: beam chain | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1886 | 31433 | 5. Chat demo: beam chain | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1887 | 31450 | 5. Chat demo: beam chain | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1888 | 31467 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1889 | 31483 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1890 | 31500 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1891 | 31517 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1892 | 31533 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1893 | 31550 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1894 | 31567 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1895 | 31583 | 5. Chat demo: beam chain | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1896 | 31600 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1897 | 31617 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1898 | 31633 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1899 | 31650 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1900 | 31667 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1901 | 31683 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1902 | 31700 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1903 | 31717 | 5. Chat demo: beam chain | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1904 | 31733 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1905 | 31750 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1906 | 31767 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1907 | 31783 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1908 | 31800 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1909 | 31817 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1910 | 31833 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1911 | 31850 | 5. Chat demo: beam chain | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1912 | 31867 | 5. Chat demo: beam chain | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1913 | 31883 | 5. Chat demo: beam chain | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1914 | 31900 | 5. Chat demo: beam chain | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1915 | 31917 | 5. Chat demo: beam chain | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1916 | 31933 | 5. Chat demo: beam chain | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1917 | 31950 | 5. Chat demo: beam chain | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1918 | 31967 | 5. Chat demo: beam chain | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1919 | 31983 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1920 | 32000 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1921 | 32017 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1922 | 32033 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1923 | 32050 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1924 | 32067 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1925 | 32083 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1926 | 32100 | 5. Chat demo: beam chain | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1927 | 32117 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1928 | 32133 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1929 | 32150 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1930 | 32167 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1931 | 32183 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1932 | 32200 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1933 | 32217 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1934 | 32233 | 5. Chat demo: beam chain | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1935 | 32250 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1936 | 32267 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1937 | 32283 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1938 | 32300 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1939 | 32317 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1940 | 32333 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1941 | 32350 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1942 | 32367 | 5. Chat demo: beam chain | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1943 | 32383 | 5. Chat demo: beam chain | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1944 | 32400 | 5. Chat demo: beam chain | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1945 | 32417 | 5. Chat demo: beam chain | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1946 | 32433 | 5. Chat demo: beam chain | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1947 | 32450 | 5. Chat demo: beam chain | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1948 | 32467 | 5. Chat demo: beam chain | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1949 | 32483 | 5. Chat demo: beam chain | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1950 | 32500 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1951 | 32517 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1952 | 32533 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1953 | 32550 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1954 | 32567 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1955 | 32583 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1956 | 32600 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1957 | 32617 | 5. Chat demo: beam chain | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1958 | 32633 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1959 | 32650 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1960 | 32667 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1961 | 32683 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1962 | 32700 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1963 | 32717 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1964 | 32733 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1965 | 32750 | 5. Chat demo: beam chain | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1966 | 32767 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1967 | 32783 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1968 | 32800 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1969 | 32817 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1970 | 32833 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1971 | 32850 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1972 | 32867 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1973 | 32883 | 5. Chat demo: beam chain | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1974 | 32900 | 5. Chat demo: beam chain | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1975 | 32917 | 5. Chat demo: beam chain | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1976 | 32933 | 5. Chat demo: beam chain | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1977 | 32950 | 5. Chat demo: beam chain | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1978 | 32967 | 5. Chat demo: beam chain | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1979 | 32983 | 5. Chat demo: beam chain | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1980 | 33000 | 5. Chat demo: beam chain | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1981 | 33017 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1982 | 33033 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1983 | 33050 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1984 | 33067 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1985 | 33083 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1986 | 33100 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1987 | 33117 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1988 | 33133 | 5. Chat demo: beam chain | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1989 | 33150 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1990 | 33167 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1991 | 33183 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1992 | 33200 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1993 | 33217 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1994 | 33233 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1995 | 33250 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1996 | 33267 | 5. Chat demo: beam chain | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1997 | 33283 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1998 | 33300 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 1999 | 33317 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2000 | 33333 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2001 | 33350 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2002 | 33367 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2003 | 33383 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2004 | 33400 | 5. Chat demo: beam chain | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2005 | 33417 | 5. Chat demo: beam chain | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2006 | 33433 | 5. Chat demo: beam chain | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2007 | 33450 | 5. Chat demo: beam chain | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2008 | 33467 | 5. Chat demo: beam chain | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2009 | 33483 | 5. Chat demo: beam chain | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2010 | 33500 | 5. Chat demo: beam chain | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2011 | 33517 | 5. Chat demo: beam chain | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2012 | 33533 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2013 | 33550 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2014 | 33567 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2015 | 33583 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2016 | 33600 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2017 | 33617 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2018 | 33633 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2019 | 33650 | 5. Chat demo: beam chain | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2020 | 33667 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2021 | 33683 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2022 | 33700 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2023 | 33717 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2024 | 33733 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2025 | 33750 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2026 | 33767 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2027 | 33783 | 5. Chat demo: beam chain | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2028 | 33800 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2029 | 33817 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2030 | 33833 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2031 | 33850 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2032 | 33867 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2033 | 33883 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2034 | 33900 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2035 | 33917 | 5. Chat demo: beam chain | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2036 | 33933 | 5. Chat demo: beam chain | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2037 | 33950 | 5. Chat demo: beam chain | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2038 | 33967 | 5. Chat demo: beam chain | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2039 | 33983 | 5. Chat demo: beam chain | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2040 | 34000 | 5. Chat demo: beam chain | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2041 | 34017 | 5. Chat demo: beam chain | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2042 | 34033 | 5. Chat demo: beam chain | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2043 | 34050 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2044 | 34067 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2045 | 34083 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2046 | 34100 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2047 | 34117 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2048 | 34133 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2049 | 34150 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2050 | 34167 | 5. Chat demo: beam chain | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2051 | 34183 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2052 | 34200 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2053 | 34217 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2054 | 34233 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2055 | 34250 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2056 | 34267 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2057 | 34283 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2058 | 34300 | 5. Chat demo: beam chain | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2059 | 34317 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2060 | 34333 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2061 | 34350 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2062 | 34367 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2063 | 34383 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2064 | 34400 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2065 | 34417 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2066 | 34433 | 5. Chat demo: beam chain | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2067 | 34450 | 5. Chat demo: beam chain | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2068 | 34467 | 5. Chat demo: beam chain | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2069 | 34483 | 5. Chat demo: beam chain | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2070 | 34500 | 5. Chat demo: beam chain | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2071 | 34517 | 5. Chat demo: beam chain | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2072 | 34533 | 5. Chat demo: beam chain | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2073 | 34550 | 5. Chat demo: beam chain | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2074 | 34567 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2075 | 34583 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2076 | 34600 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2077 | 34617 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2078 | 34633 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2079 | 34650 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2080 | 34667 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2081 | 34683 | 5. Chat demo: beam chain | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2082 | 34700 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2083 | 34717 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2084 | 34733 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2085 | 34750 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2086 | 34767 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2087 | 34783 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2088 | 34800 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2089 | 34817 | 5. Chat demo: beam chain | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2090 | 34833 | 5. Chat demo: beam chain | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2091 | 34850 | 5. Chat demo: beam chain | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2092 | 34867 | 5. Chat demo: beam chain | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2093 | 34883 | 5. Chat demo: beam chain | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2094 | 34900 | 5. Chat demo: beam chain | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2095 | 34917 | 5. Chat demo: beam chain | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2096 | 34933 | 5. Chat demo: beam chain | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2097 | 34950 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2098 | 34967 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2099 | 34983 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2100 | 35000 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2101 | 35017 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2102 | 35033 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2103 | 35050 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2104 | 35067 | 5. Chat demo: beam chain | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2105 | 35083 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2106 | 35100 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2107 | 35117 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2108 | 35133 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2109 | 35150 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2110 | 35167 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2111 | 35183 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2112 | 35200 | 5. Chat demo: beam chain | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2113 | 35217 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2114 | 35233 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2115 | 35250 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2116 | 35267 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2117 | 35283 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2118 | 35300 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2119 | 35317 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2120 | 35333 | 5. Chat demo: beam chain | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2121 | 35350 | 5. Chat demo: beam chain | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2122 | 35367 | 5. Chat demo: beam chain | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2123 | 35383 | 5. Chat demo: beam chain | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2124 | 35400 | 5. Chat demo: beam chain | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2125 | 35417 | 5. Chat demo: beam chain | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2126 | 35433 | 5. Chat demo: beam chain | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2127 | 35450 | 5. Chat demo: beam chain | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2128 | 35467 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2129 | 35483 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2130 | 35500 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2131 | 35517 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2132 | 35533 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2133 | 35550 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2134 | 35567 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2135 | 35583 | 5. Chat demo: beam chain | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2136 | 35600 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2137 | 35617 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2138 | 35633 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2139 | 35650 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2140 | 35667 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2141 | 35683 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2142 | 35700 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2143 | 35717 | 5. Chat demo: beam chain | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2144 | 35733 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2145 | 35750 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2146 | 35767 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2147 | 35783 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2148 | 35800 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2149 | 35817 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2150 | 35833 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2151 | 35850 | 5. Chat demo: beam chain | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2152 | 35867 | 5. Chat demo: beam chain | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2153 | 35883 | 5. Chat demo: beam chain | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2154 | 35900 | 5. Chat demo: beam chain | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2155 | 35917 | 5. Chat demo: beam chain | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2156 | 35933 | 5. Chat demo: beam chain | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2157 | 35950 | 5. Chat demo: beam chain | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2158 | 35967 | 5. Chat demo: beam chain | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2159 | 35983 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2160 | 36000 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2161 | 36017 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2162 | 36033 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2163 | 36050 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2164 | 36067 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2165 | 36083 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2166 | 36100 | 5. Chat demo: beam chain | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2167 | 36117 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2168 | 36133 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2169 | 36150 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2170 | 36167 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2171 | 36183 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2172 | 36200 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2173 | 36217 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2174 | 36233 | 5. Chat demo: beam chain | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2175 | 36250 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2176 | 36267 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2177 | 36283 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2178 | 36300 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2179 | 36317 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2180 | 36333 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2181 | 36350 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2182 | 36367 | 5. Chat demo: beam chain | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2183 | 36383 | 5. Chat demo: beam chain | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2184 | 36400 | 5. Chat demo: beam chain | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2185 | 36417 | 5. Chat demo: beam chain | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2186 | 36433 | 5. Chat demo: beam chain | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2187 | 36450 | 5. Chat demo: beam chain | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2188 | 36467 | 5. Chat demo: beam chain | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2189 | 36483 | 5. Chat demo: beam chain | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2190 | 36500 | 5. Chat demo: beam chain | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2191 | 36517 | 5. Chat demo: beam chain | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2192 | 36533 | 5. Chat demo: beam chain | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2193 | 36550 | 5. Chat demo: beam chain | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2194 | 36567 | 5. Chat demo: beam chain | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2195 | 36583 | 5. Chat demo: beam chain | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2196 | 36600 | 5. Chat demo: beam chain | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2197 | 36617 | 5. Chat demo: beam chain | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2198 | 36633 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2199 | 36650 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2200 | 36667 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2201 | 36683 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2202 | 36700 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2203 | 36717 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2204 | 36733 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2205 | 36750 | 5. Chat demo: beam chain | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2206 | 36767 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2207 | 36783 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2208 | 36800 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2209 | 36817 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2210 | 36833 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2211 | 36850 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2212 | 36867 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2213 | 36883 | 5. Chat demo: beam chain | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2214 | 36900 | 5. Chat demo: beam chain | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2215 | 36917 | 5. Chat demo: beam chain | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2216 | 36933 | 5. Chat demo: beam chain | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2217 | 36950 | 5. Chat demo: beam chain | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2218 | 36967 | 5. Chat demo: beam chain | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2219 | 36983 | 5. Chat demo: beam chain | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2220 | 37000 | 5. Chat demo: beam chain | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2221 | 37017 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2222 | 37033 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2223 | 37050 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2224 | 37067 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2225 | 37083 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2226 | 37100 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2227 | 37117 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2228 | 37133 | 5. Chat demo: beam chain | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2229 | 37150 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2230 | 37167 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2231 | 37183 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2232 | 37200 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2233 | 37217 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2234 | 37233 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2235 | 37250 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2236 | 37267 | 5. Chat demo: beam chain | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2237 | 37283 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2238 | 37300 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2239 | 37317 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2240 | 37333 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2241 | 37350 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2242 | 37367 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2243 | 37383 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2244 | 37400 | 5. Chat demo: beam chain | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2245 | 37417 | 5. Chat demo: beam chain | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2246 | 37433 | 5. Chat demo: beam chain | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2247 | 37450 | 5. Chat demo: beam chain | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2248 | 37467 | 5. Chat demo: beam chain | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2249 | 37483 | 5. Chat demo: beam chain | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2250 | 37500 | 5. Chat demo: beam chain | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2251 | 37517 | 5. Chat demo: beam chain | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2252 | 37533 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2253 | 37550 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2254 | 37567 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2255 | 37583 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2256 | 37600 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2257 | 37617 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2258 | 37633 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2259 | 37650 | 5. Chat demo: beam chain | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2260 | 37667 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2261 | 37683 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2262 | 37700 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2263 | 37717 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2264 | 37733 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2265 | 37750 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2266 | 37767 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2267 | 37783 | 5. Chat demo: beam chain | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2268 | 37800 | 5. Chat demo: beam chain | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2269 | 37817 | 5. Chat demo: beam chain | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2270 | 37833 | 5. Chat demo: beam chain | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2271 | 37850 | 5. Chat demo: beam chain | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2272 | 37867 | 5. Chat demo: beam chain | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2273 | 37883 | 5. Chat demo: beam chain | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2274 | 37900 | 5. Chat demo: beam chain | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2275 | 37917 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2276 | 37933 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2277 | 37950 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2278 | 37967 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2279 | 37983 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2280 | 38000 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2281 | 38017 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2282 | 38033 | 5. Chat demo: beam chain | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2283 | 38050 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2284 | 38067 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2285 | 38083 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2286 | 38100 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2287 | 38117 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2288 | 38133 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2289 | 38150 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2290 | 38167 | 5. Chat demo: beam chain | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2291 | 38183 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2292 | 38200 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2293 | 38217 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2294 | 38233 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2295 | 38250 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2296 | 38267 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2297 | 38283 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2298 | 38300 | 5. Chat demo: beam chain | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2299 | 38317 | 5. Chat demo: beam chain | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2300 | 38333 | 5. Chat demo: beam chain | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2301 | 38350 | 5. Chat demo: beam chain | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2302 | 38367 | 5. Chat demo: beam chain | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2303 | 38383 | 5. Chat demo: beam chain | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2304 | 38400 | 5. Chat demo: beam chain | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2305 | 38417 | 5. Chat demo: beam chain | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2306 | 38433 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2307 | 38450 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2308 | 38467 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2309 | 38483 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2310 | 38500 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2311 | 38517 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2312 | 38533 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2313 | 38550 | 5. Chat demo: beam chain | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2314 | 38567 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2315 | 38583 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2316 | 38600 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2317 | 38617 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2318 | 38633 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2319 | 38650 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2320 | 38667 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2321 | 38683 | 5. Chat demo: beam chain | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2322 | 38700 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2323 | 38717 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2324 | 38733 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2325 | 38750 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2326 | 38767 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2327 | 38783 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2328 | 38800 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2329 | 38817 | 5. Chat demo: beam chain | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2330 | 38833 | 5. Chat demo: beam chain | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2331 | 38850 | 5. Chat demo: beam chain | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2332 | 38867 | 5. Chat demo: beam chain | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2333 | 38883 | 5. Chat demo: beam chain | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2334 | 38900 | 5. Chat demo: beam chain | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2335 | 38917 | 5. Chat demo: beam chain | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2336 | 38933 | 5. Chat demo: beam chain | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2337 | 38950 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2338 | 38967 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2339 | 38983 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2340 | 39000 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2341 | 39017 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2342 | 39033 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2343 | 39050 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2344 | 39067 | 5. Chat demo: beam chain | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2345 | 39083 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2346 | 39100 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2347 | 39117 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2348 | 39133 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2349 | 39150 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2350 | 39167 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2351 | 39183 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2352 | 39200 | 5. Chat demo: beam chain | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2353 | 39217 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2354 | 39233 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2355 | 39250 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2356 | 39267 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2357 | 39283 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2358 | 39300 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2359 | 39317 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2360 | 39333 | 5. Chat demo: beam chain | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2361 | 39350 | 5. Chat demo: beam chain | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2362 | 39367 | 5. Chat demo: beam chain | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2363 | 39383 | 5. Chat demo: beam chain | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2364 | 39400 | 6. Prompt pills wall | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2365 | 39417 | 6. Prompt pills wall | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2366 | 39433 | 6. Prompt pills wall | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2367 | 39450 | 6. Prompt pills wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2368 | 39467 | 6. Prompt pills wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2369 | 39483 | 6. Prompt pills wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2370 | 39500 | 6. Prompt pills wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2371 | 39517 | 6. Prompt pills wall | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2372 | 39533 | 6. Prompt pills wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2373 | 39550 | 6. Prompt pills wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2374 | 39567 | 6. Prompt pills wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2375 | 39583 | 6. Prompt pills wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2376 | 39600 | 6. Prompt pills wall | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2377 | 39617 | 6. Prompt pills wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2378 | 39633 | 6. Prompt pills wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2379 | 39650 | 6. Prompt pills wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2380 | 39667 | 6. Prompt pills wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2381 | 39683 | 6. Prompt pills wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2382 | 39700 | 6. Prompt pills wall | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2383 | 39717 | 6. Prompt pills wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2384 | 39733 | 6. Prompt pills wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2385 | 39750 | 6. Prompt pills wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2386 | 39767 | 6. Prompt pills wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2387 | 39783 | 6. Prompt pills wall | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2388 | 39800 | 6. Prompt pills wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2389 | 39817 | 6. Prompt pills wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2390 | 39833 | 6. Prompt pills wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2391 | 39850 | 6. Prompt pills wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2392 | 39867 | 6. Prompt pills wall | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2393 | 39883 | 6. Prompt pills wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2394 | 39900 | 6. Prompt pills wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2395 | 39917 | 6. Prompt pills wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2396 | 39933 | 6. Prompt pills wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2397 | 39950 | 6. Prompt pills wall | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2398 | 39967 | 6. Prompt pills wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2399 | 39983 | 6. Prompt pills wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2400 | 40000 | 6. Prompt pills wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2401 | 40017 | 6. Prompt pills wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2402 | 40033 | 6. Prompt pills wall | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2403 | 40050 | 6. Prompt pills wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2404 | 40067 | 6. Prompt pills wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2405 | 40083 | 6. Prompt pills wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2406 | 40100 | 6. Prompt pills wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2407 | 40117 | 6. Prompt pills wall | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2408 | 40133 | 6. Prompt pills wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2409 | 40150 | 6. Prompt pills wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2410 | 40167 | 6. Prompt pills wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2411 | 40183 | 6. Prompt pills wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2412 | 40200 | 6. Prompt pills wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2413 | 40217 | 6. Prompt pills wall | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2414 | 40233 | 6. Prompt pills wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2415 | 40250 | 6. Prompt pills wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2416 | 40267 | 6. Prompt pills wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2417 | 40283 | 6. Prompt pills wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2418 | 40300 | 6. Prompt pills wall | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2419 | 40317 | 6. Prompt pills wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2420 | 40333 | 6. Prompt pills wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2421 | 40350 | 6. Prompt pills wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2422 | 40367 | 6. Prompt pills wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2423 | 40383 | 6. Prompt pills wall | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2424 | 40400 | 6. Prompt pills wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2425 | 40417 | 6. Prompt pills wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2426 | 40433 | 6. Prompt pills wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2427 | 40450 | 6. Prompt pills wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2428 | 40467 | 6. Prompt pills wall | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2429 | 40483 | 6. Prompt pills wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2430 | 40500 | 6. Prompt pills wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2431 | 40517 | 6. Prompt pills wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2432 | 40533 | 6. Prompt pills wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2433 | 40550 | 6. Prompt pills wall | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2434 | 40567 | 6. Prompt pills wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2435 | 40583 | 6. Prompt pills wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2436 | 40600 | 6. Prompt pills wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2437 | 40617 | 6. Prompt pills wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2438 | 40633 | 6. Prompt pills wall | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2439 | 40650 | 6. Prompt pills wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2440 | 40667 | 6. Prompt pills wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2441 | 40683 | 6. Prompt pills wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2442 | 40700 | 6. Prompt pills wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2443 | 40717 | 6. Prompt pills wall | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2444 | 40733 | 6. Prompt pills wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2445 | 40750 | 6. Prompt pills wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2446 | 40767 | 6. Prompt pills wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2447 | 40783 | 6. Prompt pills wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2448 | 40800 | 6. Prompt pills wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2449 | 40817 | 6. Prompt pills wall | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2450 | 40833 | 6. Prompt pills wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2451 | 40850 | 6. Prompt pills wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2452 | 40867 | 6. Prompt pills wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2453 | 40883 | 6. Prompt pills wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2454 | 40900 | 6. Prompt pills wall | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2455 | 40917 | 6. Prompt pills wall | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2456 | 40933 | 6. Prompt pills wall | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2457 | 40950 | 6. Prompt pills wall | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2458 | 40967 | 6. Prompt pills wall | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2459 | 40983 | 6. Prompt pills wall | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2460 | 41000 | 6. Prompt pills wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2461 | 41017 | 6. Prompt pills wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2462 | 41033 | 6. Prompt pills wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2463 | 41050 | 6. Prompt pills wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2464 | 41067 | 6. Prompt pills wall | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2465 | 41083 | 6. Prompt pills wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2466 | 41100 | 6. Prompt pills wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2467 | 41117 | 6. Prompt pills wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2468 | 41133 | 6. Prompt pills wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2469 | 41150 | 6. Prompt pills wall | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2470 | 41167 | 6. Prompt pills wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2471 | 41183 | 6. Prompt pills wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2472 | 41200 | 6. Prompt pills wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2473 | 41217 | 6. Prompt pills wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2474 | 41233 | 6. Prompt pills wall | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2475 | 41250 | 6. Prompt pills wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2476 | 41267 | 6. Prompt pills wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2477 | 41283 | 6. Prompt pills wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2478 | 41300 | 6. Prompt pills wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2479 | 41317 | 6. Prompt pills wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2480 | 41333 | 6. Prompt pills wall | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2481 | 41350 | 6. Prompt pills wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2482 | 41367 | 6. Prompt pills wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2483 | 41383 | 6. Prompt pills wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2484 | 41400 | 6. Prompt pills wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2485 | 41417 | 6. Prompt pills wall | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2486 | 41433 | 6. Prompt pills wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2487 | 41450 | 6. Prompt pills wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2488 | 41467 | 6. Prompt pills wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2489 | 41483 | 6. Prompt pills wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2490 | 41500 | 6. Prompt pills wall | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2491 | 41517 | 6. Prompt pills wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2492 | 41533 | 6. Prompt pills wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2493 | 41550 | 6. Prompt pills wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2494 | 41567 | 6. Prompt pills wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2495 | 41583 | 6. Prompt pills wall | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2496 | 41600 | 6. Prompt pills wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2497 | 41617 | 6. Prompt pills wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2498 | 41633 | 6. Prompt pills wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2499 | 41650 | 6. Prompt pills wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2500 | 41667 | 6. Prompt pills wall | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2501 | 41683 | 6. Prompt pills wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2502 | 41700 | 6. Prompt pills wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2503 | 41717 | 6. Prompt pills wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2504 | 41733 | 6. Prompt pills wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2505 | 41750 | 6. Prompt pills wall | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2506 | 41767 | 6. Prompt pills wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2507 | 41783 | 6. Prompt pills wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2508 | 41800 | 6. Prompt pills wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2509 | 41817 | 6. Prompt pills wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2510 | 41833 | 6. Prompt pills wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2511 | 41850 | 6. Prompt pills wall | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2512 | 41867 | 6. Prompt pills wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2513 | 41883 | 6. Prompt pills wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2514 | 41900 | 6. Prompt pills wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2515 | 41917 | 6. Prompt pills wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2516 | 41933 | 6. Prompt pills wall | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2517 | 41950 | 6. Prompt pills wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2518 | 41967 | 6. Prompt pills wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2519 | 41983 | 6. Prompt pills wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2520 | 42000 | 6. Prompt pills wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2521 | 42017 | 6. Prompt pills wall | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2522 | 42033 | 6. Prompt pills wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2523 | 42050 | 6. Prompt pills wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2524 | 42067 | 6. Prompt pills wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2525 | 42083 | 6. Prompt pills wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2526 | 42100 | 6. Prompt pills wall | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2527 | 42117 | 6. Prompt pills wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2528 | 42133 | 6. Prompt pills wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2529 | 42150 | 6. Prompt pills wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2530 | 42167 | 6. Prompt pills wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2531 | 42183 | 6. Prompt pills wall | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2532 | 42200 | 6. Prompt pills wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2533 | 42217 | 6. Prompt pills wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2534 | 42233 | 6. Prompt pills wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2535 | 42250 | 6. Prompt pills wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2536 | 42267 | 6. Prompt pills wall | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2537 | 42283 | 6. Prompt pills wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2538 | 42300 | 6. Prompt pills wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2539 | 42317 | 6. Prompt pills wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2540 | 42333 | 6. Prompt pills wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2541 | 42350 | 6. Prompt pills wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2542 | 42367 | 6. Prompt pills wall | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2543 | 42383 | 6. Prompt pills wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2544 | 42400 | 6. Prompt pills wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2545 | 42417 | 6. Prompt pills wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2546 | 42433 | 6. Prompt pills wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2547 | 42450 | 6. Prompt pills wall | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2548 | 42467 | 6. Prompt pills wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2549 | 42483 | 6. Prompt pills wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2550 | 42500 | 6. Prompt pills wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2551 | 42517 | 6. Prompt pills wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2552 | 42533 | 6. Prompt pills wall | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2553 | 42550 | 6. Prompt pills wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2554 | 42567 | 6. Prompt pills wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2555 | 42583 | 6. Prompt pills wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2556 | 42600 | 6. Prompt pills wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2557 | 42617 | 6. Prompt pills wall | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2558 | 42633 | 6. Prompt pills wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2559 | 42650 | 6. Prompt pills wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2560 | 42667 | 6. Prompt pills wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2561 | 42683 | 6. Prompt pills wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2562 | 42700 | 6. Prompt pills wall | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2563 | 42717 | 6. Prompt pills wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2564 | 42733 | 6. Prompt pills wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2565 | 42750 | 6. Prompt pills wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2566 | 42767 | 6. Prompt pills wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2567 | 42783 | 6. Prompt pills wall | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2568 | 42800 | 6. Prompt pills wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2569 | 42817 | 6. Prompt pills wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2570 | 42833 | 6. Prompt pills wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2571 | 42850 | 6. Prompt pills wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2572 | 42867 | 6. Prompt pills wall | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2573 | 42883 | 6. Prompt pills wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2574 | 42900 | 6. Prompt pills wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2575 | 42917 | 6. Prompt pills wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2576 | 42933 | 6. Prompt pills wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2577 | 42950 | 6. Prompt pills wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2578 | 42967 | 6. Prompt pills wall | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2579 | 42983 | 6. Prompt pills wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2580 | 43000 | 6. Prompt pills wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2581 | 43017 | 6. Prompt pills wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2582 | 43033 | 6. Prompt pills wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2583 | 43050 | 6. Prompt pills wall | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2584 | 43067 | 6. Prompt pills wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2585 | 43083 | 6. Prompt pills wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2586 | 43100 | 6. Prompt pills wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2587 | 43117 | 6. Prompt pills wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2588 | 43133 | 6. Prompt pills wall | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2589 | 43150 | 6. Prompt pills wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2590 | 43167 | 6. Prompt pills wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2591 | 43183 | 6. Prompt pills wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2592 | 43200 | 6. Prompt pills wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2593 | 43217 | 6. Prompt pills wall | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2594 | 43233 | 6. Prompt pills wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2595 | 43250 | 6. Prompt pills wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2596 | 43267 | 6. Prompt pills wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2597 | 43283 | 6. Prompt pills wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2598 | 43300 | 6. Prompt pills wall | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2599 | 43317 | 6. Prompt pills wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2600 | 43333 | 6. Prompt pills wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2601 | 43350 | 6. Prompt pills wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2602 | 43367 | 6. Prompt pills wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2603 | 43383 | 6. Prompt pills wall | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2604 | 43400 | 6. Prompt pills wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2605 | 43417 | 6. Prompt pills wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2606 | 43433 | 6. Prompt pills wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2607 | 43450 | 6. Prompt pills wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2608 | 43467 | 6. Prompt pills wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2609 | 43483 | 6. Prompt pills wall | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2610 | 43500 | 6. Prompt pills wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2611 | 43517 | 6. Prompt pills wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2612 | 43533 | 6. Prompt pills wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2613 | 43550 | 6. Prompt pills wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2614 | 43567 | 6. Prompt pills wall | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2615 | 43583 | 6. Prompt pills wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2616 | 43600 | 6. Prompt pills wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2617 | 43617 | 6. Prompt pills wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2618 | 43633 | 6. Prompt pills wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2619 | 43650 | 6. Prompt pills wall | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2620 | 43667 | 6. Prompt pills wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2621 | 43683 | 6. Prompt pills wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2622 | 43700 | 6. Prompt pills wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2623 | 43717 | 6. Prompt pills wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2624 | 43733 | 6. Prompt pills wall | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2625 | 43750 | 6. Prompt pills wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2626 | 43767 | 6. Prompt pills wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2627 | 43783 | 6. Prompt pills wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2628 | 43800 | 6. Prompt pills wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2629 | 43817 | 6. Prompt pills wall | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2630 | 43833 | 6. Prompt pills wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2631 | 43850 | 6. Prompt pills wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2632 | 43867 | 6. Prompt pills wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2633 | 43883 | 6. Prompt pills wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2634 | 43900 | 6. Prompt pills wall | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2635 | 43917 | 6. Prompt pills wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2636 | 43933 | 6. Prompt pills wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2637 | 43950 | 6. Prompt pills wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2638 | 43967 | 6. Prompt pills wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2639 | 43983 | 6. Prompt pills wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2640 | 44000 | 6. Prompt pills wall | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2641 | 44017 | 6. Prompt pills wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2642 | 44033 | 6. Prompt pills wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2643 | 44050 | 6. Prompt pills wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2644 | 44067 | 6. Prompt pills wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2645 | 44083 | 6. Prompt pills wall | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2646 | 44100 | 6. Prompt pills wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2647 | 44117 | 6. Prompt pills wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2648 | 44133 | 6. Prompt pills wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2649 | 44150 | 6. Prompt pills wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2650 | 44167 | 6. Prompt pills wall | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2651 | 44183 | 6. Prompt pills wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2652 | 44200 | 6. Prompt pills wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2653 | 44217 | 6. Prompt pills wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2654 | 44233 | 6. Prompt pills wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2655 | 44250 | 6. Prompt pills wall | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2656 | 44267 | 6. Prompt pills wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2657 | 44283 | 6. Prompt pills wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2658 | 44300 | 6. Prompt pills wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2659 | 44317 | 6. Prompt pills wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2660 | 44333 | 6. Prompt pills wall | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2661 | 44350 | 6. Prompt pills wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2662 | 44367 | 6. Prompt pills wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2663 | 44383 | 6. Prompt pills wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2664 | 44400 | 6. Prompt pills wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2665 | 44417 | 6. Prompt pills wall | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2666 | 44433 | 6. Prompt pills wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2667 | 44450 | 6. Prompt pills wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2668 | 44467 | 6. Prompt pills wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2669 | 44483 | 6. Prompt pills wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2670 | 44500 | 6. Prompt pills wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2671 | 44517 | 6. Prompt pills wall | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2672 | 44533 | 6. Prompt pills wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2673 | 44550 | 6. Prompt pills wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2674 | 44567 | 6. Prompt pills wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2675 | 44583 | 6. Prompt pills wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2676 | 44600 | 6. Prompt pills wall | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2677 | 44617 | 6. Prompt pills wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2678 | 44633 | 6. Prompt pills wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2679 | 44650 | 6. Prompt pills wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2680 | 44667 | 6. Prompt pills wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2681 | 44683 | 6. Prompt pills wall | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2682 | 44700 | 6. Prompt pills wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2683 | 44717 | 6. Prompt pills wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2684 | 44733 | 6. Prompt pills wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2685 | 44750 | 6. Prompt pills wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2686 | 44767 | 6. Prompt pills wall | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2687 | 44783 | 6. Prompt pills wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2688 | 44800 | 6. Prompt pills wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2689 | 44817 | 6. Prompt pills wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2690 | 44833 | 6. Prompt pills wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2691 | 44850 | 6. Prompt pills wall | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2692 | 44867 | 6. Prompt pills wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2693 | 44883 | 6. Prompt pills wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2694 | 44900 | 6. Prompt pills wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2695 | 44917 | 6. Prompt pills wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2696 | 44933 | 6. Prompt pills wall | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2697 | 44950 | 6. Prompt pills wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2698 | 44967 | 6. Prompt pills wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2699 | 44983 | 6. Prompt pills wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2700 | 45000 | 6. Prompt pills wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2701 | 45017 | 6. Prompt pills wall | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2702 | 45033 | 6. Prompt pills wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2703 | 45050 | 6. Prompt pills wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2704 | 45067 | 6. Prompt pills wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2705 | 45083 | 6. Prompt pills wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2706 | 45100 | 6. Prompt pills wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2707 | 45117 | 6. Prompt pills wall | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2708 | 45133 | 6. Prompt pills wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2709 | 45150 | 6. Prompt pills wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2710 | 45167 | 6. Prompt pills wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2711 | 45183 | 6. Prompt pills wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2712 | 45200 | 6. Prompt pills wall | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2713 | 45217 | 6. Prompt pills wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2714 | 45233 | 6. Prompt pills wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2715 | 45250 | 6. Prompt pills wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2716 | 45267 | 6. Prompt pills wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2717 | 45283 | 6. Prompt pills wall | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2718 | 45300 | 6. Prompt pills wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2719 | 45317 | 6. Prompt pills wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2720 | 45333 | 6. Prompt pills wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2721 | 45350 | 6. Prompt pills wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2722 | 45367 | 6. Prompt pills wall | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2723 | 45383 | 6. Prompt pills wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2724 | 45400 | 6. Prompt pills wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2725 | 45417 | 6. Prompt pills wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2726 | 45433 | 6. Prompt pills wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2727 | 45450 | 6. Prompt pills wall | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2728 | 45467 | 6. Prompt pills wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2729 | 45483 | 6. Prompt pills wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2730 | 45500 | 6. Prompt pills wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2731 | 45517 | 6. Prompt pills wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2732 | 45533 | 6. Prompt pills wall | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2733 | 45550 | 6. Prompt pills wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2734 | 45567 | 6. Prompt pills wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2735 | 45583 | 6. Prompt pills wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2736 | 45600 | 6. Prompt pills wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2737 | 45617 | 6. Prompt pills wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2738 | 45633 | 6. Prompt pills wall | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2739 | 45650 | 6. Prompt pills wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2740 | 45667 | 6. Prompt pills wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2741 | 45683 | 6. Prompt pills wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2742 | 45700 | 6. Prompt pills wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2743 | 45717 | 6. Prompt pills wall | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2744 | 45733 | 6. Prompt pills wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2745 | 45750 | 6. Prompt pills wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2746 | 45767 | 6. Prompt pills wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2747 | 45783 | 6. Prompt pills wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2748 | 45800 | 6. Prompt pills wall | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2749 | 45817 | 6. Prompt pills wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2750 | 45833 | 6. Prompt pills wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2751 | 45850 | 6. Prompt pills wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2752 | 45867 | 6. Prompt pills wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2753 | 45883 | 6. Prompt pills wall | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2754 | 45900 | 6. Prompt pills wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2755 | 45917 | 6. Prompt pills wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2756 | 45933 | 6. Prompt pills wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2757 | 45950 | 6. Prompt pills wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2758 | 45967 | 6. Prompt pills wall | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2759 | 45983 | 6. Prompt pills wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2760 | 46000 | 6. Prompt pills wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2761 | 46017 | 6. Prompt pills wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2762 | 46033 | 6. Prompt pills wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2763 | 46050 | 6. Prompt pills wall | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2764 | 46067 | 6. Prompt pills wall | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2765 | 46083 | 6. Prompt pills wall | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2766 | 46100 | 6. Prompt pills wall | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2767 | 46117 | 6. Prompt pills wall | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2768 | 46133 | 6. Prompt pills wall | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2769 | 46150 | 6. Prompt pills wall | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2770 | 46167 | 6. Prompt pills wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2771 | 46183 | 6. Prompt pills wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2772 | 46200 | 6. Prompt pills wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2773 | 46217 | 6. Prompt pills wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2774 | 46233 | 6. Prompt pills wall | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2775 | 46250 | 6. Prompt pills wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2776 | 46267 | 6. Prompt pills wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2777 | 46283 | 6. Prompt pills wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2778 | 46300 | 6. Prompt pills wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2779 | 46317 | 6. Prompt pills wall | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2780 | 46333 | 6. Prompt pills wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2781 | 46350 | 6. Prompt pills wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2782 | 46367 | 6. Prompt pills wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2783 | 46383 | 6. Prompt pills wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2784 | 46400 | 6. Prompt pills wall | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2785 | 46417 | 6. Prompt pills wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2786 | 46433 | 6. Prompt pills wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2787 | 46450 | 6. Prompt pills wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2788 | 46467 | 6. Prompt pills wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2789 | 46483 | 6. Prompt pills wall | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2790 | 46500 | 6. Prompt pills wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2791 | 46517 | 6. Prompt pills wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2792 | 46533 | 6. Prompt pills wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2793 | 46550 | 6. Prompt pills wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2794 | 46567 | 6. Prompt pills wall | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2795 | 46583 | 6. Prompt pills wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2796 | 46600 | 6. Prompt pills wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2797 | 46617 | 6. Prompt pills wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2798 | 46633 | 6. Prompt pills wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2799 | 46650 | 6. Prompt pills wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2800 | 46667 | 6. Prompt pills wall | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2801 | 46683 | 6. Prompt pills wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2802 | 46700 | 6. Prompt pills wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2803 | 46717 | 6. Prompt pills wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2804 | 46733 | 6. Prompt pills wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2805 | 46750 | 6. Prompt pills wall | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2806 | 46767 | 6. Prompt pills wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2807 | 46783 | 6. Prompt pills wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2808 | 46800 | 6. Prompt pills wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2809 | 46817 | 6. Prompt pills wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2810 | 46833 | 6. Prompt pills wall | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2811 | 46850 | 6. Prompt pills wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2812 | 46867 | 6. Prompt pills wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2813 | 46883 | 6. Prompt pills wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2814 | 46900 | 6. Prompt pills wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2815 | 46917 | 6. Prompt pills wall | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2816 | 46933 | 6. Prompt pills wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2817 | 46950 | 6. Prompt pills wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2818 | 46967 | 6. Prompt pills wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2819 | 46983 | 6. Prompt pills wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2820 | 47000 | 6. Prompt pills wall | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2821 | 47017 | 6. Prompt pills wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2822 | 47033 | 6. Prompt pills wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2823 | 47050 | 6. Prompt pills wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2824 | 47067 | 6. Prompt pills wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2825 | 47083 | 6. Prompt pills wall | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2826 | 47100 | 6. Prompt pills wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2827 | 47117 | 6. Prompt pills wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2828 | 47133 | 6. Prompt pills wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2829 | 47150 | 6. Prompt pills wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2830 | 47167 | 6. Prompt pills wall | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2831 | 47183 | 6. Prompt pills wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2832 | 47200 | 6. Prompt pills wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2833 | 47217 | 6. Prompt pills wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2834 | 47233 | 6. Prompt pills wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2835 | 47250 | 6. Prompt pills wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2836 | 47267 | 6. Prompt pills wall | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2837 | 47283 | 6. Prompt pills wall | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2838 | 47300 | 6. Prompt pills wall | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2839 | 47317 | 6. Prompt pills wall | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2840 | 47333 | 6. Prompt pills wall | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2841 | 47350 | 6. Prompt pills wall | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2842 | 47367 | 6. Prompt pills wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2843 | 47383 | 6. Prompt pills wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2844 | 47400 | 6. Prompt pills wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2845 | 47417 | 6. Prompt pills wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2846 | 47433 | 6. Prompt pills wall | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2847 | 47450 | 6. Prompt pills wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2848 | 47467 | 6. Prompt pills wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2849 | 47483 | 6. Prompt pills wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2850 | 47500 | 6. Prompt pills wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2851 | 47517 | 6. Prompt pills wall | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2852 | 47533 | 6. Prompt pills wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2853 | 47550 | 6. Prompt pills wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2854 | 47567 | 6. Prompt pills wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2855 | 47583 | 6. Prompt pills wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2856 | 47600 | 6. Prompt pills wall | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2857 | 47617 | 6. Prompt pills wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2858 | 47633 | 6. Prompt pills wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2859 | 47650 | 6. Prompt pills wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2860 | 47667 | 6. Prompt pills wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2861 | 47683 | 6. Prompt pills wall | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2862 | 47700 | 6. Prompt pills wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2863 | 47717 | 6. Prompt pills wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2864 | 47733 | 6. Prompt pills wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2865 | 47750 | 6. Prompt pills wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2866 | 47767 | 6. Prompt pills wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2867 | 47783 | 6. Prompt pills wall | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2868 | 47800 | 6. Prompt pills wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2869 | 47817 | 6. Prompt pills wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2870 | 47833 | 6. Prompt pills wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2871 | 47850 | 6. Prompt pills wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2872 | 47867 | 6. Prompt pills wall | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2873 | 47883 | 6. Prompt pills wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2874 | 47900 | 6. Prompt pills wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2875 | 47917 | 6. Prompt pills wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2876 | 47933 | 6. Prompt pills wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2877 | 47950 | 6. Prompt pills wall | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2878 | 47967 | 6. Prompt pills wall | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2879 | 47983 | 6. Prompt pills wall | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2880 | 48000 | 7. Same place. Same flow. | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2881 | 48017 | 7. Same place. Same flow. | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2882 | 48033 | 7. Same place. Same flow. | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2883 | 48050 | 7. Same place. Same flow. | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2884 | 48067 | 7. Same place. Same flow. | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2885 | 48083 | 7. Same place. Same flow. | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2886 | 48100 | 7. Same place. Same flow. | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2887 | 48117 | 7. Same place. Same flow. | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2888 | 48133 | 7. Same place. Same flow. | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2889 | 48150 | 7. Same place. Same flow. | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2890 | 48167 | 7. Same place. Same flow. | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2891 | 48183 | 7. Same place. Same flow. | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2892 | 48200 | 7. Same place. Same flow. | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2893 | 48217 | 7. Same place. Same flow. | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2894 | 48233 | 7. Same place. Same flow. | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2895 | 48250 | 7. Same place. Same flow. | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2896 | 48267 | 7. Same place. Same flow. | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2897 | 48283 | 7. Same place. Same flow. | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2898 | 48300 | 7. Same place. Same flow. | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2899 | 48317 | 7. Same place. Same flow. | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2900 | 48333 | 7. Same place. Same flow. | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2901 | 48350 | 7. Same place. Same flow. | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2902 | 48367 | 7. Same place. Same flow. | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2903 | 48383 | 7. Same place. Same flow. | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2904 | 48400 | 7. Same place. Same flow. | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2905 | 48417 | 7. Same place. Same flow. | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2906 | 48433 | 7. Same place. Same flow. | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2907 | 48450 | 7. Same place. Same flow. | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2908 | 48467 | 7. Same place. Same flow. | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2909 | 48483 | 7. Same place. Same flow. | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2910 | 48500 | 7. Same place. Same flow. | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2911 | 48517 | 7. Same place. Same flow. | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2912 | 48533 | 7. Same place. Same flow. | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2913 | 48550 | 7. Same place. Same flow. | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2914 | 48567 | 7. Same place. Same flow. | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2915 | 48583 | 7. Same place. Same flow. | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2916 | 48600 | 7. Same place. Same flow. | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2917 | 48617 | 7. Same place. Same flow. | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2918 | 48633 | 7. Same place. Same flow. | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2919 | 48650 | 7. Same place. Same flow. | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2920 | 48667 | 7. Same place. Same flow. | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2921 | 48683 | 7. Same place. Same flow. | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2922 | 48700 | 7. Same place. Same flow. | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2923 | 48717 | 7. Same place. Same flow. | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2924 | 48733 | 7. Same place. Same flow. | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2925 | 48750 | 7. Same place. Same flow. | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2926 | 48767 | 7. Same place. Same flow. | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2927 | 48783 | 7. Same place. Same flow. | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2928 | 48800 | 7. Same place. Same flow. | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2929 | 48817 | 7. Same place. Same flow. | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2930 | 48833 | 7. Same place. Same flow. | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2931 | 48850 | 7. Same place. Same flow. | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2932 | 48867 | 7. Same place. Same flow. | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2933 | 48883 | 7. Same place. Same flow. | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2934 | 48900 | 7. Same place. Same flow. | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2935 | 48917 | 7. Same place. Same flow. | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2936 | 48933 | 7. Same place. Same flow. | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2937 | 48950 | 7. Same place. Same flow. | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2938 | 48967 | 7. Same place. Same flow. | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2939 | 48983 | 7. Same place. Same flow. | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2940 | 49000 | 7. Same place. Same flow. | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2941 | 49017 | 7. Same place. Same flow. | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2942 | 49033 | 7. Same place. Same flow. | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2943 | 49050 | 7. Same place. Same flow. | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2944 | 49067 | 7. Same place. Same flow. | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2945 | 49083 | 7. Same place. Same flow. | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2946 | 49100 | 7. Same place. Same flow. | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2947 | 49117 | 7. Same place. Same flow. | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2948 | 49133 | 7. Same place. Same flow. | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2949 | 49150 | 7. Same place. Same flow. | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2950 | 49167 | 7. Same place. Same flow. | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2951 | 49183 | 7. Same place. Same flow. | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2952 | 49200 | 7. Same place. Same flow. | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2953 | 49217 | 7. Same place. Same flow. | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2954 | 49233 | 7. Same place. Same flow. | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2955 | 49250 | 7. Same place. Same flow. | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2956 | 49267 | 7. Same place. Same flow. | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2957 | 49283 | 7. Same place. Same flow. | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2958 | 49300 | 7. Same place. Same flow. | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2959 | 49317 | 7. Same place. Same flow. | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2960 | 49333 | 7. Same place. Same flow. | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2961 | 49350 | 7. Same place. Same flow. | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2962 | 49367 | 7. Same place. Same flow. | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2963 | 49383 | 7. Same place. Same flow. | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2964 | 49400 | 7. Same place. Same flow. | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2965 | 49417 | 7. Same place. Same flow. | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2966 | 49433 | 7. Same place. Same flow. | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2967 | 49450 | 7. Same place. Same flow. | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2968 | 49467 | 7. Same place. Same flow. | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2969 | 49483 | 7. Same place. Same flow. | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2970 | 49500 | 7. Same place. Same flow. | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2971 | 49517 | 7. Same place. Same flow. | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2972 | 49533 | 7. Same place. Same flow. | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2973 | 49550 | 7. Same place. Same flow. | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2974 | 49567 | 7. Same place. Same flow. | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2975 | 49583 | 7. Same place. Same flow. | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2976 | 49600 | 7. Same place. Same flow. | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2977 | 49617 | 7. Same place. Same flow. | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2978 | 49633 | 7. Same place. Same flow. | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2979 | 49650 | 7. Same place. Same flow. | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2980 | 49667 | 7. Same place. Same flow. | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2981 | 49683 | 7. Same place. Same flow. | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2982 | 49700 | 7. Same place. Same flow. | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2983 | 49717 | 7. Same place. Same flow. | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2984 | 49733 | 7. Same place. Same flow. | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2985 | 49750 | 7. Same place. Same flow. | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2986 | 49767 | 7. Same place. Same flow. | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2987 | 49783 | 7. Same place. Same flow. | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2988 | 49800 | 7. Same place. Same flow. | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2989 | 49817 | 7. Same place. Same flow. | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2990 | 49833 | 7. Same place. Same flow. | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2991 | 49850 | 7. Same place. Same flow. | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2992 | 49867 | 7. Same place. Same flow. | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2993 | 49883 | 7. Same place. Same flow. | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2994 | 49900 | 7. Same place. Same flow. | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2995 | 49917 | 7. Same place. Same flow. | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2996 | 49933 | 7. Same place. Same flow. | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2997 | 49950 | 7. Same place. Same flow. | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2998 | 49967 | 7. Same place. Same flow. | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 2999 | 49983 | 7. Same place. Same flow. | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3000 | 50000 | 7. Same place. Same flow. | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3001 | 50017 | 7. Same place. Same flow. | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3002 | 50033 | 7. Same place. Same flow. | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3003 | 50050 | 7. Same place. Same flow. | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3004 | 50067 | 7. Same place. Same flow. | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3005 | 50083 | 7. Same place. Same flow. | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3006 | 50100 | 7. Same place. Same flow. | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3007 | 50117 | 7. Same place. Same flow. | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3008 | 50133 | 7. Same place. Same flow. | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3009 | 50150 | 7. Same place. Same flow. | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3010 | 50167 | 7. Same place. Same flow. | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3011 | 50183 | 7. Same place. Same flow. | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3012 | 50200 | 7. Same place. Same flow. | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3013 | 50217 | 7. Same place. Same flow. | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3014 | 50233 | 7. Same place. Same flow. | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3015 | 50250 | 7. Same place. Same flow. | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3016 | 50267 | 7. Same place. Same flow. | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3017 | 50283 | 7. Same place. Same flow. | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3018 | 50300 | 7. Same place. Same flow. | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3019 | 50317 | 7. Same place. Same flow. | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3020 | 50333 | 7. Same place. Same flow. | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3021 | 50350 | 7. Same place. Same flow. | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3022 | 50367 | 7. Same place. Same flow. | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3023 | 50383 | 7. Same place. Same flow. | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3024 | 50400 | 7. Same place. Same flow. | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3025 | 50417 | 7. Same place. Same flow. | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3026 | 50433 | 7. Same place. Same flow. | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3027 | 50450 | 7. Same place. Same flow. | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3028 | 50467 | 7. Same place. Same flow. | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3029 | 50483 | 7. Same place. Same flow. | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3030 | 50500 | 7. Same place. Same flow. | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3031 | 50517 | 7. Same place. Same flow. | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3032 | 50533 | 7. Same place. Same flow. | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3033 | 50550 | 7. Same place. Same flow. | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3034 | 50567 | 7. Same place. Same flow. | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3035 | 50583 | 7. Same place. Same flow. | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3036 | 50600 | 7. Same place. Same flow. | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3037 | 50617 | 7. Same place. Same flow. | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3038 | 50633 | 7. Same place. Same flow. | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3039 | 50650 | 7. Same place. Same flow. | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3040 | 50667 | 7. Same place. Same flow. | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3041 | 50683 | 7. Same place. Same flow. | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3042 | 50700 | 7. Same place. Same flow. | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3043 | 50717 | 7. Same place. Same flow. | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3044 | 50733 | 7. Same place. Same flow. | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3045 | 50750 | 7. Same place. Same flow. | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3046 | 50767 | 7. Same place. Same flow. | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3047 | 50783 | 7. Same place. Same flow. | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3048 | 50800 | 7. Same place. Same flow. | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3049 | 50817 | 7. Same place. Same flow. | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3050 | 50833 | 7. Same place. Same flow. | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3051 | 50850 | 7. Same place. Same flow. | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3052 | 50867 | 7. Same place. Same flow. | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3053 | 50883 | 7. Same place. Same flow. | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3054 | 50900 | 7. Same place. Same flow. | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3055 | 50917 | 7. Same place. Same flow. | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3056 | 50933 | 7. Same place. Same flow. | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3057 | 50950 | 7. Same place. Same flow. | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3058 | 50967 | 7. Same place. Same flow. | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3059 | 50983 | 7. Same place. Same flow. | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3060 | 51000 | 7. Same place. Same flow. | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3061 | 51017 | 7. Same place. Same flow. | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3062 | 51033 | 7. Same place. Same flow. | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3063 | 51050 | 7. Same place. Same flow. | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3064 | 51067 | 7. Same place. Same flow. | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3065 | 51083 | 7. Same place. Same flow. | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3066 | 51100 | 7. Same place. Same flow. | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3067 | 51117 | 7. Same place. Same flow. | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3068 | 51133 | 7. Same place. Same flow. | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3069 | 51150 | 7. Same place. Same flow. | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3070 | 51167 | 7. Same place. Same flow. | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3071 | 51183 | 7. Same place. Same flow. | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3072 | 51200 | 7. Same place. Same flow. | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3073 | 51217 | 7. Same place. Same flow. | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3074 | 51233 | 7. Same place. Same flow. | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3075 | 51250 | 7. Same place. Same flow. | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3076 | 51267 | 7. Same place. Same flow. | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3077 | 51283 | 7. Same place. Same flow. | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3078 | 51300 | 7. Same place. Same flow. | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3079 | 51317 | 7. Same place. Same flow. | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3080 | 51333 | 7. Same place. Same flow. | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3081 | 51350 | 7. Same place. Same flow. | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3082 | 51367 | 7. Same place. Same flow. | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3083 | 51383 | 7. Same place. Same flow. | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3084 | 51400 | 7. Same place. Same flow. | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3085 | 51417 | 7. Same place. Same flow. | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3086 | 51433 | 7. Same place. Same flow. | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3087 | 51450 | 7. Same place. Same flow. | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3088 | 51467 | 7. Same place. Same flow. | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3089 | 51483 | 7. Same place. Same flow. | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3090 | 51500 | 7. Same place. Same flow. | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3091 | 51517 | 7. Same place. Same flow. | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3092 | 51533 | 7. Same place. Same flow. | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3093 | 51550 | 7. Same place. Same flow. | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3094 | 51567 | 7. Same place. Same flow. | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3095 | 51583 | 7. Same place. Same flow. | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3096 | 51600 | 7. Same place. Same flow. | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3097 | 51617 | 7. Same place. Same flow. | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3098 | 51633 | 7. Same place. Same flow. | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3099 | 51650 | 7. Same place. Same flow. | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3100 | 51667 | 7. Same place. Same flow. | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3101 | 51683 | 7. Same place. Same flow. | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3102 | 51700 | 7. Same place. Same flow. | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3103 | 51717 | 7. Same place. Same flow. | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3104 | 51733 | 7. Same place. Same flow. | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3105 | 51750 | 7. Same place. Same flow. | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3106 | 51767 | 7. Same place. Same flow. | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3107 | 51783 | 7. Same place. Same flow. | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3108 | 51800 | 7. Same place. Same flow. | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3109 | 51817 | 7. Same place. Same flow. | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3110 | 51833 | 7. Same place. Same flow. | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3111 | 51850 | 7. Same place. Same flow. | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3112 | 51867 | 7. Same place. Same flow. | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3113 | 51883 | 7. Same place. Same flow. | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3114 | 51900 | 7. Same place. Same flow. | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3115 | 51917 | 7. Same place. Same flow. | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3116 | 51933 | 7. Same place. Same flow. | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3117 | 51950 | 7. Same place. Same flow. | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3118 | 51967 | 7. Same place. Same flow. | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3119 | 51983 | 7. Same place. Same flow. | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3120 | 52000 | 7. Same place. Same flow. | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3121 | 52017 | 7. Same place. Same flow. | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3122 | 52033 | 7. Same place. Same flow. | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3123 | 52050 | 7. Same place. Same flow. | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3124 | 52067 | 7. Same place. Same flow. | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3125 | 52083 | 7. Same place. Same flow. | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3126 | 52100 | 7. Same place. Same flow. | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3127 | 52117 | 7. Same place. Same flow. | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3128 | 52133 | 7. Same place. Same flow. | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3129 | 52150 | 7. Same place. Same flow. | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3130 | 52167 | 7. Same place. Same flow. | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3131 | 52183 | 7. Same place. Same flow. | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3132 | 52200 | 7. Same place. Same flow. | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3133 | 52217 | 7. Same place. Same flow. | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3134 | 52233 | 7. Same place. Same flow. | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3135 | 52250 | 7. Same place. Same flow. | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3136 | 52267 | 7. Same place. Same flow. | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3137 | 52283 | 7. Same place. Same flow. | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3138 | 52300 | 7. Same place. Same flow. | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3139 | 52317 | 7. Same place. Same flow. | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3140 | 52333 | 7. Same place. Same flow. | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3141 | 52350 | 7. Same place. Same flow. | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3142 | 52367 | 7. Same place. Same flow. | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3143 | 52383 | 7. Same place. Same flow. | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3144 | 52400 | 7. Same place. Same flow. | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3145 | 52417 | 7. Same place. Same flow. | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3146 | 52433 | 7. Same place. Same flow. | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3147 | 52450 | 7. Same place. Same flow. | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3148 | 52467 | 7. Same place. Same flow. | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3149 | 52483 | 7. Same place. Same flow. | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3150 | 52500 | 7. Same place. Same flow. | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3151 | 52517 | 7. Same place. Same flow. | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3152 | 52533 | 7. Same place. Same flow. | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3153 | 52550 | 7. Same place. Same flow. | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3154 | 52567 | 7. Same place. Same flow. | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3155 | 52583 | 7. Same place. Same flow. | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3156 | 52600 | 7. Same place. Same flow. | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3157 | 52617 | 7. Same place. Same flow. | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3158 | 52633 | 7. Same place. Same flow. | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3159 | 52650 | 7. Same place. Same flow. | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3160 | 52667 | 7. Same place. Same flow. | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3161 | 52683 | 7. Same place. Same flow. | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3162 | 52700 | 7. Same place. Same flow. | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3163 | 52717 | 7. Same place. Same flow. | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3164 | 52733 | 7. Same place. Same flow. | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3165 | 52750 | 7. Same place. Same flow. | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3166 | 52767 | 7. Same place. Same flow. | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3167 | 52783 | 7. Same place. Same flow. | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3168 | 52800 | 7. Same place. Same flow. | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3169 | 52817 | 7. Same place. Same flow. | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3170 | 52833 | 7. Same place. Same flow. | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3171 | 52850 | 7. Same place. Same flow. | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3172 | 52867 | 7. Same place. Same flow. | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3173 | 52883 | 7. Same place. Same flow. | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3174 | 52900 | 7. Same place. Same flow. | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3175 | 52917 | 7. Same place. Same flow. | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3176 | 52933 | 7. Same place. Same flow. | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3177 | 52950 | 7. Same place. Same flow. | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3178 | 52967 | 7. Same place. Same flow. | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3179 | 52983 | 7. Same place. Same flow. | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3180 | 53000 | 7. Same place. Same flow. | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3181 | 53017 | 7. Same place. Same flow. | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3182 | 53033 | 7. Same place. Same flow. | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3183 | 53050 | 7. Same place. Same flow. | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3184 | 53067 | 7. Same place. Same flow. | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3185 | 53083 | 7. Same place. Same flow. | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3186 | 53100 | 7. Same place. Same flow. | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3187 | 53117 | 7. Same place. Same flow. | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3188 | 53133 | 7. Same place. Same flow. | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3189 | 53150 | 7. Same place. Same flow. | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3190 | 53167 | 7. Same place. Same flow. | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3191 | 53183 | 7. Same place. Same flow. | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3192 | 53200 | 7. Same place. Same flow. | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3193 | 53217 | 7. Same place. Same flow. | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3194 | 53233 | 7. Same place. Same flow. | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3195 | 53250 | 7. Same place. Same flow. | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3196 | 53267 | 7. Same place. Same flow. | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3197 | 53283 | 7. Same place. Same flow. | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3198 | 53300 | 7. Same place. Same flow. | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3199 | 53317 | 7. Same place. Same flow. | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3200 | 53333 | 7. Same place. Same flow. | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3201 | 53350 | 7. Same place. Same flow. | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3202 | 53367 | 7. Same place. Same flow. | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3203 | 53383 | 7. Same place. Same flow. | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3204 | 53400 | 7. Same place. Same flow. | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3205 | 53417 | 7. Same place. Same flow. | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3206 | 53433 | 7. Same place. Same flow. | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3207 | 53450 | 7. Same place. Same flow. | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3208 | 53467 | 7. Same place. Same flow. | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3209 | 53483 | 7. Same place. Same flow. | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3210 | 53500 | 7. Same place. Same flow. | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3211 | 53517 | 7. Same place. Same flow. | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3212 | 53533 | 7. Same place. Same flow. | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3213 | 53550 | 7. Same place. Same flow. | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3214 | 53567 | 7. Same place. Same flow. | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3215 | 53583 | 7. Same place. Same flow. | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3216 | 53600 | 7. Same place. Same flow. | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3217 | 53617 | 7. Same place. Same flow. | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3218 | 53633 | 7. Same place. Same flow. | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3219 | 53650 | 7. Same place. Same flow. | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3220 | 53667 | 7. Same place. Same flow. | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3221 | 53683 | 7. Same place. Same flow. | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3222 | 53700 | 7. Same place. Same flow. | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3223 | 53717 | 7. Same place. Same flow. | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3224 | 53733 | 7. Same place. Same flow. | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3225 | 53750 | 7. Same place. Same flow. | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3226 | 53767 | 7. Same place. Same flow. | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3227 | 53783 | 7. Same place. Same flow. | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3228 | 53800 | 7. Same place. Same flow. | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3229 | 53817 | 7. Same place. Same flow. | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3230 | 53833 | 7. Same place. Same flow. | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3231 | 53850 | 7. Same place. Same flow. | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3232 | 53867 | 7. Same place. Same flow. | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3233 | 53883 | 7. Same place. Same flow. | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3234 | 53900 | 7. Same place. Same flow. | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3235 | 53917 | 7. Same place. Same flow. | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3236 | 53933 | 7. Same place. Same flow. | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3237 | 53950 | 7. Same place. Same flow. | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3238 | 53967 | 7. Same place. Same flow. | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3239 | 53983 | 7. Same place. Same flow. | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3240 | 54000 | 7. Same place. Same flow. | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3241 | 54017 | 7. Same place. Same flow. | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3242 | 54033 | 7. Same place. Same flow. | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3243 | 54050 | 7. Same place. Same flow. | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3244 | 54067 | 7. Same place. Same flow. | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3245 | 54083 | 7. Same place. Same flow. | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3246 | 54100 | 7. Same place. Same flow. | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3247 | 54117 | 7. Same place. Same flow. | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3248 | 54133 | 7. Same place. Same flow. | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3249 | 54150 | 7. Same place. Same flow. | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3250 | 54167 | 7. Same place. Same flow. | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3251 | 54183 | 7. Same place. Same flow. | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3252 | 54200 | 7. Same place. Same flow. | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3253 | 54217 | 7. Same place. Same flow. | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3254 | 54233 | 7. Same place. Same flow. | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3255 | 54250 | 7. Same place. Same flow. | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3256 | 54267 | 7. Same place. Same flow. | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3257 | 54283 | 7. Same place. Same flow. | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3258 | 54300 | 7. Same place. Same flow. | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3259 | 54317 | 7. Same place. Same flow. | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3260 | 54333 | 7. Same place. Same flow. | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3261 | 54350 | 7. Same place. Same flow. | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3262 | 54367 | 7. Same place. Same flow. | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3263 | 54383 | 7. Same place. Same flow. | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3264 | 54400 | 7. Same place. Same flow. | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3265 | 54417 | 7. Same place. Same flow. | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3266 | 54433 | 7. Same place. Same flow. | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3267 | 54450 | 7. Same place. Same flow. | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3268 | 54467 | 7. Same place. Same flow. | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3269 | 54483 | 7. Same place. Same flow. | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3270 | 54500 | 7. Same place. Same flow. | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3271 | 54517 | 7. Same place. Same flow. | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3272 | 54533 | 7. Same place. Same flow. | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3273 | 54550 | 7. Same place. Same flow. | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3274 | 54567 | 7. Same place. Same flow. | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3275 | 54583 | 7. Same place. Same flow. | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3276 | 54600 | 7. Same place. Same flow. | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3277 | 54617 | 7. Same place. Same flow. | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3278 | 54633 | 7. Same place. Same flow. | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3279 | 54650 | 7. Same place. Same flow. | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3280 | 54667 | 7. Same place. Same flow. | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3281 | 54683 | 7. Same place. Same flow. | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3282 | 54700 | 7. Same place. Same flow. | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3283 | 54717 | 7. Same place. Same flow. | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3284 | 54733 | 7. Same place. Same flow. | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3285 | 54750 | 7. Same place. Same flow. | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3286 | 54767 | 7. Same place. Same flow. | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3287 | 54783 | 7. Same place. Same flow. | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3288 | 54800 | 7. Same place. Same flow. | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3289 | 54817 | 7. Same place. Same flow. | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3290 | 54833 | 7. Same place. Same flow. | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3291 | 54850 | 7. Same place. Same flow. | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3292 | 54867 | 7. Same place. Same flow. | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3293 | 54883 | 7. Same place. Same flow. | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3294 | 54900 | 7. Same place. Same flow. | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3295 | 54917 | 7. Same place. Same flow. | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3296 | 54933 | 7. Same place. Same flow. | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3297 | 54950 | 7. Same place. Same flow. | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3298 | 54967 | 7. Same place. Same flow. | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3299 | 54983 | 7. Same place. Same flow. | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3300 | 55000 | 7. Same place. Same flow. | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3301 | 55017 | 7. Same place. Same flow. | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3302 | 55033 | 7. Same place. Same flow. | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3303 | 55050 | 7. Same place. Same flow. | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3304 | 55067 | 7. Same place. Same flow. | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3305 | 55083 | 7. Same place. Same flow. | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3306 | 55100 | 7. Same place. Same flow. | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3307 | 55117 | 7. Same place. Same flow. | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3308 | 55133 | 7. Same place. Same flow. | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3309 | 55150 | 7. Same place. Same flow. | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3310 | 55167 | 7. Same place. Same flow. | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3311 | 55183 | 7. Same place. Same flow. | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3312 | 55200 | 7. Same place. Same flow. | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3313 | 55217 | 7. Same place. Same flow. | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3314 | 55233 | 7. Same place. Same flow. | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3315 | 55250 | 7. Same place. Same flow. | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3316 | 55267 | 7. Same place. Same flow. | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3317 | 55283 | 7. Same place. Same flow. | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3318 | 55300 | 7. Same place. Same flow. | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3319 | 55317 | 7. Same place. Same flow. | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3320 | 55333 | 7. Same place. Same flow. | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3321 | 55350 | 7. Same place. Same flow. | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3322 | 55367 | 7. Same place. Same flow. | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3323 | 55383 | 7. Same place. Same flow. | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3324 | 55400 | 7. Same place. Same flow. | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3325 | 55417 | 7. Same place. Same flow. | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3326 | 55433 | 7. Same place. Same flow. | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3327 | 55450 | 7. Same place. Same flow. | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3328 | 55467 | 7. Same place. Same flow. | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3329 | 55483 | 7. Same place. Same flow. | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3330 | 55500 | 7. Same place. Same flow. | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3331 | 55517 | 7. Same place. Same flow. | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3332 | 55533 | 7. Same place. Same flow. | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3333 | 55550 | 7. Same place. Same flow. | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3334 | 55567 | 7. Same place. Same flow. | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3335 | 55583 | 7. Same place. Same flow. | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3336 | 55600 | 7. Same place. Same flow. | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3337 | 55617 | 7. Same place. Same flow. | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3338 | 55633 | 7. Same place. Same flow. | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3339 | 55650 | 7. Same place. Same flow. | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3340 | 55667 | 7. Same place. Same flow. | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3341 | 55683 | 7. Same place. Same flow. | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3342 | 55700 | 7. Same place. Same flow. | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3343 | 55717 | 7. Same place. Same flow. | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3344 | 55733 | 7. Same place. Same flow. | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3345 | 55750 | 7. Same place. Same flow. | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3346 | 55767 | 7. Same place. Same flow. | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3347 | 55783 | 7. Same place. Same flow. | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3348 | 55800 | 7. Same place. Same flow. | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3349 | 55817 | 7. Same place. Same flow. | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3350 | 55833 | 7. Same place. Same flow. | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3351 | 55850 | 7. Same place. Same flow. | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3352 | 55867 | 7. Same place. Same flow. | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3353 | 55883 | 7. Same place. Same flow. | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3354 | 55900 | 7. Same place. Same flow. | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3355 | 55917 | 7. Same place. Same flow. | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3356 | 55933 | 7. Same place. Same flow. | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3357 | 55950 | 7. Same place. Same flow. | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3358 | 55967 | 7. Same place. Same flow. | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3359 | 55983 | 7. Same place. Same flow. | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3360 | 56000 | 7. Same place. Same flow. | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3361 | 56017 | 7. Same place. Same flow. | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3362 | 56033 | 7. Same place. Same flow. | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3363 | 56050 | 7. Same place. Same flow. | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3364 | 56067 | 7. Same place. Same flow. | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3365 | 56083 | 7. Same place. Same flow. | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3366 | 56100 | 7. Same place. Same flow. | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3367 | 56117 | 7. Same place. Same flow. | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3368 | 56133 | 7. Same place. Same flow. | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3369 | 56150 | 7. Same place. Same flow. | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3370 | 56167 | 7. Same place. Same flow. | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3371 | 56183 | 7. Same place. Same flow. | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3372 | 56200 | 7. Same place. Same flow. | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3373 | 56217 | 7. Same place. Same flow. | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3374 | 56233 | 7. Same place. Same flow. | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3375 | 56250 | 7. Same place. Same flow. | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3376 | 56267 | 7. Same place. Same flow. | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3377 | 56283 | 7. Same place. Same flow. | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3378 | 56300 | 7. Same place. Same flow. | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3379 | 56317 | 7. Same place. Same flow. | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3380 | 56333 | 7. Same place. Same flow. | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3381 | 56350 | 7. Same place. Same flow. | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3382 | 56367 | 7. Same place. Same flow. | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3383 | 56383 | 7. Same place. Same flow. | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3384 | 56400 | 7. Same place. Same flow. | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3385 | 56417 | 7. Same place. Same flow. | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3386 | 56433 | 7. Same place. Same flow. | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3387 | 56450 | 7. Same place. Same flow. | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3388 | 56467 | 7. Same place. Same flow. | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3389 | 56483 | 7. Same place. Same flow. | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3390 | 56500 | 7. Same place. Same flow. | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3391 | 56517 | 7. Same place. Same flow. | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3392 | 56533 | 7. Same place. Same flow. | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3393 | 56550 | 7. Same place. Same flow. | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3394 | 56567 | 7. Same place. Same flow. | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3395 | 56583 | 7. Same place. Same flow. | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3396 | 56600 | 7. Same place. Same flow. | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3397 | 56617 | 7. Same place. Same flow. | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3398 | 56633 | 7. Same place. Same flow. | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3399 | 56650 | 7. Same place. Same flow. | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3400 | 56667 | 7. Same place. Same flow. | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3401 | 56683 | 7. Same place. Same flow. | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3402 | 56700 | 7. Same place. Same flow. | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3403 | 56717 | 7. Same place. Same flow. | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3404 | 56733 | 7. Same place. Same flow. | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3405 | 56750 | 7. Same place. Same flow. | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3406 | 56767 | 7. Same place. Same flow. | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3407 | 56783 | 7. Same place. Same flow. | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3408 | 56800 | 7. Same place. Same flow. | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3409 | 56817 | 7. Same place. Same flow. | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3410 | 56833 | 7. Same place. Same flow. | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3411 | 56850 | 7. Same place. Same flow. | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3412 | 56867 | 7. Same place. Same flow. | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3413 | 56883 | 7. Same place. Same flow. | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3414 | 56900 | 7. Same place. Same flow. | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3415 | 56917 | 7. Same place. Same flow. | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3416 | 56933 | 7. Same place. Same flow. | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3417 | 56950 | 7. Same place. Same flow. | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3418 | 56967 | 7. Same place. Same flow. | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3419 | 56983 | 7. Same place. Same flow. | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3420 | 57000 | 7. Same place. Same flow. | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3421 | 57017 | 7. Same place. Same flow. | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3422 | 57033 | 7. Same place. Same flow. | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3423 | 57050 | 7. Same place. Same flow. | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3424 | 57067 | 7. Same place. Same flow. | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3425 | 57083 | 7. Same place. Same flow. | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3426 | 57100 | 7. Same place. Same flow. | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3427 | 57117 | 7. Same place. Same flow. | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3428 | 57133 | 7. Same place. Same flow. | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3429 | 57150 | 7. Same place. Same flow. | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3430 | 57167 | 7. Same place. Same flow. | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3431 | 57183 | 7. Same place. Same flow. | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3432 | 57200 | 7. Same place. Same flow. | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3433 | 57217 | 7. Same place. Same flow. | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3434 | 57233 | 7. Same place. Same flow. | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3435 | 57250 | 7. Same place. Same flow. | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3436 | 57267 | 7. Same place. Same flow. | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3437 | 57283 | 7. Same place. Same flow. | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3438 | 57300 | 7. Same place. Same flow. | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3439 | 57317 | 7. Same place. Same flow. | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3440 | 57333 | 7. Same place. Same flow. | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3441 | 57350 | 7. Same place. Same flow. | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3442 | 57367 | 7. Same place. Same flow. | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3443 | 57383 | 7. Same place. Same flow. | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3444 | 57400 | 7. Same place. Same flow. | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3445 | 57417 | 7. Same place. Same flow. | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3446 | 57433 | 7. Same place. Same flow. | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3447 | 57450 | 7. Same place. Same flow. | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3448 | 57467 | 7. Same place. Same flow. | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3449 | 57483 | 7. Same place. Same flow. | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3450 | 57500 | 7. Same place. Same flow. | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3451 | 57517 | 7. Same place. Same flow. | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3452 | 57533 | 7. Same place. Same flow. | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3453 | 57550 | 7. Same place. Same flow. | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3454 | 57567 | 7. Same place. Same flow. | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3455 | 57583 | 7. Same place. Same flow. | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3456 | 57600 | 8. No more choosing, just results + projects | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3457 | 57617 | 8. No more choosing, just results + projects | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3458 | 57633 | 8. No more choosing, just results + projects | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3459 | 57650 | 8. No more choosing, just results + projects | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3460 | 57667 | 8. No more choosing, just results + projects | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3461 | 57683 | 8. No more choosing, just results + projects | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3462 | 57700 | 8. No more choosing, just results + projects | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3463 | 57717 | 8. No more choosing, just results + projects | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3464 | 57733 | 8. No more choosing, just results + projects | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3465 | 57750 | 8. No more choosing, just results + projects | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3466 | 57767 | 8. No more choosing, just results + projects | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3467 | 57783 | 8. No more choosing, just results + projects | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3468 | 57800 | 8. No more choosing, just results + projects | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3469 | 57817 | 8. No more choosing, just results + projects | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3470 | 57833 | 8. No more choosing, just results + projects | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3471 | 57850 | 8. No more choosing, just results + projects | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3472 | 57867 | 8. No more choosing, just results + projects | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3473 | 57883 | 8. No more choosing, just results + projects | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3474 | 57900 | 8. No more choosing, just results + projects | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3475 | 57917 | 8. No more choosing, just results + projects | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3476 | 57933 | 8. No more choosing, just results + projects | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3477 | 57950 | 8. No more choosing, just results + projects | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3478 | 57967 | 8. No more choosing, just results + projects | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3479 | 57983 | 8. No more choosing, just results + projects | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3480 | 58000 | 8. No more choosing, just results + projects | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3481 | 58017 | 8. No more choosing, just results + projects | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3482 | 58033 | 8. No more choosing, just results + projects | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3483 | 58050 | 8. No more choosing, just results + projects | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3484 | 58067 | 8. No more choosing, just results + projects | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3485 | 58083 | 8. No more choosing, just results + projects | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3486 | 58100 | 8. No more choosing, just results + projects | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3487 | 58117 | 8. No more choosing, just results + projects | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3488 | 58133 | 8. No more choosing, just results + projects | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3489 | 58150 | 8. No more choosing, just results + projects | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3490 | 58167 | 8. No more choosing, just results + projects | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3491 | 58183 | 8. No more choosing, just results + projects | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3492 | 58200 | 8. No more choosing, just results + projects | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3493 | 58217 | 8. No more choosing, just results + projects | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3494 | 58233 | 8. No more choosing, just results + projects | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3495 | 58250 | 8. No more choosing, just results + projects | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3496 | 58267 | 8. No more choosing, just results + projects | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3497 | 58283 | 8. No more choosing, just results + projects | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3498 | 58300 | 8. No more choosing, just results + projects | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3499 | 58317 | 8. No more choosing, just results + projects | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3500 | 58333 | 8. No more choosing, just results + projects | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3501 | 58350 | 8. No more choosing, just results + projects | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3502 | 58367 | 8. No more choosing, just results + projects | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3503 | 58383 | 8. No more choosing, just results + projects | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3504 | 58400 | 8. No more choosing, just results + projects | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3505 | 58417 | 8. No more choosing, just results + projects | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3506 | 58433 | 8. No more choosing, just results + projects | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3507 | 58450 | 8. No more choosing, just results + projects | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3508 | 58467 | 8. No more choosing, just results + projects | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3509 | 58483 | 8. No more choosing, just results + projects | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3510 | 58500 | 8. No more choosing, just results + projects | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3511 | 58517 | 8. No more choosing, just results + projects | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3512 | 58533 | 8. No more choosing, just results + projects | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3513 | 58550 | 8. No more choosing, just results + projects | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3514 | 58567 | 8. No more choosing, just results + projects | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3515 | 58583 | 8. No more choosing, just results + projects | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3516 | 58600 | 8. No more choosing, just results + projects | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3517 | 58617 | 8. No more choosing, just results + projects | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3518 | 58633 | 8. No more choosing, just results + projects | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3519 | 58650 | 8. No more choosing, just results + projects | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3520 | 58667 | 8. No more choosing, just results + projects | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3521 | 58683 | 8. No more choosing, just results + projects | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3522 | 58700 | 8. No more choosing, just results + projects | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3523 | 58717 | 8. No more choosing, just results + projects | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3524 | 58733 | 8. No more choosing, just results + projects | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3525 | 58750 | 8. No more choosing, just results + projects | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3526 | 58767 | 8. No more choosing, just results + projects | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3527 | 58783 | 8. No more choosing, just results + projects | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3528 | 58800 | 8. No more choosing, just results + projects | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3529 | 58817 | 8. No more choosing, just results + projects | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3530 | 58833 | 8. No more choosing, just results + projects | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3531 | 58850 | 8. No more choosing, just results + projects | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3532 | 58867 | 8. No more choosing, just results + projects | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3533 | 58883 | 8. No more choosing, just results + projects | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3534 | 58900 | 8. No more choosing, just results + projects | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3535 | 58917 | 8. No more choosing, just results + projects | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3536 | 58933 | 8. No more choosing, just results + projects | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3537 | 58950 | 8. No more choosing, just results + projects | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3538 | 58967 | 8. No more choosing, just results + projects | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3539 | 58983 | 8. No more choosing, just results + projects | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3540 | 59000 | 8. No more choosing, just results + projects | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3541 | 59017 | 8. No more choosing, just results + projects | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3542 | 59033 | 8. No more choosing, just results + projects | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3543 | 59050 | 8. No more choosing, just results + projects | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3544 | 59067 | 8. No more choosing, just results + projects | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3545 | 59083 | 8. No more choosing, just results + projects | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3546 | 59100 | 8. No more choosing, just results + projects | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3547 | 59117 | 8. No more choosing, just results + projects | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3548 | 59133 | 8. No more choosing, just results + projects | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3549 | 59150 | 8. No more choosing, just results + projects | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3550 | 59167 | 8. No more choosing, just results + projects | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3551 | 59183 | 8. No more choosing, just results + projects | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3552 | 59200 | 8. No more choosing, just results + projects | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3553 | 59217 | 8. No more choosing, just results + projects | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3554 | 59233 | 8. No more choosing, just results + projects | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3555 | 59250 | 8. No more choosing, just results + projects | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3556 | 59267 | 8. No more choosing, just results + projects | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3557 | 59283 | 8. No more choosing, just results + projects | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3558 | 59300 | 8. No more choosing, just results + projects | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3559 | 59317 | 8. No more choosing, just results + projects | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3560 | 59333 | 8. No more choosing, just results + projects | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3561 | 59350 | 8. No more choosing, just results + projects | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3562 | 59367 | 8. No more choosing, just results + projects | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3563 | 59383 | 8. No more choosing, just results + projects | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3564 | 59400 | 8. No more choosing, just results + projects | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3565 | 59417 | 8. No more choosing, just results + projects | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3566 | 59433 | 8. No more choosing, just results + projects | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3567 | 59450 | 8. No more choosing, just results + projects | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3568 | 59467 | 8. No more choosing, just results + projects | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3569 | 59483 | 8. No more choosing, just results + projects | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3570 | 59500 | 8. No more choosing, just results + projects | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3571 | 59517 | 8. No more choosing, just results + projects | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3572 | 59533 | 8. No more choosing, just results + projects | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3573 | 59550 | 8. No more choosing, just results + projects | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3574 | 59567 | 8. No more choosing, just results + projects | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3575 | 59583 | 8. No more choosing, just results + projects | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3576 | 59600 | 8. No more choosing, just results + projects | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3577 | 59617 | 8. No more choosing, just results + projects | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3578 | 59633 | 8. No more choosing, just results + projects | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3579 | 59650 | 8. No more choosing, just results + projects | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3580 | 59667 | 8. No more choosing, just results + projects | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3581 | 59683 | 8. No more choosing, just results + projects | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3582 | 59700 | 8. No more choosing, just results + projects | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3583 | 59717 | 8. No more choosing, just results + projects | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3584 | 59733 | 8. No more choosing, just results + projects | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3585 | 59750 | 8. No more choosing, just results + projects | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3586 | 59767 | 8. No more choosing, just results + projects | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3587 | 59783 | 8. No more choosing, just results + projects | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3588 | 59800 | 8. No more choosing, just results + projects | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3589 | 59817 | 8. No more choosing, just results + projects | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3590 | 59833 | 8. No more choosing, just results + projects | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3591 | 59850 | 8. No more choosing, just results + projects | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3592 | 59867 | 8. No more choosing, just results + projects | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3593 | 59883 | 8. No more choosing, just results + projects | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3594 | 59900 | 8. No more choosing, just results + projects | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3595 | 59917 | 8. No more choosing, just results + projects | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3596 | 59933 | 8. No more choosing, just results + projects | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3597 | 59950 | 8. No more choosing, just results + projects | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3598 | 59967 | 8. No more choosing, just results + projects | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3599 | 59983 | 8. No more choosing, just results + projects | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3600 | 60000 | 8. No more choosing, just results + projects | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3601 | 60017 | 8. No more choosing, just results + projects | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3602 | 60033 | 8. No more choosing, just results + projects | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3603 | 60050 | 8. No more choosing, just results + projects | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3604 | 60067 | 8. No more choosing, just results + projects | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3605 | 60083 | 8. No more choosing, just results + projects | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3606 | 60100 | 8. No more choosing, just results + projects | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3607 | 60117 | 8. No more choosing, just results + projects | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3608 | 60133 | 8. No more choosing, just results + projects | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3609 | 60150 | 8. No more choosing, just results + projects | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3610 | 60167 | 8. No more choosing, just results + projects | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3611 | 60183 | 8. No more choosing, just results + projects | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3612 | 60200 | 8. No more choosing, just results + projects | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3613 | 60217 | 8. No more choosing, just results + projects | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3614 | 60233 | 8. No more choosing, just results + projects | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3615 | 60250 | 8. No more choosing, just results + projects | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3616 | 60267 | 8. No more choosing, just results + projects | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3617 | 60283 | 8. No more choosing, just results + projects | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3618 | 60300 | 8. No more choosing, just results + projects | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3619 | 60317 | 8. No more choosing, just results + projects | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3620 | 60333 | 8. No more choosing, just results + projects | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3621 | 60350 | 8. No more choosing, just results + projects | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3622 | 60367 | 8. No more choosing, just results + projects | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3623 | 60383 | 8. No more choosing, just results + projects | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3624 | 60400 | 8. No more choosing, just results + projects | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3625 | 60417 | 8. No more choosing, just results + projects | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3626 | 60433 | 8. No more choosing, just results + projects | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3627 | 60450 | 8. No more choosing, just results + projects | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3628 | 60467 | 8. No more choosing, just results + projects | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3629 | 60483 | 8. No more choosing, just results + projects | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3630 | 60500 | 8. No more choosing, just results + projects | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3631 | 60517 | 8. No more choosing, just results + projects | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3632 | 60533 | 8. No more choosing, just results + projects | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3633 | 60550 | 8. No more choosing, just results + projects | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3634 | 60567 | 8. No more choosing, just results + projects | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3635 | 60583 | 8. No more choosing, just results + projects | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3636 | 60600 | 8. No more choosing, just results + projects | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3637 | 60617 | 8. No more choosing, just results + projects | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3638 | 60633 | 8. No more choosing, just results + projects | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3639 | 60650 | 8. No more choosing, just results + projects | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3640 | 60667 | 8. No more choosing, just results + projects | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3641 | 60683 | 8. No more choosing, just results + projects | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3642 | 60700 | 8. No more choosing, just results + projects | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3643 | 60717 | 8. No more choosing, just results + projects | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3644 | 60733 | 8. No more choosing, just results + projects | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3645 | 60750 | 8. No more choosing, just results + projects | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3646 | 60767 | 8. No more choosing, just results + projects | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3647 | 60783 | 8. No more choosing, just results + projects | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3648 | 60800 | 8. No more choosing, just results + projects | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3649 | 60817 | 8. No more choosing, just results + projects | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3650 | 60833 | 8. No more choosing, just results + projects | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3651 | 60850 | 8. No more choosing, just results + projects | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3652 | 60867 | 8. No more choosing, just results + projects | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3653 | 60883 | 8. No more choosing, just results + projects | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3654 | 60900 | 8. No more choosing, just results + projects | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3655 | 60917 | 8. No more choosing, just results + projects | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3656 | 60933 | 8. No more choosing, just results + projects | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3657 | 60950 | 8. No more choosing, just results + projects | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3658 | 60967 | 8. No more choosing, just results + projects | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3659 | 60983 | 8. No more choosing, just results + projects | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3660 | 61000 | 8. No more choosing, just results + projects | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3661 | 61017 | 8. No more choosing, just results + projects | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3662 | 61033 | 8. No more choosing, just results + projects | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3663 | 61050 | 8. No more choosing, just results + projects | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3664 | 61067 | 8. No more choosing, just results + projects | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3665 | 61083 | 8. No more choosing, just results + projects | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3666 | 61100 | 8. No more choosing, just results + projects | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3667 | 61117 | 8. No more choosing, just results + projects | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3668 | 61133 | 8. No more choosing, just results + projects | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3669 | 61150 | 8. No more choosing, just results + projects | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3670 | 61167 | 8. No more choosing, just results + projects | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3671 | 61183 | 8. No more choosing, just results + projects | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3672 | 61200 | 8. No more choosing, just results + projects | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3673 | 61217 | 8. No more choosing, just results + projects | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3674 | 61233 | 8. No more choosing, just results + projects | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3675 | 61250 | 8. No more choosing, just results + projects | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3676 | 61267 | 8. No more choosing, just results + projects | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3677 | 61283 | 8. No more choosing, just results + projects | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3678 | 61300 | 8. No more choosing, just results + projects | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3679 | 61317 | 8. No more choosing, just results + projects | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3680 | 61333 | 8. No more choosing, just results + projects | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3681 | 61350 | 8. No more choosing, just results + projects | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3682 | 61367 | 8. No more choosing, just results + projects | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3683 | 61383 | 8. No more choosing, just results + projects | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3684 | 61400 | 8. No more choosing, just results + projects | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3685 | 61417 | 8. No more choosing, just results + projects | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3686 | 61433 | 8. No more choosing, just results + projects | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3687 | 61450 | 8. No more choosing, just results + projects | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3688 | 61467 | 8. No more choosing, just results + projects | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3689 | 61483 | 8. No more choosing, just results + projects | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3690 | 61500 | 8. No more choosing, just results + projects | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3691 | 61517 | 8. No more choosing, just results + projects | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3692 | 61533 | 8. No more choosing, just results + projects | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3693 | 61550 | 8. No more choosing, just results + projects | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3694 | 61567 | 8. No more choosing, just results + projects | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3695 | 61583 | 8. No more choosing, just results + projects | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3696 | 61600 | 8. No more choosing, just results + projects | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3697 | 61617 | 8. No more choosing, just results + projects | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3698 | 61633 | 8. No more choosing, just results + projects | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3699 | 61650 | 8. No more choosing, just results + projects | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3700 | 61667 | 8. No more choosing, just results + projects | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3701 | 61683 | 8. No more choosing, just results + projects | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3702 | 61700 | 8. No more choosing, just results + projects | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3703 | 61717 | 8. No more choosing, just results + projects | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3704 | 61733 | 8. No more choosing, just results + projects | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3705 | 61750 | 8. No more choosing, just results + projects | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3706 | 61767 | 8. No more choosing, just results + projects | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3707 | 61783 | 8. No more choosing, just results + projects | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3708 | 61800 | 8. No more choosing, just results + projects | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3709 | 61817 | 8. No more choosing, just results + projects | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3710 | 61833 | 8. No more choosing, just results + projects | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3711 | 61850 | 8. No more choosing, just results + projects | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3712 | 61867 | 8. No more choosing, just results + projects | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3713 | 61883 | 8. No more choosing, just results + projects | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3714 | 61900 | 8. No more choosing, just results + projects | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3715 | 61917 | 8. No more choosing, just results + projects | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3716 | 61933 | 8. No more choosing, just results + projects | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3717 | 61950 | 8. No more choosing, just results + projects | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3718 | 61967 | 8. No more choosing, just results + projects | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3719 | 61983 | 8. No more choosing, just results + projects | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3720 | 62000 | 8. No more choosing, just results + projects | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3721 | 62017 | 8. No more choosing, just results + projects | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3722 | 62033 | 8. No more choosing, just results + projects | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3723 | 62050 | 8. No more choosing, just results + projects | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3724 | 62067 | 8. No more choosing, just results + projects | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3725 | 62083 | 8. No more choosing, just results + projects | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3726 | 62100 | 8. No more choosing, just results + projects | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3727 | 62117 | 8. No more choosing, just results + projects | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3728 | 62133 | 8. No more choosing, just results + projects | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3729 | 62150 | 8. No more choosing, just results + projects | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3730 | 62167 | 8. No more choosing, just results + projects | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3731 | 62183 | 8. No more choosing, just results + projects | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3732 | 62200 | 8. No more choosing, just results + projects | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3733 | 62217 | 8. No more choosing, just results + projects | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3734 | 62233 | 8. No more choosing, just results + projects | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3735 | 62250 | 8. No more choosing, just results + projects | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3736 | 62267 | 8. No more choosing, just results + projects | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3737 | 62283 | 8. No more choosing, just results + projects | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3738 | 62300 | 8. No more choosing, just results + projects | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3739 | 62317 | 8. No more choosing, just results + projects | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3740 | 62333 | 8. No more choosing, just results + projects | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3741 | 62350 | 8. No more choosing, just results + projects | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3742 | 62367 | 8. No more choosing, just results + projects | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3743 | 62383 | 8. No more choosing, just results + projects | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3744 | 62400 | 8. No more choosing, just results + projects | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3745 | 62417 | 8. No more choosing, just results + projects | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3746 | 62433 | 8. No more choosing, just results + projects | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3747 | 62450 | 8. No more choosing, just results + projects | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3748 | 62467 | 8. No more choosing, just results + projects | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3749 | 62483 | 8. No more choosing, just results + projects | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3750 | 62500 | 8. No more choosing, just results + projects | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3751 | 62517 | 8. No more choosing, just results + projects | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3752 | 62533 | 8. No more choosing, just results + projects | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3753 | 62550 | 8. No more choosing, just results + projects | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3754 | 62567 | 8. No more choosing, just results + projects | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3755 | 62583 | 8. No more choosing, just results + projects | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3756 | 62600 | 8. No more choosing, just results + projects | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3757 | 62617 | 8. No more choosing, just results + projects | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3758 | 62633 | 8. No more choosing, just results + projects | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3759 | 62650 | 8. No more choosing, just results + projects | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3760 | 62667 | 8. No more choosing, just results + projects | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3761 | 62683 | 8. No more choosing, just results + projects | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3762 | 62700 | 8. No more choosing, just results + projects | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3763 | 62717 | 8. No more choosing, just results + projects | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3764 | 62733 | 8. No more choosing, just results + projects | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3765 | 62750 | 8. No more choosing, just results + projects | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3766 | 62767 | 8. No more choosing, just results + projects | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3767 | 62783 | 8. No more choosing, just results + projects | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3768 | 62800 | 8. No more choosing, just results + projects | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3769 | 62817 | 8. No more choosing, just results + projects | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3770 | 62833 | 8. No more choosing, just results + projects | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3771 | 62850 | 8. No more choosing, just results + projects | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3772 | 62867 | 8. No more choosing, just results + projects | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3773 | 62883 | 8. No more choosing, just results + projects | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3774 | 62900 | 8. No more choosing, just results + projects | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3775 | 62917 | 8. No more choosing, just results + projects | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3776 | 62933 | 8. No more choosing, just results + projects | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3777 | 62950 | 8. No more choosing, just results + projects | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3778 | 62967 | 8. No more choosing, just results + projects | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3779 | 62983 | 8. No more choosing, just results + projects | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3780 | 63000 | 8. No more choosing, just results + projects | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3781 | 63017 | 8. No more choosing, just results + projects | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3782 | 63033 | 8. No more choosing, just results + projects | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3783 | 63050 | 8. No more choosing, just results + projects | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3784 | 63067 | 8. No more choosing, just results + projects | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3785 | 63083 | 8. No more choosing, just results + projects | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3786 | 63100 | 8. No more choosing, just results + projects | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3787 | 63117 | 8. No more choosing, just results + projects | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3788 | 63133 | 8. No more choosing, just results + projects | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3789 | 63150 | 8. No more choosing, just results + projects | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3790 | 63167 | 8. No more choosing, just results + projects | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3791 | 63183 | 8. No more choosing, just results + projects | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3792 | 63200 | 8. No more choosing, just results + projects | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3793 | 63217 | 8. No more choosing, just results + projects | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3794 | 63233 | 8. No more choosing, just results + projects | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3795 | 63250 | 8. No more choosing, just results + projects | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3796 | 63267 | 8. No more choosing, just results + projects | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3797 | 63283 | 8. No more choosing, just results + projects | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3798 | 63300 | 8. No more choosing, just results + projects | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3799 | 63317 | 8. No more choosing, just results + projects | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3800 | 63333 | 8. No more choosing, just results + projects | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3801 | 63350 | 8. No more choosing, just results + projects | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3802 | 63367 | 8. No more choosing, just results + projects | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3803 | 63383 | 8. No more choosing, just results + projects | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3804 | 63400 | 8. No more choosing, just results + projects | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3805 | 63417 | 8. No more choosing, just results + projects | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3806 | 63433 | 8. No more choosing, just results + projects | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3807 | 63450 | 8. No more choosing, just results + projects | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3808 | 63467 | 8. No more choosing, just results + projects | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3809 | 63483 | 8. No more choosing, just results + projects | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3810 | 63500 | 8. No more choosing, just results + projects | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3811 | 63517 | 8. No more choosing, just results + projects | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3812 | 63533 | 8. No more choosing, just results + projects | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3813 | 63550 | 8. No more choosing, just results + projects | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3814 | 63567 | 8. No more choosing, just results + projects | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3815 | 63583 | 8. No more choosing, just results + projects | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3816 | 63600 | 8. No more choosing, just results + projects | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3817 | 63617 | 8. No more choosing, just results + projects | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3818 | 63633 | 8. No more choosing, just results + projects | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3819 | 63650 | 8. No more choosing, just results + projects | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3820 | 63667 | 8. No more choosing, just results + projects | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3821 | 63683 | 8. No more choosing, just results + projects | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3822 | 63700 | 8. No more choosing, just results + projects | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3823 | 63717 | 8. No more choosing, just results + projects | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3824 | 63733 | 8. No more choosing, just results + projects | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3825 | 63750 | 8. No more choosing, just results + projects | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3826 | 63767 | 8. No more choosing, just results + projects | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3827 | 63783 | 8. No more choosing, just results + projects | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3828 | 63800 | 8. No more choosing, just results + projects | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3829 | 63817 | 8. No more choosing, just results + projects | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3830 | 63833 | 8. No more choosing, just results + projects | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3831 | 63850 | 8. No more choosing, just results + projects | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3832 | 63867 | 8. No more choosing, just results + projects | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3833 | 63883 | 8. No more choosing, just results + projects | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3834 | 63900 | 8. No more choosing, just results + projects | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3835 | 63917 | 8. No more choosing, just results + projects | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3836 | 63933 | 8. No more choosing, just results + projects | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3837 | 63950 | 8. No more choosing, just results + projects | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3838 | 63967 | 8. No more choosing, just results + projects | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3839 | 63983 | 8. No more choosing, just results + projects | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3840 | 64000 | 8. No more choosing, just results + projects | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3841 | 64017 | 8. No more choosing, just results + projects | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3842 | 64033 | 8. No more choosing, just results + projects | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3843 | 64050 | 8. No more choosing, just results + projects | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3844 | 64067 | 8. No more choosing, just results + projects | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3845 | 64083 | 8. No more choosing, just results + projects | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3846 | 64100 | 8. No more choosing, just results + projects | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3847 | 64117 | 8. No more choosing, just results + projects | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3848 | 64133 | 8. No more choosing, just results + projects | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3849 | 64150 | 8. No more choosing, just results + projects | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3850 | 64167 | 8. No more choosing, just results + projects | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3851 | 64183 | 8. No more choosing, just results + projects | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3852 | 64200 | 8. No more choosing, just results + projects | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3853 | 64217 | 8. No more choosing, just results + projects | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3854 | 64233 | 8. No more choosing, just results + projects | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3855 | 64250 | 8. No more choosing, just results + projects | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3856 | 64267 | 8. No more choosing, just results + projects | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3857 | 64283 | 8. No more choosing, just results + projects | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3858 | 64300 | 8. No more choosing, just results + projects | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3859 | 64317 | 8. No more choosing, just results + projects | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3860 | 64333 | 8. No more choosing, just results + projects | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3861 | 64350 | 8. No more choosing, just results + projects | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3862 | 64367 | 8. No more choosing, just results + projects | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3863 | 64383 | 8. No more choosing, just results + projects | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3864 | 64400 | 8. No more choosing, just results + projects | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3865 | 64417 | 8. No more choosing, just results + projects | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3866 | 64433 | 8. No more choosing, just results + projects | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3867 | 64450 | 8. No more choosing, just results + projects | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3868 | 64467 | 8. No more choosing, just results + projects | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3869 | 64483 | 8. No more choosing, just results + projects | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3870 | 64500 | 8. No more choosing, just results + projects | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3871 | 64517 | 8. No more choosing, just results + projects | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3872 | 64533 | 8. No more choosing, just results + projects | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3873 | 64550 | 8. No more choosing, just results + projects | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3874 | 64567 | 8. No more choosing, just results + projects | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3875 | 64583 | 8. No more choosing, just results + projects | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3876 | 64600 | 8. No more choosing, just results + projects | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3877 | 64617 | 8. No more choosing, just results + projects | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3878 | 64633 | 8. No more choosing, just results + projects | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3879 | 64650 | 8. No more choosing, just results + projects | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3880 | 64667 | 8. No more choosing, just results + projects | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3881 | 64683 | 8. No more choosing, just results + projects | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3882 | 64700 | 8. No more choosing, just results + projects | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3883 | 64717 | 8. No more choosing, just results + projects | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3884 | 64733 | 8. No more choosing, just results + projects | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3885 | 64750 | 8. No more choosing, just results + projects | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3886 | 64767 | 8. No more choosing, just results + projects | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3887 | 64783 | 8. No more choosing, just results + projects | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3888 | 64800 | 8. No more choosing, just results + projects | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3889 | 64817 | 8. No more choosing, just results + projects | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3890 | 64833 | 8. No more choosing, just results + projects | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3891 | 64850 | 8. No more choosing, just results + projects | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3892 | 64867 | 8. No more choosing, just results + projects | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3893 | 64883 | 8. No more choosing, just results + projects | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3894 | 64900 | 8. No more choosing, just results + projects | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3895 | 64917 | 8. No more choosing, just results + projects | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3896 | 64933 | 8. No more choosing, just results + projects | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3897 | 64950 | 8. No more choosing, just results + projects | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3898 | 64967 | 8. No more choosing, just results + projects | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3899 | 64983 | 8. No more choosing, just results + projects | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3900 | 65000 | 8. No more choosing, just results + projects | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3901 | 65017 | 8. No more choosing, just results + projects | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3902 | 65033 | 8. No more choosing, just results + projects | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3903 | 65050 | 8. No more choosing, just results + projects | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3904 | 65067 | 8. No more choosing, just results + projects | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3905 | 65083 | 8. No more choosing, just results + projects | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3906 | 65100 | 8. No more choosing, just results + projects | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3907 | 65117 | 8. No more choosing, just results + projects | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3908 | 65133 | 8. No more choosing, just results + projects | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3909 | 65150 | 8. No more choosing, just results + projects | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3910 | 65167 | 8. No more choosing, just results + projects | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3911 | 65183 | 8. No more choosing, just results + projects | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3912 | 65200 | 8. No more choosing, just results + projects | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3913 | 65217 | 8. No more choosing, just results + projects | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3914 | 65233 | 8. No more choosing, just results + projects | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3915 | 65250 | 8. No more choosing, just results + projects | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3916 | 65267 | 8. No more choosing, just results + projects | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3917 | 65283 | 8. No more choosing, just results + projects | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3918 | 65300 | 8. No more choosing, just results + projects | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3919 | 65317 | 8. No more choosing, just results + projects | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3920 | 65333 | 8. No more choosing, just results + projects | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3921 | 65350 | 8. No more choosing, just results + projects | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3922 | 65367 | 8. No more choosing, just results + projects | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3923 | 65383 | 8. No more choosing, just results + projects | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3924 | 65400 | 8. No more choosing, just results + projects | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3925 | 65417 | 8. No more choosing, just results + projects | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3926 | 65433 | 8. No more choosing, just results + projects | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3927 | 65450 | 8. No more choosing, just results + projects | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3928 | 65467 | 8. No more choosing, just results + projects | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3929 | 65483 | 8. No more choosing, just results + projects | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3930 | 65500 | 8. No more choosing, just results + projects | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3931 | 65517 | 8. No more choosing, just results + projects | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3932 | 65533 | 8. No more choosing, just results + projects | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3933 | 65550 | 8. No more choosing, just results + projects | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3934 | 65567 | 8. No more choosing, just results + projects | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3935 | 65583 | 8. No more choosing, just results + projects | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3936 | 65600 | 8. No more choosing, just results + projects | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3937 | 65617 | 8. No more choosing, just results + projects | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3938 | 65633 | 8. No more choosing, just results + projects | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3939 | 65650 | 8. No more choosing, just results + projects | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3940 | 65667 | 8. No more choosing, just results + projects | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3941 | 65683 | 8. No more choosing, just results + projects | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3942 | 65700 | 8. No more choosing, just results + projects | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3943 | 65717 | 8. No more choosing, just results + projects | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3944 | 65733 | 8. No more choosing, just results + projects | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3945 | 65750 | 8. No more choosing, just results + projects | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3946 | 65767 | 8. No more choosing, just results + projects | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3947 | 65783 | 8. No more choosing, just results + projects | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3948 | 65800 | 8. No more choosing, just results + projects | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3949 | 65817 | 8. No more choosing, just results + projects | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3950 | 65833 | 8. No more choosing, just results + projects | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3951 | 65850 | 8. No more choosing, just results + projects | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3952 | 65867 | 8. No more choosing, just results + projects | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3953 | 65883 | 8. No more choosing, just results + projects | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3954 | 65900 | 8. No more choosing, just results + projects | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3955 | 65917 | 8. No more choosing, just results + projects | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3956 | 65933 | 8. No more choosing, just results + projects | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3957 | 65950 | 8. No more choosing, just results + projects | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3958 | 65967 | 8. No more choosing, just results + projects | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3959 | 65983 | 8. No more choosing, just results + projects | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3960 | 66000 | 8. No more choosing, just results + projects | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3961 | 66017 | 8. No more choosing, just results + projects | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3962 | 66033 | 8. No more choosing, just results + projects | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3963 | 66050 | 8. No more choosing, just results + projects | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3964 | 66067 | 8. No more choosing, just results + projects | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3965 | 66083 | 8. No more choosing, just results + projects | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3966 | 66100 | 8. No more choosing, just results + projects | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3967 | 66117 | 8. No more choosing, just results + projects | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3968 | 66133 | 8. No more choosing, just results + projects | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3969 | 66150 | 8. No more choosing, just results + projects | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3970 | 66167 | 8. No more choosing, just results + projects | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3971 | 66183 | 8. No more choosing, just results + projects | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3972 | 66200 | 8. No more choosing, just results + projects | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3973 | 66217 | 8. No more choosing, just results + projects | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3974 | 66233 | 8. No more choosing, just results + projects | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3975 | 66250 | 8. No more choosing, just results + projects | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3976 | 66267 | 8. No more choosing, just results + projects | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3977 | 66283 | 8. No more choosing, just results + projects | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3978 | 66300 | 8. No more choosing, just results + projects | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3979 | 66317 | 8. No more choosing, just results + projects | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3980 | 66333 | 8. No more choosing, just results + projects | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3981 | 66350 | 8. No more choosing, just results + projects | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3982 | 66367 | 8. No more choosing, just results + projects | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3983 | 66383 | 8. No more choosing, just results + projects | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3984 | 66400 | 8. No more choosing, just results + projects | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3985 | 66417 | 8. No more choosing, just results + projects | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3986 | 66433 | 8. No more choosing, just results + projects | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3987 | 66450 | 8. No more choosing, just results + projects | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3988 | 66467 | 8. No more choosing, just results + projects | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3989 | 66483 | 8. No more choosing, just results + projects | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3990 | 66500 | 8. No more choosing, just results + projects | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3991 | 66517 | 8. No more choosing, just results + projects | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3992 | 66533 | 8. No more choosing, just results + projects | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3993 | 66550 | 8. No more choosing, just results + projects | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3994 | 66567 | 8. No more choosing, just results + projects | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3995 | 66583 | 8. No more choosing, just results + projects | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3996 | 66600 | 8. No more choosing, just results + projects | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3997 | 66617 | 8. No more choosing, just results + projects | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3998 | 66633 | 8. No more choosing, just results + projects | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 3999 | 66650 | 8. No more choosing, just results + projects | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4000 | 66667 | 8. No more choosing, just results + projects | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4001 | 66683 | 8. No more choosing, just results + projects | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4002 | 66700 | 8. No more choosing, just results + projects | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4003 | 66717 | 8. No more choosing, just results + projects | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4004 | 66733 | 8. No more choosing, just results + projects | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4005 | 66750 | 8. No more choosing, just results + projects | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4006 | 66767 | 8. No more choosing, just results + projects | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4007 | 66783 | 8. No more choosing, just results + projects | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4008 | 66800 | 8. No more choosing, just results + projects | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4009 | 66817 | 8. No more choosing, just results + projects | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4010 | 66833 | 8. No more choosing, just results + projects | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4011 | 66850 | 8. No more choosing, just results + projects | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4012 | 66867 | 8. No more choosing, just results + projects | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4013 | 66883 | 8. No more choosing, just results + projects | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4014 | 66900 | 8. No more choosing, just results + projects | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4015 | 66917 | 8. No more choosing, just results + projects | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4016 | 66933 | 8. No more choosing, just results + projects | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4017 | 66950 | 8. No more choosing, just results + projects | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4018 | 66967 | 8. No more choosing, just results + projects | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4019 | 66983 | 8. No more choosing, just results + projects | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4020 | 67000 | 8. No more choosing, just results + projects | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4021 | 67017 | 8. No more choosing, just results + projects | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4022 | 67033 | 8. No more choosing, just results + projects | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4023 | 67050 | 8. No more choosing, just results + projects | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4024 | 67067 | 8. No more choosing, just results + projects | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4025 | 67083 | 8. No more choosing, just results + projects | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4026 | 67100 | 8. No more choosing, just results + projects | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4027 | 67117 | 8. No more choosing, just results + projects | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4028 | 67133 | 8. No more choosing, just results + projects | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4029 | 67150 | 8. No more choosing, just results + projects | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4030 | 67167 | 8. No more choosing, just results + projects | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4031 | 67183 | 8. No more choosing, just results + projects | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4032 | 67200 | 8. No more choosing, just results + projects | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4033 | 67217 | 8. No more choosing, just results + projects | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4034 | 67233 | 8. No more choosing, just results + projects | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4035 | 67250 | 8. No more choosing, just results + projects | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4036 | 67267 | 8. No more choosing, just results + projects | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4037 | 67283 | 8. No more choosing, just results + projects | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4038 | 67300 | 8. No more choosing, just results + projects | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4039 | 67317 | 8. No more choosing, just results + projects | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4040 | 67333 | 8. No more choosing, just results + projects | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4041 | 67350 | 8. No more choosing, just results + projects | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4042 | 67367 | 8. No more choosing, just results + projects | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4043 | 67383 | 8. No more choosing, just results + projects | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4044 | 67400 | 8. No more choosing, just results + projects | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4045 | 67417 | 8. No more choosing, just results + projects | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4046 | 67433 | 8. No more choosing, just results + projects | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4047 | 67450 | 8. No more choosing, just results + projects | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4048 | 67467 | 8. No more choosing, just results + projects | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4049 | 67483 | 8. No more choosing, just results + projects | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4050 | 67500 | 8. No more choosing, just results + projects | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4051 | 67517 | 8. No more choosing, just results + projects | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4052 | 67533 | 8. No more choosing, just results + projects | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4053 | 67550 | 8. No more choosing, just results + projects | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4054 | 67567 | 8. No more choosing, just results + projects | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4055 | 67583 | 8. No more choosing, just results + projects | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4056 | 67600 | 8. No more choosing, just results + projects | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4057 | 67617 | 8. No more choosing, just results + projects | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4058 | 67633 | 8. No more choosing, just results + projects | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4059 | 67650 | 8. No more choosing, just results + projects | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4060 | 67667 | 8. No more choosing, just results + projects | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4061 | 67683 | 8. No more choosing, just results + projects | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4062 | 67700 | 8. No more choosing, just results + projects | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4063 | 67717 | 8. No more choosing, just results + projects | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4064 | 67733 | 8. No more choosing, just results + projects | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4065 | 67750 | 8. No more choosing, just results + projects | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4066 | 67767 | 8. No more choosing, just results + projects | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4067 | 67783 | 8. No more choosing, just results + projects | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4068 | 67800 | 8. No more choosing, just results + projects | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4069 | 67817 | 8. No more choosing, just results + projects | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4070 | 67833 | 8. No more choosing, just results + projects | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4071 | 67850 | 8. No more choosing, just results + projects | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4072 | 67867 | 8. No more choosing, just results + projects | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4073 | 67883 | 8. No more choosing, just results + projects | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4074 | 67900 | 8. No more choosing, just results + projects | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4075 | 67917 | 8. No more choosing, just results + projects | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4076 | 67933 | 8. No more choosing, just results + projects | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4077 | 67950 | 8. No more choosing, just results + projects | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4078 | 67967 | 8. No more choosing, just results + projects | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4079 | 67983 | 8. No more choosing, just results + projects | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4080 | 68000 | 9. Model list scroll + single prompt | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4081 | 68017 | 9. Model list scroll + single prompt | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4082 | 68033 | 9. Model list scroll + single prompt | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4083 | 68050 | 9. Model list scroll + single prompt | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4084 | 68067 | 9. Model list scroll + single prompt | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4085 | 68083 | 9. Model list scroll + single prompt | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4086 | 68100 | 9. Model list scroll + single prompt | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4087 | 68117 | 9. Model list scroll + single prompt | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4088 | 68133 | 9. Model list scroll + single prompt | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4089 | 68150 | 9. Model list scroll + single prompt | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4090 | 68167 | 9. Model list scroll + single prompt | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4091 | 68183 | 9. Model list scroll + single prompt | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4092 | 68200 | 9. Model list scroll + single prompt | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4093 | 68217 | 9. Model list scroll + single prompt | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4094 | 68233 | 9. Model list scroll + single prompt | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4095 | 68250 | 9. Model list scroll + single prompt | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4096 | 68267 | 9. Model list scroll + single prompt | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4097 | 68283 | 9. Model list scroll + single prompt | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4098 | 68300 | 9. Model list scroll + single prompt | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4099 | 68317 | 9. Model list scroll + single prompt | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4100 | 68333 | 9. Model list scroll + single prompt | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4101 | 68350 | 9. Model list scroll + single prompt | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4102 | 68367 | 9. Model list scroll + single prompt | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4103 | 68383 | 9. Model list scroll + single prompt | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4104 | 68400 | 9. Model list scroll + single prompt | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4105 | 68417 | 9. Model list scroll + single prompt | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4106 | 68433 | 9. Model list scroll + single prompt | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4107 | 68450 | 9. Model list scroll + single prompt | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4108 | 68467 | 9. Model list scroll + single prompt | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4109 | 68483 | 9. Model list scroll + single prompt | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4110 | 68500 | 9. Model list scroll + single prompt | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4111 | 68517 | 9. Model list scroll + single prompt | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4112 | 68533 | 9. Model list scroll + single prompt | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4113 | 68550 | 9. Model list scroll + single prompt | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4114 | 68567 | 9. Model list scroll + single prompt | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4115 | 68583 | 9. Model list scroll + single prompt | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4116 | 68600 | 9. Model list scroll + single prompt | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4117 | 68617 | 9. Model list scroll + single prompt | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4118 | 68633 | 9. Model list scroll + single prompt | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4119 | 68650 | 9. Model list scroll + single prompt | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4120 | 68667 | 9. Model list scroll + single prompt | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4121 | 68683 | 9. Model list scroll + single prompt | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4122 | 68700 | 9. Model list scroll + single prompt | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4123 | 68717 | 9. Model list scroll + single prompt | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4124 | 68733 | 9. Model list scroll + single prompt | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4125 | 68750 | 9. Model list scroll + single prompt | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4126 | 68767 | 9. Model list scroll + single prompt | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4127 | 68783 | 9. Model list scroll + single prompt | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4128 | 68800 | 9. Model list scroll + single prompt | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4129 | 68817 | 9. Model list scroll + single prompt | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4130 | 68833 | 9. Model list scroll + single prompt | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4131 | 68850 | 9. Model list scroll + single prompt | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4132 | 68867 | 9. Model list scroll + single prompt | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4133 | 68883 | 9. Model list scroll + single prompt | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4134 | 68900 | 9. Model list scroll + single prompt | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4135 | 68917 | 9. Model list scroll + single prompt | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4136 | 68933 | 9. Model list scroll + single prompt | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4137 | 68950 | 9. Model list scroll + single prompt | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4138 | 68967 | 9. Model list scroll + single prompt | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4139 | 68983 | 9. Model list scroll + single prompt | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4140 | 69000 | 9. Model list scroll + single prompt | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4141 | 69017 | 9. Model list scroll + single prompt | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4142 | 69033 | 9. Model list scroll + single prompt | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4143 | 69050 | 9. Model list scroll + single prompt | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4144 | 69067 | 9. Model list scroll + single prompt | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4145 | 69083 | 9. Model list scroll + single prompt | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4146 | 69100 | 9. Model list scroll + single prompt | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4147 | 69117 | 9. Model list scroll + single prompt | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4148 | 69133 | 9. Model list scroll + single prompt | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4149 | 69150 | 9. Model list scroll + single prompt | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4150 | 69167 | 9. Model list scroll + single prompt | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4151 | 69183 | 9. Model list scroll + single prompt | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4152 | 69200 | 9. Model list scroll + single prompt | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4153 | 69217 | 9. Model list scroll + single prompt | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4154 | 69233 | 9. Model list scroll + single prompt | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4155 | 69250 | 9. Model list scroll + single prompt | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4156 | 69267 | 9. Model list scroll + single prompt | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4157 | 69283 | 9. Model list scroll + single prompt | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4158 | 69300 | 9. Model list scroll + single prompt | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4159 | 69317 | 9. Model list scroll + single prompt | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4160 | 69333 | 9. Model list scroll + single prompt | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4161 | 69350 | 9. Model list scroll + single prompt | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4162 | 69367 | 9. Model list scroll + single prompt | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4163 | 69383 | 9. Model list scroll + single prompt | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4164 | 69400 | 9. Model list scroll + single prompt | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4165 | 69417 | 9. Model list scroll + single prompt | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4166 | 69433 | 9. Model list scroll + single prompt | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4167 | 69450 | 9. Model list scroll + single prompt | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4168 | 69467 | 9. Model list scroll + single prompt | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4169 | 69483 | 9. Model list scroll + single prompt | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4170 | 69500 | 9. Model list scroll + single prompt | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4171 | 69517 | 9. Model list scroll + single prompt | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4172 | 69533 | 9. Model list scroll + single prompt | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4173 | 69550 | 9. Model list scroll + single prompt | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4174 | 69567 | 9. Model list scroll + single prompt | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4175 | 69583 | 9. Model list scroll + single prompt | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4176 | 69600 | 9. Model list scroll + single prompt | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4177 | 69617 | 9. Model list scroll + single prompt | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4178 | 69633 | 9. Model list scroll + single prompt | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4179 | 69650 | 9. Model list scroll + single prompt | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4180 | 69667 | 9. Model list scroll + single prompt | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4181 | 69683 | 9. Model list scroll + single prompt | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4182 | 69700 | 9. Model list scroll + single prompt | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4183 | 69717 | 9. Model list scroll + single prompt | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4184 | 69733 | 9. Model list scroll + single prompt | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4185 | 69750 | 9. Model list scroll + single prompt | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4186 | 69767 | 9. Model list scroll + single prompt | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4187 | 69783 | 9. Model list scroll + single prompt | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4188 | 69800 | 9. Model list scroll + single prompt | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4189 | 69817 | 9. Model list scroll + single prompt | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4190 | 69833 | 9. Model list scroll + single prompt | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4191 | 69850 | 9. Model list scroll + single prompt | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4192 | 69867 | 9. Model list scroll + single prompt | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4193 | 69883 | 9. Model list scroll + single prompt | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4194 | 69900 | 9. Model list scroll + single prompt | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4195 | 69917 | 9. Model list scroll + single prompt | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4196 | 69933 | 9. Model list scroll + single prompt | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4197 | 69950 | 9. Model list scroll + single prompt | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4198 | 69967 | 9. Model list scroll + single prompt | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4199 | 69983 | 9. Model list scroll + single prompt | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4200 | 70000 | 9. Model list scroll + single prompt | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4201 | 70017 | 9. Model list scroll + single prompt | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4202 | 70033 | 9. Model list scroll + single prompt | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4203 | 70050 | 9. Model list scroll + single prompt | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4204 | 70067 | 9. Model list scroll + single prompt | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4205 | 70083 | 9. Model list scroll + single prompt | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4206 | 70100 | 9. Model list scroll + single prompt | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4207 | 70117 | 9. Model list scroll + single prompt | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4208 | 70133 | 9. Model list scroll + single prompt | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4209 | 70150 | 9. Model list scroll + single prompt | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4210 | 70167 | 9. Model list scroll + single prompt | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4211 | 70183 | 9. Model list scroll + single prompt | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4212 | 70200 | 9. Model list scroll + single prompt | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4213 | 70217 | 9. Model list scroll + single prompt | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4214 | 70233 | 9. Model list scroll + single prompt | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4215 | 70250 | 9. Model list scroll + single prompt | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4216 | 70267 | 9. Model list scroll + single prompt | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4217 | 70283 | 9. Model list scroll + single prompt | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4218 | 70300 | 9. Model list scroll + single prompt | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4219 | 70317 | 9. Model list scroll + single prompt | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4220 | 70333 | 9. Model list scroll + single prompt | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4221 | 70350 | 9. Model list scroll + single prompt | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4222 | 70367 | 9. Model list scroll + single prompt | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4223 | 70383 | 9. Model list scroll + single prompt | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4224 | 70400 | 9. Model list scroll + single prompt | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4225 | 70417 | 9. Model list scroll + single prompt | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4226 | 70433 | 9. Model list scroll + single prompt | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4227 | 70450 | 9. Model list scroll + single prompt | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4228 | 70467 | 9. Model list scroll + single prompt | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4229 | 70483 | 9. Model list scroll + single prompt | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4230 | 70500 | 9. Model list scroll + single prompt | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4231 | 70517 | 9. Model list scroll + single prompt | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4232 | 70533 | 9. Model list scroll + single prompt | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4233 | 70550 | 9. Model list scroll + single prompt | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4234 | 70567 | 9. Model list scroll + single prompt | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4235 | 70583 | 9. Model list scroll + single prompt | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4236 | 70600 | 9. Model list scroll + single prompt | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4237 | 70617 | 9. Model list scroll + single prompt | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4238 | 70633 | 9. Model list scroll + single prompt | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4239 | 70650 | 9. Model list scroll + single prompt | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4240 | 70667 | 9. Model list scroll + single prompt | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4241 | 70683 | 9. Model list scroll + single prompt | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4242 | 70700 | 9. Model list scroll + single prompt | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4243 | 70717 | 9. Model list scroll + single prompt | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4244 | 70733 | 9. Model list scroll + single prompt | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4245 | 70750 | 9. Model list scroll + single prompt | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4246 | 70767 | 9. Model list scroll + single prompt | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4247 | 70783 | 9. Model list scroll + single prompt | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4248 | 70800 | 9. Model list scroll + single prompt | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4249 | 70817 | 9. Model list scroll + single prompt | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4250 | 70833 | 9. Model list scroll + single prompt | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4251 | 70850 | 9. Model list scroll + single prompt | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4252 | 70867 | 9. Model list scroll + single prompt | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4253 | 70883 | 9. Model list scroll + single prompt | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4254 | 70900 | 9. Model list scroll + single prompt | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4255 | 70917 | 9. Model list scroll + single prompt | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4256 | 70933 | 9. Model list scroll + single prompt | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4257 | 70950 | 9. Model list scroll + single prompt | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4258 | 70967 | 9. Model list scroll + single prompt | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4259 | 70983 | 9. Model list scroll + single prompt | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4260 | 71000 | 9. Model list scroll + single prompt | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4261 | 71017 | 9. Model list scroll + single prompt | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4262 | 71033 | 9. Model list scroll + single prompt | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4263 | 71050 | 9. Model list scroll + single prompt | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4264 | 71067 | 9. Model list scroll + single prompt | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4265 | 71083 | 9. Model list scroll + single prompt | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4266 | 71100 | 9. Model list scroll + single prompt | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4267 | 71117 | 9. Model list scroll + single prompt | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4268 | 71133 | 9. Model list scroll + single prompt | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4269 | 71150 | 9. Model list scroll + single prompt | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4270 | 71167 | 9. Model list scroll + single prompt | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4271 | 71183 | 9. Model list scroll + single prompt | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4272 | 71200 | 9. Model list scroll + single prompt | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4273 | 71217 | 9. Model list scroll + single prompt | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4274 | 71233 | 9. Model list scroll + single prompt | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4275 | 71250 | 9. Model list scroll + single prompt | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4276 | 71267 | 9. Model list scroll + single prompt | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4277 | 71283 | 9. Model list scroll + single prompt | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4278 | 71300 | 9. Model list scroll + single prompt | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4279 | 71317 | 9. Model list scroll + single prompt | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4280 | 71333 | 9. Model list scroll + single prompt | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4281 | 71350 | 9. Model list scroll + single prompt | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4282 | 71367 | 9. Model list scroll + single prompt | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4283 | 71383 | 9. Model list scroll + single prompt | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4284 | 71400 | 9. Model list scroll + single prompt | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4285 | 71417 | 9. Model list scroll + single prompt | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4286 | 71433 | 9. Model list scroll + single prompt | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4287 | 71450 | 9. Model list scroll + single prompt | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4288 | 71467 | 9. Model list scroll + single prompt | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4289 | 71483 | 9. Model list scroll + single prompt | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4290 | 71500 | 9. Model list scroll + single prompt | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4291 | 71517 | 9. Model list scroll + single prompt | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4292 | 71533 | 9. Model list scroll + single prompt | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4293 | 71550 | 9. Model list scroll + single prompt | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4294 | 71567 | 9. Model list scroll + single prompt | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4295 | 71583 | 9. Model list scroll + single prompt | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4296 | 71600 | 9. Model list scroll + single prompt | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4297 | 71617 | 9. Model list scroll + single prompt | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4298 | 71633 | 9. Model list scroll + single prompt | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4299 | 71650 | 9. Model list scroll + single prompt | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4300 | 71667 | 9. Model list scroll + single prompt | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4301 | 71683 | 9. Model list scroll + single prompt | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4302 | 71700 | 9. Model list scroll + single prompt | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4303 | 71717 | 9. Model list scroll + single prompt | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4304 | 71733 | 9. Model list scroll + single prompt | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4305 | 71750 | 9. Model list scroll + single prompt | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4306 | 71767 | 9. Model list scroll + single prompt | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4307 | 71783 | 9. Model list scroll + single prompt | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4308 | 71800 | 9. Model list scroll + single prompt | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4309 | 71817 | 9. Model list scroll + single prompt | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4310 | 71833 | 9. Model list scroll + single prompt | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4311 | 71850 | 9. Model list scroll + single prompt | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4312 | 71867 | 9. Model list scroll + single prompt | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4313 | 71883 | 9. Model list scroll + single prompt | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4314 | 71900 | 9. Model list scroll + single prompt | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4315 | 71917 | 9. Model list scroll + single prompt | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4316 | 71933 | 9. Model list scroll + single prompt | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4317 | 71950 | 9. Model list scroll + single prompt | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4318 | 71967 | 9. Model list scroll + single prompt | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4319 | 71983 | 9. Model list scroll + single prompt | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4320 | 72000 | 9. Model list scroll + single prompt | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4321 | 72017 | 9. Model list scroll + single prompt | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4322 | 72033 | 9. Model list scroll + single prompt | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4323 | 72050 | 9. Model list scroll + single prompt | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4324 | 72067 | 9. Model list scroll + single prompt | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4325 | 72083 | 9. Model list scroll + single prompt | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4326 | 72100 | 9. Model list scroll + single prompt | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4327 | 72117 | 9. Model list scroll + single prompt | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4328 | 72133 | 9. Model list scroll + single prompt | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4329 | 72150 | 9. Model list scroll + single prompt | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4330 | 72167 | 9. Model list scroll + single prompt | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4331 | 72183 | 9. Model list scroll + single prompt | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4332 | 72200 | 9. Model list scroll + single prompt | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4333 | 72217 | 9. Model list scroll + single prompt | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4334 | 72233 | 9. Model list scroll + single prompt | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4335 | 72250 | 9. Model list scroll + single prompt | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4336 | 72267 | 9. Model list scroll + single prompt | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4337 | 72283 | 9. Model list scroll + single prompt | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4338 | 72300 | 9. Model list scroll + single prompt | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4339 | 72317 | 9. Model list scroll + single prompt | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4340 | 72333 | 9. Model list scroll + single prompt | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4341 | 72350 | 9. Model list scroll + single prompt | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4342 | 72367 | 9. Model list scroll + single prompt | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4343 | 72383 | 9. Model list scroll + single prompt | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4344 | 72400 | 9. Model list scroll + single prompt | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4345 | 72417 | 9. Model list scroll + single prompt | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4346 | 72433 | 9. Model list scroll + single prompt | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4347 | 72450 | 9. Model list scroll + single prompt | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4348 | 72467 | 9. Model list scroll + single prompt | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4349 | 72483 | 9. Model list scroll + single prompt | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4350 | 72500 | 9. Model list scroll + single prompt | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4351 | 72517 | 9. Model list scroll + single prompt | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4352 | 72533 | 9. Model list scroll + single prompt | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4353 | 72550 | 9. Model list scroll + single prompt | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4354 | 72567 | 9. Model list scroll + single prompt | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4355 | 72583 | 9. Model list scroll + single prompt | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4356 | 72600 | 9. Model list scroll + single prompt | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4357 | 72617 | 9. Model list scroll + single prompt | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4358 | 72633 | 9. Model list scroll + single prompt | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4359 | 72650 | 9. Model list scroll + single prompt | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4360 | 72667 | 9. Model list scroll + single prompt | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4361 | 72683 | 9. Model list scroll + single prompt | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4362 | 72700 | 9. Model list scroll + single prompt | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4363 | 72717 | 9. Model list scroll + single prompt | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4364 | 72733 | 9. Model list scroll + single prompt | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4365 | 72750 | 9. Model list scroll + single prompt | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4366 | 72767 | 9. Model list scroll + single prompt | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4367 | 72783 | 9. Model list scroll + single prompt | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4368 | 72800 | 9. Model list scroll + single prompt | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4369 | 72817 | 9. Model list scroll + single prompt | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4370 | 72833 | 9. Model list scroll + single prompt | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4371 | 72850 | 9. Model list scroll + single prompt | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4372 | 72867 | 9. Model list scroll + single prompt | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4373 | 72883 | 9. Model list scroll + single prompt | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4374 | 72900 | 9. Model list scroll + single prompt | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4375 | 72917 | 9. Model list scroll + single prompt | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4376 | 72933 | 9. Model list scroll + single prompt | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4377 | 72950 | 9. Model list scroll + single prompt | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4378 | 72967 | 9. Model list scroll + single prompt | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4379 | 72983 | 9. Model list scroll + single prompt | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4380 | 73000 | 9. Model list scroll + single prompt | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4381 | 73017 | 9. Model list scroll + single prompt | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4382 | 73033 | 9. Model list scroll + single prompt | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4383 | 73050 | 9. Model list scroll + single prompt | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4384 | 73067 | 9. Model list scroll + single prompt | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4385 | 73083 | 9. Model list scroll + single prompt | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4386 | 73100 | 9. Model list scroll + single prompt | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4387 | 73117 | 9. Model list scroll + single prompt | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4388 | 73133 | 9. Model list scroll + single prompt | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4389 | 73150 | 9. Model list scroll + single prompt | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4390 | 73167 | 9. Model list scroll + single prompt | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4391 | 73183 | 9. Model list scroll + single prompt | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4392 | 73200 | 9. Model list scroll + single prompt | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4393 | 73217 | 9. Model list scroll + single prompt | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4394 | 73233 | 9. Model list scroll + single prompt | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4395 | 73250 | 9. Model list scroll + single prompt | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4396 | 73267 | 9. Model list scroll + single prompt | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4397 | 73283 | 9. Model list scroll + single prompt | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4398 | 73300 | 9. Model list scroll + single prompt | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4399 | 73317 | 9. Model list scroll + single prompt | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4400 | 73333 | 9. Model list scroll + single prompt | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4401 | 73350 | 9. Model list scroll + single prompt | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4402 | 73367 | 9. Model list scroll + single prompt | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4403 | 73383 | 9. Model list scroll + single prompt | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4404 | 73400 | 9. Model list scroll + single prompt | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4405 | 73417 | 9. Model list scroll + single prompt | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4406 | 73433 | 9. Model list scroll + single prompt | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4407 | 73450 | 9. Model list scroll + single prompt | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4408 | 73467 | 9. Model list scroll + single prompt | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4409 | 73483 | 9. Model list scroll + single prompt | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4410 | 73500 | 9. Model list scroll + single prompt | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4411 | 73517 | 9. Model list scroll + single prompt | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4412 | 73533 | 9. Model list scroll + single prompt | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4413 | 73550 | 9. Model list scroll + single prompt | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4414 | 73567 | 9. Model list scroll + single prompt | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4415 | 73583 | 9. Model list scroll + single prompt | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4416 | 73600 | 9. Model list scroll + single prompt | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4417 | 73617 | 9. Model list scroll + single prompt | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4418 | 73633 | 9. Model list scroll + single prompt | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4419 | 73650 | 9. Model list scroll + single prompt | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4420 | 73667 | 9. Model list scroll + single prompt | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4421 | 73683 | 9. Model list scroll + single prompt | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4422 | 73700 | 9. Model list scroll + single prompt | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4423 | 73717 | 9. Model list scroll + single prompt | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4424 | 73733 | 9. Model list scroll + single prompt | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4425 | 73750 | 9. Model list scroll + single prompt | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4426 | 73767 | 9. Model list scroll + single prompt | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4427 | 73783 | 9. Model list scroll + single prompt | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4428 | 73800 | 9. Model list scroll + single prompt | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4429 | 73817 | 9. Model list scroll + single prompt | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4430 | 73833 | 9. Model list scroll + single prompt | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4431 | 73850 | 9. Model list scroll + single prompt | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4432 | 73867 | 9. Model list scroll + single prompt | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4433 | 73883 | 9. Model list scroll + single prompt | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4434 | 73900 | 9. Model list scroll + single prompt | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4435 | 73917 | 9. Model list scroll + single prompt | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4436 | 73933 | 9. Model list scroll + single prompt | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4437 | 73950 | 9. Model list scroll + single prompt | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4438 | 73967 | 9. Model list scroll + single prompt | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4439 | 73983 | 9. Model list scroll + single prompt | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4440 | 74000 | 9. Model list scroll + single prompt | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4441 | 74017 | 9. Model list scroll + single prompt | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4442 | 74033 | 9. Model list scroll + single prompt | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4443 | 74050 | 9. Model list scroll + single prompt | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4444 | 74067 | 9. Model list scroll + single prompt | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4445 | 74083 | 9. Model list scroll + single prompt | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4446 | 74100 | 9. Model list scroll + single prompt | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4447 | 74117 | 9. Model list scroll + single prompt | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4448 | 74133 | 9. Model list scroll + single prompt | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4449 | 74150 | 9. Model list scroll + single prompt | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4450 | 74167 | 9. Model list scroll + single prompt | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4451 | 74183 | 9. Model list scroll + single prompt | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4452 | 74200 | 9. Model list scroll + single prompt | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4453 | 74217 | 9. Model list scroll + single prompt | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4454 | 74233 | 9. Model list scroll + single prompt | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4455 | 74250 | 9. Model list scroll + single prompt | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4456 | 74267 | 9. Model list scroll + single prompt | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4457 | 74283 | 9. Model list scroll + single prompt | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4458 | 74300 | 9. Model list scroll + single prompt | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4459 | 74317 | 9. Model list scroll + single prompt | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4460 | 74333 | 9. Model list scroll + single prompt | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4461 | 74350 | 9. Model list scroll + single prompt | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4462 | 74367 | 9. Model list scroll + single prompt | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4463 | 74383 | 9. Model list scroll + single prompt | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4464 | 74400 | 9. Model list scroll + single prompt | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4465 | 74417 | 9. Model list scroll + single prompt | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4466 | 74433 | 9. Model list scroll + single prompt | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4467 | 74450 | 9. Model list scroll + single prompt | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4468 | 74467 | 9. Model list scroll + single prompt | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4469 | 74483 | 9. Model list scroll + single prompt | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4470 | 74500 | 9. Model list scroll + single prompt | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4471 | 74517 | 9. Model list scroll + single prompt | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4472 | 74533 | 9. Model list scroll + single prompt | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4473 | 74550 | 9. Model list scroll + single prompt | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4474 | 74567 | 9. Model list scroll + single prompt | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4475 | 74583 | 9. Model list scroll + single prompt | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4476 | 74600 | 9. Model list scroll + single prompt | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4477 | 74617 | 9. Model list scroll + single prompt | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4478 | 74633 | 9. Model list scroll + single prompt | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4479 | 74650 | 9. Model list scroll + single prompt | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4480 | 74667 | 9. Model list scroll + single prompt | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4481 | 74683 | 9. Model list scroll + single prompt | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4482 | 74700 | 9. Model list scroll + single prompt | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4483 | 74717 | 9. Model list scroll + single prompt | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4484 | 74733 | 9. Model list scroll + single prompt | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4485 | 74750 | 9. Model list scroll + single prompt | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4486 | 74767 | 9. Model list scroll + single prompt | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4487 | 74783 | 9. Model list scroll + single prompt | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4488 | 74800 | 9. Model list scroll + single prompt | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4489 | 74817 | 9. Model list scroll + single prompt | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4490 | 74833 | 9. Model list scroll + single prompt | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4491 | 74850 | 9. Model list scroll + single prompt | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4492 | 74867 | 9. Model list scroll + single prompt | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4493 | 74883 | 9. Model list scroll + single prompt | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4494 | 74900 | 9. Model list scroll + single prompt | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4495 | 74917 | 9. Model list scroll + single prompt | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4496 | 74933 | 9. Model list scroll + single prompt | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4497 | 74950 | 9. Model list scroll + single prompt | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4498 | 74967 | 9. Model list scroll + single prompt | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4499 | 74983 | 9. Model list scroll + single prompt | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4500 | 75000 | 9. Model list scroll + single prompt | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4501 | 75017 | 9. Model list scroll + single prompt | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4502 | 75033 | 9. Model list scroll + single prompt | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4503 | 75050 | 9. Model list scroll + single prompt | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4504 | 75067 | 9. Model list scroll + single prompt | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4505 | 75083 | 9. Model list scroll + single prompt | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4506 | 75100 | 9. Model list scroll + single prompt | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4507 | 75117 | 9. Model list scroll + single prompt | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4508 | 75133 | 9. Model list scroll + single prompt | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4509 | 75150 | 9. Model list scroll + single prompt | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4510 | 75167 | 9. Model list scroll + single prompt | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4511 | 75183 | 9. Model list scroll + single prompt | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4512 | 75200 | 9. Model list scroll + single prompt | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4513 | 75217 | 9. Model list scroll + single prompt | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4514 | 75233 | 9. Model list scroll + single prompt | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4515 | 75250 | 9. Model list scroll + single prompt | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4516 | 75267 | 9. Model list scroll + single prompt | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4517 | 75283 | 9. Model list scroll + single prompt | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4518 | 75300 | 9. Model list scroll + single prompt | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4519 | 75317 | 9. Model list scroll + single prompt | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4520 | 75333 | 9. Model list scroll + single prompt | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4521 | 75350 | 9. Model list scroll + single prompt | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4522 | 75367 | 9. Model list scroll + single prompt | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4523 | 75383 | 9. Model list scroll + single prompt | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4524 | 75400 | 9. Model list scroll + single prompt | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4525 | 75417 | 9. Model list scroll + single prompt | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4526 | 75433 | 9. Model list scroll + single prompt | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4527 | 75450 | 9. Model list scroll + single prompt | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4528 | 75467 | 9. Model list scroll + single prompt | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4529 | 75483 | 9. Model list scroll + single prompt | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4530 | 75500 | 9. Model list scroll + single prompt | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4531 | 75517 | 9. Model list scroll + single prompt | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4532 | 75533 | 9. Model list scroll + single prompt | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4533 | 75550 | 9. Model list scroll + single prompt | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4534 | 75567 | 9. Model list scroll + single prompt | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4535 | 75583 | 9. Model list scroll + single prompt | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4536 | 75600 | 9. Model list scroll + single prompt | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4537 | 75617 | 9. Model list scroll + single prompt | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4538 | 75633 | 9. Model list scroll + single prompt | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4539 | 75650 | 9. Model list scroll + single prompt | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4540 | 75667 | 9. Model list scroll + single prompt | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4541 | 75683 | 9. Model list scroll + single prompt | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4542 | 75700 | 9. Model list scroll + single prompt | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4543 | 75717 | 9. Model list scroll + single prompt | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4544 | 75733 | 9. Model list scroll + single prompt | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4545 | 75750 | 9. Model list scroll + single prompt | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4546 | 75767 | 9. Model list scroll + single prompt | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4547 | 75783 | 9. Model list scroll + single prompt | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4548 | 75800 | 9. Model list scroll + single prompt | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4549 | 75817 | 9. Model list scroll + single prompt | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4550 | 75833 | 9. Model list scroll + single prompt | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4551 | 75850 | 9. Model list scroll + single prompt | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4552 | 75867 | 9. Model list scroll + single prompt | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4553 | 75883 | 9. Model list scroll + single prompt | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4554 | 75900 | 9. Model list scroll + single prompt | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4555 | 75917 | 9. Model list scroll + single prompt | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4556 | 75933 | 9. Model list scroll + single prompt | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4557 | 75950 | 9. Model list scroll + single prompt | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4558 | 75967 | 9. Model list scroll + single prompt | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4559 | 75983 | 9. Model list scroll + single prompt | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4560 | 76000 | 9. Model list scroll + single prompt | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4561 | 76017 | 9. Model list scroll + single prompt | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4562 | 76033 | 9. Model list scroll + single prompt | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4563 | 76050 | 9. Model list scroll + single prompt | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4564 | 76067 | 9. Model list scroll + single prompt | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4565 | 76083 | 9. Model list scroll + single prompt | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4566 | 76100 | 9. Model list scroll + single prompt | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4567 | 76117 | 9. Model list scroll + single prompt | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4568 | 76133 | 9. Model list scroll + single prompt | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4569 | 76150 | 9. Model list scroll + single prompt | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4570 | 76167 | 9. Model list scroll + single prompt | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4571 | 76183 | 9. Model list scroll + single prompt | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4572 | 76200 | 9. Model list scroll + single prompt | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4573 | 76217 | 9. Model list scroll + single prompt | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4574 | 76233 | 9. Model list scroll + single prompt | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4575 | 76250 | 9. Model list scroll + single prompt | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4576 | 76267 | 9. Model list scroll + single prompt | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4577 | 76283 | 9. Model list scroll + single prompt | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4578 | 76300 | 9. Model list scroll + single prompt | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4579 | 76317 | 9. Model list scroll + single prompt | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4580 | 76333 | 9. Model list scroll + single prompt | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4581 | 76350 | 9. Model list scroll + single prompt | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4582 | 76367 | 9. Model list scroll + single prompt | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4583 | 76383 | 9. Model list scroll + single prompt | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4584 | 76400 | 9. Model list scroll + single prompt | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4585 | 76417 | 9. Model list scroll + single prompt | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4586 | 76433 | 9. Model list scroll + single prompt | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4587 | 76450 | 9. Model list scroll + single prompt | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4588 | 76467 | 9. Model list scroll + single prompt | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4589 | 76483 | 9. Model list scroll + single prompt | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4590 | 76500 | 9. Model list scroll + single prompt | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4591 | 76517 | 9. Model list scroll + single prompt | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4592 | 76533 | 9. Model list scroll + single prompt | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4593 | 76550 | 9. Model list scroll + single prompt | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4594 | 76567 | 9. Model list scroll + single prompt | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4595 | 76583 | 9. Model list scroll + single prompt | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4596 | 76600 | 9. Model list scroll + single prompt | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4597 | 76617 | 9. Model list scroll + single prompt | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4598 | 76633 | 9. Model list scroll + single prompt | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4599 | 76650 | 9. Model list scroll + single prompt | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4600 | 76667 | 9. Model list scroll + single prompt | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4601 | 76683 | 9. Model list scroll + single prompt | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4602 | 76700 | 9. Model list scroll + single prompt | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4603 | 76717 | 9. Model list scroll + single prompt | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4604 | 76733 | 9. Model list scroll + single prompt | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4605 | 76750 | 9. Model list scroll + single prompt | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4606 | 76767 | 9. Model list scroll + single prompt | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4607 | 76783 | 9. Model list scroll + single prompt | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4608 | 76800 | 9. Model list scroll + single prompt | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4609 | 76817 | 9. Model list scroll + single prompt | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4610 | 76833 | 9. Model list scroll + single prompt | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4611 | 76850 | 9. Model list scroll + single prompt | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4612 | 76867 | 9. Model list scroll + single prompt | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4613 | 76883 | 9. Model list scroll + single prompt | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4614 | 76900 | 9. Model list scroll + single prompt | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4615 | 76917 | 9. Model list scroll + single prompt | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4616 | 76933 | 9. Model list scroll + single prompt | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4617 | 76950 | 9. Model list scroll + single prompt | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4618 | 76967 | 9. Model list scroll + single prompt | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4619 | 76983 | 9. Model list scroll + single prompt | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4620 | 77000 | 9. Model list scroll + single prompt | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4621 | 77017 | 9. Model list scroll + single prompt | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4622 | 77033 | 9. Model list scroll + single prompt | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4623 | 77050 | 9. Model list scroll + single prompt | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4624 | 77067 | 9. Model list scroll + single prompt | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4625 | 77083 | 9. Model list scroll + single prompt | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4626 | 77100 | 9. Model list scroll + single prompt | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4627 | 77117 | 9. Model list scroll + single prompt | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4628 | 77133 | 9. Model list scroll + single prompt | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4629 | 77150 | 9. Model list scroll + single prompt | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4630 | 77167 | 9. Model list scroll + single prompt | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4631 | 77183 | 9. Model list scroll + single prompt | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4632 | 77200 | 9. Model list scroll + single prompt | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4633 | 77217 | 9. Model list scroll + single prompt | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4634 | 77233 | 9. Model list scroll + single prompt | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4635 | 77250 | 9. Model list scroll + single prompt | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4636 | 77267 | 9. Model list scroll + single prompt | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4637 | 77283 | 9. Model list scroll + single prompt | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4638 | 77300 | 9. Model list scroll + single prompt | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4639 | 77317 | 9. Model list scroll + single prompt | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4640 | 77333 | 9. Model list scroll + single prompt | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4641 | 77350 | 9. Model list scroll + single prompt | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4642 | 77367 | 9. Model list scroll + single prompt | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4643 | 77383 | 9. Model list scroll + single prompt | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4644 | 77400 | 9. Model list scroll + single prompt | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4645 | 77417 | 9. Model list scroll + single prompt | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4646 | 77433 | 9. Model list scroll + single prompt | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4647 | 77450 | 9. Model list scroll + single prompt | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4648 | 77467 | 9. Model list scroll + single prompt | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4649 | 77483 | 9. Model list scroll + single prompt | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4650 | 77500 | 9. Model list scroll + single prompt | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4651 | 77517 | 9. Model list scroll + single prompt | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4652 | 77533 | 9. Model list scroll + single prompt | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4653 | 77550 | 9. Model list scroll + single prompt | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4654 | 77567 | 9. Model list scroll + single prompt | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4655 | 77583 | 9. Model list scroll + single prompt | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4656 | 77600 | 9. Model list scroll + single prompt | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4657 | 77617 | 9. Model list scroll + single prompt | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4658 | 77633 | 9. Model list scroll + single prompt | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4659 | 77650 | 9. Model list scroll + single prompt | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4660 | 77667 | 9. Model list scroll + single prompt | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4661 | 77683 | 9. Model list scroll + single prompt | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4662 | 77700 | 9. Model list scroll + single prompt | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4663 | 77717 | 9. Model list scroll + single prompt | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4664 | 77733 | 9. Model list scroll + single prompt | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4665 | 77750 | 9. Model list scroll + single prompt | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4666 | 77767 | 9. Model list scroll + single prompt | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4667 | 77783 | 9. Model list scroll + single prompt | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4668 | 77800 | 9. Model list scroll + single prompt | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4669 | 77817 | 9. Model list scroll + single prompt | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4670 | 77833 | 9. Model list scroll + single prompt | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4671 | 77850 | 9. Model list scroll + single prompt | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4672 | 77867 | 9. Model list scroll + single prompt | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4673 | 77883 | 9. Model list scroll + single prompt | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4674 | 77900 | 9. Model list scroll + single prompt | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4675 | 77917 | 9. Model list scroll + single prompt | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4676 | 77933 | 9. Model list scroll + single prompt | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4677 | 77950 | 9. Model list scroll + single prompt | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4678 | 77967 | 9. Model list scroll + single prompt | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4679 | 77983 | 9. Model list scroll + single prompt | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4680 | 78000 | 10. Built for Humans + CTA | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4681 | 78017 | 10. Built for Humans + CTA | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4682 | 78033 | 10. Built for Humans + CTA | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4683 | 78050 | 10. Built for Humans + CTA | entrance | 0% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4684 | 78067 | 10. Built for Humans + CTA | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4685 | 78083 | 10. Built for Humans + CTA | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4686 | 78100 | 10. Built for Humans + CTA | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4687 | 78117 | 10. Built for Humans + CTA | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4688 | 78133 | 10. Built for Humans + CTA | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4689 | 78150 | 10. Built for Humans + CTA | entrance | 1% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4690 | 78167 | 10. Built for Humans + CTA | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4691 | 78183 | 10. Built for Humans + CTA | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4692 | 78200 | 10. Built for Humans + CTA | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4693 | 78217 | 10. Built for Humans + CTA | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4694 | 78233 | 10. Built for Humans + CTA | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4695 | 78250 | 10. Built for Humans + CTA | entrance | 2% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4696 | 78267 | 10. Built for Humans + CTA | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4697 | 78283 | 10. Built for Humans + CTA | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4698 | 78300 | 10. Built for Humans + CTA | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4699 | 78317 | 10. Built for Humans + CTA | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4700 | 78333 | 10. Built for Humans + CTA | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4701 | 78350 | 10. Built for Humans + CTA | entrance | 3% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4702 | 78367 | 10. Built for Humans + CTA | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4703 | 78383 | 10. Built for Humans + CTA | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4704 | 78400 | 10. Built for Humans + CTA | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4705 | 78417 | 10. Built for Humans + CTA | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4706 | 78433 | 10. Built for Humans + CTA | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4707 | 78450 | 10. Built for Humans + CTA | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4708 | 78467 | 10. Built for Humans + CTA | entrance | 4% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4709 | 78483 | 10. Built for Humans + CTA | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4710 | 78500 | 10. Built for Humans + CTA | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4711 | 78517 | 10. Built for Humans + CTA | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4712 | 78533 | 10. Built for Humans + CTA | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4713 | 78550 | 10. Built for Humans + CTA | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4714 | 78567 | 10. Built for Humans + CTA | entrance | 5% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4715 | 78583 | 10. Built for Humans + CTA | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4716 | 78600 | 10. Built for Humans + CTA | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4717 | 78617 | 10. Built for Humans + CTA | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4718 | 78633 | 10. Built for Humans + CTA | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4719 | 78650 | 10. Built for Humans + CTA | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4720 | 78667 | 10. Built for Humans + CTA | entrance | 6% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4721 | 78683 | 10. Built for Humans + CTA | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4722 | 78700 | 10. Built for Humans + CTA | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4723 | 78717 | 10. Built for Humans + CTA | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4724 | 78733 | 10. Built for Humans + CTA | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4725 | 78750 | 10. Built for Humans + CTA | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4726 | 78767 | 10. Built for Humans + CTA | entrance | 7% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4727 | 78783 | 10. Built for Humans + CTA | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4728 | 78800 | 10. Built for Humans + CTA | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4729 | 78817 | 10. Built for Humans + CTA | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4730 | 78833 | 10. Built for Humans + CTA | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4731 | 78850 | 10. Built for Humans + CTA | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4732 | 78867 | 10. Built for Humans + CTA | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4733 | 78883 | 10. Built for Humans + CTA | entrance | 8% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4734 | 78900 | 10. Built for Humans + CTA | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4735 | 78917 | 10. Built for Humans + CTA | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4736 | 78933 | 10. Built for Humans + CTA | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4737 | 78950 | 10. Built for Humans + CTA | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4738 | 78967 | 10. Built for Humans + CTA | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4739 | 78983 | 10. Built for Humans + CTA | entrance | 9% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4740 | 79000 | 10. Built for Humans + CTA | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4741 | 79017 | 10. Built for Humans + CTA | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4742 | 79033 | 10. Built for Humans + CTA | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4743 | 79050 | 10. Built for Humans + CTA | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4744 | 79067 | 10. Built for Humans + CTA | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4745 | 79083 | 10. Built for Humans + CTA | entrance | 10% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4746 | 79100 | 10. Built for Humans + CTA | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4747 | 79117 | 10. Built for Humans + CTA | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4748 | 79133 | 10. Built for Humans + CTA | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4749 | 79150 | 10. Built for Humans + CTA | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4750 | 79167 | 10. Built for Humans + CTA | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4751 | 79183 | 10. Built for Humans + CTA | entrance | 11% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4752 | 79200 | 10. Built for Humans + CTA | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4753 | 79217 | 10. Built for Humans + CTA | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4754 | 79233 | 10. Built for Humans + CTA | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4755 | 79250 | 10. Built for Humans + CTA | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4756 | 79267 | 10. Built for Humans + CTA | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4757 | 79283 | 10. Built for Humans + CTA | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4758 | 79300 | 10. Built for Humans + CTA | entrance | 12% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4759 | 79317 | 10. Built for Humans + CTA | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4760 | 79333 | 10. Built for Humans + CTA | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4761 | 79350 | 10. Built for Humans + CTA | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4762 | 79367 | 10. Built for Humans + CTA | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4763 | 79383 | 10. Built for Humans + CTA | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4764 | 79400 | 10. Built for Humans + CTA | entrance | 13% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4765 | 79417 | 10. Built for Humans + CTA | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4766 | 79433 | 10. Built for Humans + CTA | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4767 | 79450 | 10. Built for Humans + CTA | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4768 | 79467 | 10. Built for Humans + CTA | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4769 | 79483 | 10. Built for Humans + CTA | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4770 | 79500 | 10. Built for Humans + CTA | entrance | 14% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4771 | 79517 | 10. Built for Humans + CTA | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4772 | 79533 | 10. Built for Humans + CTA | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4773 | 79550 | 10. Built for Humans + CTA | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4774 | 79567 | 10. Built for Humans + CTA | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4775 | 79583 | 10. Built for Humans + CTA | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4776 | 79600 | 10. Built for Humans + CTA | entrance | 15% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4777 | 79617 | 10. Built for Humans + CTA | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4778 | 79633 | 10. Built for Humans + CTA | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4779 | 79650 | 10. Built for Humans + CTA | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4780 | 79667 | 10. Built for Humans + CTA | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4781 | 79683 | 10. Built for Humans + CTA | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4782 | 79700 | 10. Built for Humans + CTA | entrance | 16% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4783 | 79717 | 10. Built for Humans + CTA | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4784 | 79733 | 10. Built for Humans + CTA | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4785 | 79750 | 10. Built for Humans + CTA | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4786 | 79767 | 10. Built for Humans + CTA | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4787 | 79783 | 10. Built for Humans + CTA | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4788 | 79800 | 10. Built for Humans + CTA | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4789 | 79817 | 10. Built for Humans + CTA | entrance | 17% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4790 | 79833 | 10. Built for Humans + CTA | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4791 | 79850 | 10. Built for Humans + CTA | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4792 | 79867 | 10. Built for Humans + CTA | entrance | 18% | spike (ease-out) | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4793 | 79883 | 10. Built for Humans + CTA | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4794 | 79900 | 10. Built for Humans + CTA | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4795 | 79917 | 10. Built for Humans + CTA | develop/hold | 18% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4796 | 79933 | 10. Built for Humans + CTA | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4797 | 79950 | 10. Built for Humans + CTA | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4798 | 79967 | 10. Built for Humans + CTA | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4799 | 79983 | 10. Built for Humans + CTA | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4800 | 80000 | 10. Built for Humans + CTA | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4801 | 80017 | 10. Built for Humans + CTA | develop/hold | 19% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4802 | 80033 | 10. Built for Humans + CTA | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4803 | 80050 | 10. Built for Humans + CTA | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4804 | 80067 | 10. Built for Humans + CTA | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4805 | 80083 | 10. Built for Humans + CTA | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4806 | 80100 | 10. Built for Humans + CTA | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4807 | 80117 | 10. Built for Humans + CTA | develop/hold | 20% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4808 | 80133 | 10. Built for Humans + CTA | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4809 | 80150 | 10. Built for Humans + CTA | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4810 | 80167 | 10. Built for Humans + CTA | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4811 | 80183 | 10. Built for Humans + CTA | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4812 | 80200 | 10. Built for Humans + CTA | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4813 | 80217 | 10. Built for Humans + CTA | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4814 | 80233 | 10. Built for Humans + CTA | develop/hold | 21% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4815 | 80250 | 10. Built for Humans + CTA | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4816 | 80267 | 10. Built for Humans + CTA | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4817 | 80283 | 10. Built for Humans + CTA | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4818 | 80300 | 10. Built for Humans + CTA | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4819 | 80317 | 10. Built for Humans + CTA | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4820 | 80333 | 10. Built for Humans + CTA | develop/hold | 22% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4821 | 80350 | 10. Built for Humans + CTA | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4822 | 80367 | 10. Built for Humans + CTA | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4823 | 80383 | 10. Built for Humans + CTA | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4824 | 80400 | 10. Built for Humans + CTA | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4825 | 80417 | 10. Built for Humans + CTA | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4826 | 80433 | 10. Built for Humans + CTA | develop/hold | 23% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4827 | 80450 | 10. Built for Humans + CTA | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4828 | 80467 | 10. Built for Humans + CTA | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4829 | 80483 | 10. Built for Humans + CTA | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4830 | 80500 | 10. Built for Humans + CTA | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4831 | 80517 | 10. Built for Humans + CTA | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4832 | 80533 | 10. Built for Humans + CTA | develop/hold | 24% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4833 | 80550 | 10. Built for Humans + CTA | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4834 | 80567 | 10. Built for Humans + CTA | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4835 | 80583 | 10. Built for Humans + CTA | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4836 | 80600 | 10. Built for Humans + CTA | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4837 | 80617 | 10. Built for Humans + CTA | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4838 | 80633 | 10. Built for Humans + CTA | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4839 | 80650 | 10. Built for Humans + CTA | develop/hold | 25% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4840 | 80667 | 10. Built for Humans + CTA | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4841 | 80683 | 10. Built for Humans + CTA | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4842 | 80700 | 10. Built for Humans + CTA | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4843 | 80717 | 10. Built for Humans + CTA | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4844 | 80733 | 10. Built for Humans + CTA | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4845 | 80750 | 10. Built for Humans + CTA | develop/hold | 26% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4846 | 80767 | 10. Built for Humans + CTA | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4847 | 80783 | 10. Built for Humans + CTA | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4848 | 80800 | 10. Built for Humans + CTA | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4849 | 80817 | 10. Built for Humans + CTA | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4850 | 80833 | 10. Built for Humans + CTA | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4851 | 80850 | 10. Built for Humans + CTA | develop/hold | 27% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4852 | 80867 | 10. Built for Humans + CTA | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4853 | 80883 | 10. Built for Humans + CTA | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4854 | 80900 | 10. Built for Humans + CTA | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4855 | 80917 | 10. Built for Humans + CTA | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4856 | 80933 | 10. Built for Humans + CTA | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4857 | 80950 | 10. Built for Humans + CTA | develop/hold | 28% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4858 | 80967 | 10. Built for Humans + CTA | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4859 | 80983 | 10. Built for Humans + CTA | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4860 | 81000 | 10. Built for Humans + CTA | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4861 | 81017 | 10. Built for Humans + CTA | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4862 | 81033 | 10. Built for Humans + CTA | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4863 | 81050 | 10. Built for Humans + CTA | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4864 | 81067 | 10. Built for Humans + CTA | develop/hold | 29% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4865 | 81083 | 10. Built for Humans + CTA | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4866 | 81100 | 10. Built for Humans + CTA | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4867 | 81117 | 10. Built for Humans + CTA | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4868 | 81133 | 10. Built for Humans + CTA | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4869 | 81150 | 10. Built for Humans + CTA | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4870 | 81167 | 10. Built for Humans + CTA | develop/hold | 30% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4871 | 81183 | 10. Built for Humans + CTA | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4872 | 81200 | 10. Built for Humans + CTA | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4873 | 81217 | 10. Built for Humans + CTA | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4874 | 81233 | 10. Built for Humans + CTA | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4875 | 81250 | 10. Built for Humans + CTA | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4876 | 81267 | 10. Built for Humans + CTA | develop/hold | 31% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4877 | 81283 | 10. Built for Humans + CTA | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4878 | 81300 | 10. Built for Humans + CTA | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4879 | 81317 | 10. Built for Humans + CTA | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4880 | 81333 | 10. Built for Humans + CTA | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4881 | 81350 | 10. Built for Humans + CTA | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4882 | 81367 | 10. Built for Humans + CTA | develop/hold | 32% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4883 | 81383 | 10. Built for Humans + CTA | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4884 | 81400 | 10. Built for Humans + CTA | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4885 | 81417 | 10. Built for Humans + CTA | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4886 | 81433 | 10. Built for Humans + CTA | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4887 | 81450 | 10. Built for Humans + CTA | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4888 | 81467 | 10. Built for Humans + CTA | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4889 | 81483 | 10. Built for Humans + CTA | develop/hold | 33% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4890 | 81500 | 10. Built for Humans + CTA | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4891 | 81517 | 10. Built for Humans + CTA | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4892 | 81533 | 10. Built for Humans + CTA | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4893 | 81550 | 10. Built for Humans + CTA | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4894 | 81567 | 10. Built for Humans + CTA | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4895 | 81583 | 10. Built for Humans + CTA | develop/hold | 34% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4896 | 81600 | 10. Built for Humans + CTA | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4897 | 81617 | 10. Built for Humans + CTA | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4898 | 81633 | 10. Built for Humans + CTA | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4899 | 81650 | 10. Built for Humans + CTA | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4900 | 81667 | 10. Built for Humans + CTA | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4901 | 81683 | 10. Built for Humans + CTA | develop/hold | 35% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4902 | 81700 | 10. Built for Humans + CTA | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4903 | 81717 | 10. Built for Humans + CTA | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4904 | 81733 | 10. Built for Humans + CTA | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4905 | 81750 | 10. Built for Humans + CTA | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4906 | 81767 | 10. Built for Humans + CTA | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4907 | 81783 | 10. Built for Humans + CTA | develop/hold | 36% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4908 | 81800 | 10. Built for Humans + CTA | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4909 | 81817 | 10. Built for Humans + CTA | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4910 | 81833 | 10. Built for Humans + CTA | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4911 | 81850 | 10. Built for Humans + CTA | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4912 | 81867 | 10. Built for Humans + CTA | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4913 | 81883 | 10. Built for Humans + CTA | develop/hold | 37% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4914 | 81900 | 10. Built for Humans + CTA | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4915 | 81917 | 10. Built for Humans + CTA | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4916 | 81933 | 10. Built for Humans + CTA | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4917 | 81950 | 10. Built for Humans + CTA | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4918 | 81967 | 10. Built for Humans + CTA | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4919 | 81983 | 10. Built for Humans + CTA | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4920 | 82000 | 10. Built for Humans + CTA | develop/hold | 38% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4921 | 82017 | 10. Built for Humans + CTA | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4922 | 82033 | 10. Built for Humans + CTA | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4923 | 82050 | 10. Built for Humans + CTA | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4924 | 82067 | 10. Built for Humans + CTA | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4925 | 82083 | 10. Built for Humans + CTA | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4926 | 82100 | 10. Built for Humans + CTA | develop/hold | 39% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4927 | 82117 | 10. Built for Humans + CTA | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4928 | 82133 | 10. Built for Humans + CTA | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4929 | 82150 | 10. Built for Humans + CTA | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4930 | 82167 | 10. Built for Humans + CTA | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4931 | 82183 | 10. Built for Humans + CTA | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4932 | 82200 | 10. Built for Humans + CTA | develop/hold | 40% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4933 | 82217 | 10. Built for Humans + CTA | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4934 | 82233 | 10. Built for Humans + CTA | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4935 | 82250 | 10. Built for Humans + CTA | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4936 | 82267 | 10. Built for Humans + CTA | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4937 | 82283 | 10. Built for Humans + CTA | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4938 | 82300 | 10. Built for Humans + CTA | develop/hold | 41% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4939 | 82317 | 10. Built for Humans + CTA | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4940 | 82333 | 10. Built for Humans + CTA | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4941 | 82350 | 10. Built for Humans + CTA | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4942 | 82367 | 10. Built for Humans + CTA | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4943 | 82383 | 10. Built for Humans + CTA | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4944 | 82400 | 10. Built for Humans + CTA | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4945 | 82417 | 10. Built for Humans + CTA | develop/hold | 42% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4946 | 82433 | 10. Built for Humans + CTA | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4947 | 82450 | 10. Built for Humans + CTA | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4948 | 82467 | 10. Built for Humans + CTA | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4949 | 82483 | 10. Built for Humans + CTA | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4950 | 82500 | 10. Built for Humans + CTA | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4951 | 82517 | 10. Built for Humans + CTA | develop/hold | 43% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4952 | 82533 | 10. Built for Humans + CTA | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4953 | 82550 | 10. Built for Humans + CTA | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4954 | 82567 | 10. Built for Humans + CTA | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4955 | 82583 | 10. Built for Humans + CTA | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4956 | 82600 | 10. Built for Humans + CTA | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4957 | 82617 | 10. Built for Humans + CTA | develop/hold | 44% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4958 | 82633 | 10. Built for Humans + CTA | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4959 | 82650 | 10. Built for Humans + CTA | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4960 | 82667 | 10. Built for Humans + CTA | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4961 | 82683 | 10. Built for Humans + CTA | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4962 | 82700 | 10. Built for Humans + CTA | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4963 | 82717 | 10. Built for Humans + CTA | develop/hold | 45% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4964 | 82733 | 10. Built for Humans + CTA | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4965 | 82750 | 10. Built for Humans + CTA | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4966 | 82767 | 10. Built for Humans + CTA | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4967 | 82783 | 10. Built for Humans + CTA | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4968 | 82800 | 10. Built for Humans + CTA | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4969 | 82817 | 10. Built for Humans + CTA | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4970 | 82833 | 10. Built for Humans + CTA | develop/hold | 46% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4971 | 82850 | 10. Built for Humans + CTA | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4972 | 82867 | 10. Built for Humans + CTA | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4973 | 82883 | 10. Built for Humans + CTA | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4974 | 82900 | 10. Built for Humans + CTA | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4975 | 82917 | 10. Built for Humans + CTA | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4976 | 82933 | 10. Built for Humans + CTA | develop/hold | 47% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4977 | 82950 | 10. Built for Humans + CTA | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4978 | 82967 | 10. Built for Humans + CTA | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4979 | 82983 | 10. Built for Humans + CTA | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4980 | 83000 | 10. Built for Humans + CTA | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4981 | 83017 | 10. Built for Humans + CTA | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4982 | 83033 | 10. Built for Humans + CTA | develop/hold | 48% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4983 | 83050 | 10. Built for Humans + CTA | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4984 | 83067 | 10. Built for Humans + CTA | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4985 | 83083 | 10. Built for Humans + CTA | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4986 | 83100 | 10. Built for Humans + CTA | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4987 | 83117 | 10. Built for Humans + CTA | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4988 | 83133 | 10. Built for Humans + CTA | develop/hold | 49% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4989 | 83150 | 10. Built for Humans + CTA | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4990 | 83167 | 10. Built for Humans + CTA | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4991 | 83183 | 10. Built for Humans + CTA | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4992 | 83200 | 10. Built for Humans + CTA | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4993 | 83217 | 10. Built for Humans + CTA | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4994 | 83233 | 10. Built for Humans + CTA | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4995 | 83250 | 10. Built for Humans + CTA | develop/hold | 50% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4996 | 83267 | 10. Built for Humans + CTA | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4997 | 83283 | 10. Built for Humans + CTA | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4998 | 83300 | 10. Built for Humans + CTA | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 4999 | 83317 | 10. Built for Humans + CTA | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5000 | 83333 | 10. Built for Humans + CTA | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5001 | 83350 | 10. Built for Humans + CTA | develop/hold | 51% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5002 | 83367 | 10. Built for Humans + CTA | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5003 | 83383 | 10. Built for Humans + CTA | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5004 | 83400 | 10. Built for Humans + CTA | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5005 | 83417 | 10. Built for Humans + CTA | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5006 | 83433 | 10. Built for Humans + CTA | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5007 | 83450 | 10. Built for Humans + CTA | develop/hold | 52% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5008 | 83467 | 10. Built for Humans + CTA | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5009 | 83483 | 10. Built for Humans + CTA | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5010 | 83500 | 10. Built for Humans + CTA | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5011 | 83517 | 10. Built for Humans + CTA | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5012 | 83533 | 10. Built for Humans + CTA | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5013 | 83550 | 10. Built for Humans + CTA | develop/hold | 53% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5014 | 83567 | 10. Built for Humans + CTA | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5015 | 83583 | 10. Built for Humans + CTA | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5016 | 83600 | 10. Built for Humans + CTA | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5017 | 83617 | 10. Built for Humans + CTA | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5018 | 83633 | 10. Built for Humans + CTA | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5019 | 83650 | 10. Built for Humans + CTA | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5020 | 83667 | 10. Built for Humans + CTA | develop/hold | 54% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5021 | 83683 | 10. Built for Humans + CTA | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5022 | 83700 | 10. Built for Humans + CTA | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5023 | 83717 | 10. Built for Humans + CTA | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5024 | 83733 | 10. Built for Humans + CTA | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5025 | 83750 | 10. Built for Humans + CTA | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5026 | 83767 | 10. Built for Humans + CTA | develop/hold | 55% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5027 | 83783 | 10. Built for Humans + CTA | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5028 | 83800 | 10. Built for Humans + CTA | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5029 | 83817 | 10. Built for Humans + CTA | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5030 | 83833 | 10. Built for Humans + CTA | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5031 | 83850 | 10. Built for Humans + CTA | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5032 | 83867 | 10. Built for Humans + CTA | develop/hold | 56% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5033 | 83883 | 10. Built for Humans + CTA | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5034 | 83900 | 10. Built for Humans + CTA | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5035 | 83917 | 10. Built for Humans + CTA | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5036 | 83933 | 10. Built for Humans + CTA | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5037 | 83950 | 10. Built for Humans + CTA | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5038 | 83967 | 10. Built for Humans + CTA | develop/hold | 57% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5039 | 83983 | 10. Built for Humans + CTA | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5040 | 84000 | 10. Built for Humans + CTA | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5041 | 84017 | 10. Built for Humans + CTA | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5042 | 84033 | 10. Built for Humans + CTA | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5043 | 84050 | 10. Built for Humans + CTA | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5044 | 84067 | 10. Built for Humans + CTA | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5045 | 84083 | 10. Built for Humans + CTA | develop/hold | 58% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5046 | 84100 | 10. Built for Humans + CTA | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5047 | 84117 | 10. Built for Humans + CTA | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5048 | 84133 | 10. Built for Humans + CTA | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5049 | 84150 | 10. Built for Humans + CTA | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5050 | 84167 | 10. Built for Humans + CTA | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5051 | 84183 | 10. Built for Humans + CTA | develop/hold | 59% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5052 | 84200 | 10. Built for Humans + CTA | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5053 | 84217 | 10. Built for Humans + CTA | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5054 | 84233 | 10. Built for Humans + CTA | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5055 | 84250 | 10. Built for Humans + CTA | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5056 | 84267 | 10. Built for Humans + CTA | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5057 | 84283 | 10. Built for Humans + CTA | develop/hold | 60% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5058 | 84300 | 10. Built for Humans + CTA | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5059 | 84317 | 10. Built for Humans + CTA | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5060 | 84333 | 10. Built for Humans + CTA | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5061 | 84350 | 10. Built for Humans + CTA | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5062 | 84367 | 10. Built for Humans + CTA | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5063 | 84383 | 10. Built for Humans + CTA | develop/hold | 61% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5064 | 84400 | 10. Built for Humans + CTA | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5065 | 84417 | 10. Built for Humans + CTA | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5066 | 84433 | 10. Built for Humans + CTA | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5067 | 84450 | 10. Built for Humans + CTA | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5068 | 84467 | 10. Built for Humans + CTA | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5069 | 84483 | 10. Built for Humans + CTA | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5070 | 84500 | 10. Built for Humans + CTA | develop/hold | 62% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5071 | 84517 | 10. Built for Humans + CTA | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5072 | 84533 | 10. Built for Humans + CTA | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5073 | 84550 | 10. Built for Humans + CTA | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5074 | 84567 | 10. Built for Humans + CTA | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5075 | 84583 | 10. Built for Humans + CTA | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5076 | 84600 | 10. Built for Humans + CTA | develop/hold | 63% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5077 | 84617 | 10. Built for Humans + CTA | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5078 | 84633 | 10. Built for Humans + CTA | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5079 | 84650 | 10. Built for Humans + CTA | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5080 | 84667 | 10. Built for Humans + CTA | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5081 | 84683 | 10. Built for Humans + CTA | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5082 | 84700 | 10. Built for Humans + CTA | develop/hold | 64% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5083 | 84717 | 10. Built for Humans + CTA | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5084 | 84733 | 10. Built for Humans + CTA | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5085 | 84750 | 10. Built for Humans + CTA | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5086 | 84767 | 10. Built for Humans + CTA | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5087 | 84783 | 10. Built for Humans + CTA | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5088 | 84800 | 10. Built for Humans + CTA | develop/hold | 65% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5089 | 84817 | 10. Built for Humans + CTA | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5090 | 84833 | 10. Built for Humans + CTA | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5091 | 84850 | 10. Built for Humans + CTA | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5092 | 84867 | 10. Built for Humans + CTA | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5093 | 84883 | 10. Built for Humans + CTA | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5094 | 84900 | 10. Built for Humans + CTA | develop/hold | 66% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5095 | 84917 | 10. Built for Humans + CTA | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5096 | 84933 | 10. Built for Humans + CTA | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5097 | 84950 | 10. Built for Humans + CTA | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5098 | 84967 | 10. Built for Humans + CTA | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5099 | 84983 | 10. Built for Humans + CTA | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5100 | 85000 | 10. Built for Humans + CTA | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5101 | 85017 | 10. Built for Humans + CTA | develop/hold | 67% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5102 | 85033 | 10. Built for Humans + CTA | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5103 | 85050 | 10. Built for Humans + CTA | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5104 | 85067 | 10. Built for Humans + CTA | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5105 | 85083 | 10. Built for Humans + CTA | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5106 | 85100 | 10. Built for Humans + CTA | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5107 | 85117 | 10. Built for Humans + CTA | develop/hold | 68% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5108 | 85133 | 10. Built for Humans + CTA | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5109 | 85150 | 10. Built for Humans + CTA | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5110 | 85167 | 10. Built for Humans + CTA | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5111 | 85183 | 10. Built for Humans + CTA | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5112 | 85200 | 10. Built for Humans + CTA | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5113 | 85217 | 10. Built for Humans + CTA | develop/hold | 69% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5114 | 85233 | 10. Built for Humans + CTA | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5115 | 85250 | 10. Built for Humans + CTA | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5116 | 85267 | 10. Built for Humans + CTA | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5117 | 85283 | 10. Built for Humans + CTA | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5118 | 85300 | 10. Built for Humans + CTA | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5119 | 85317 | 10. Built for Humans + CTA | develop/hold | 70% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5120 | 85333 | 10. Built for Humans + CTA | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5121 | 85350 | 10. Built for Humans + CTA | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5122 | 85367 | 10. Built for Humans + CTA | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5123 | 85383 | 10. Built for Humans + CTA | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5124 | 85400 | 10. Built for Humans + CTA | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5125 | 85417 | 10. Built for Humans + CTA | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5126 | 85433 | 10. Built for Humans + CTA | develop/hold | 71% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5127 | 85450 | 10. Built for Humans + CTA | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5128 | 85467 | 10. Built for Humans + CTA | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5129 | 85483 | 10. Built for Humans + CTA | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5130 | 85500 | 10. Built for Humans + CTA | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5131 | 85517 | 10. Built for Humans + CTA | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5132 | 85533 | 10. Built for Humans + CTA | develop/hold | 72% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5133 | 85550 | 10. Built for Humans + CTA | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5134 | 85567 | 10. Built for Humans + CTA | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5135 | 85583 | 10. Built for Humans + CTA | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5136 | 85600 | 10. Built for Humans + CTA | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5137 | 85617 | 10. Built for Humans + CTA | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5138 | 85633 | 10. Built for Humans + CTA | develop/hold | 73% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5139 | 85650 | 10. Built for Humans + CTA | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5140 | 85667 | 10. Built for Humans + CTA | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5141 | 85683 | 10. Built for Humans + CTA | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5142 | 85700 | 10. Built for Humans + CTA | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5143 | 85717 | 10. Built for Humans + CTA | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5144 | 85733 | 10. Built for Humans + CTA | develop/hold | 74% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5145 | 85750 | 10. Built for Humans + CTA | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5146 | 85767 | 10. Built for Humans + CTA | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5147 | 85783 | 10. Built for Humans + CTA | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5148 | 85800 | 10. Built for Humans + CTA | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5149 | 85817 | 10. Built for Humans + CTA | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5150 | 85833 | 10. Built for Humans + CTA | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5151 | 85850 | 10. Built for Humans + CTA | develop/hold | 75% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5152 | 85867 | 10. Built for Humans + CTA | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5153 | 85883 | 10. Built for Humans + CTA | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5154 | 85900 | 10. Built for Humans + CTA | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5155 | 85917 | 10. Built for Humans + CTA | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5156 | 85933 | 10. Built for Humans + CTA | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5157 | 85950 | 10. Built for Humans + CTA | develop/hold | 76% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5158 | 85967 | 10. Built for Humans + CTA | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5159 | 85983 | 10. Built for Humans + CTA | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5160 | 86000 | 10. Built for Humans + CTA | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5161 | 86017 | 10. Built for Humans + CTA | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5162 | 86033 | 10. Built for Humans + CTA | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5163 | 86050 | 10. Built for Humans + CTA | develop/hold | 77% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5164 | 86067 | 10. Built for Humans + CTA | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5165 | 86083 | 10. Built for Humans + CTA | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5166 | 86100 | 10. Built for Humans + CTA | develop/hold | 78% | drift/hold | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5167 | 86117 | 10. Built for Humans + CTA | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5168 | 86133 | 10. Built for Humans + CTA | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5169 | 86150 | 10. Built for Humans + CTA | payoff/settle | 78% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5170 | 86167 | 10. Built for Humans + CTA | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5171 | 86183 | 10. Built for Humans + CTA | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5172 | 86200 | 10. Built for Humans + CTA | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5173 | 86217 | 10. Built for Humans + CTA | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5174 | 86233 | 10. Built for Humans + CTA | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5175 | 86250 | 10. Built for Humans + CTA | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5176 | 86267 | 10. Built for Humans + CTA | payoff/settle | 79% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5177 | 86283 | 10. Built for Humans + CTA | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5178 | 86300 | 10. Built for Humans + CTA | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5179 | 86317 | 10. Built for Humans + CTA | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5180 | 86333 | 10. Built for Humans + CTA | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5181 | 86350 | 10. Built for Humans + CTA | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5182 | 86367 | 10. Built for Humans + CTA | payoff/settle | 80% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5183 | 86383 | 10. Built for Humans + CTA | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5184 | 86400 | 10. Built for Humans + CTA | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5185 | 86417 | 10. Built for Humans + CTA | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5186 | 86433 | 10. Built for Humans + CTA | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5187 | 86450 | 10. Built for Humans + CTA | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5188 | 86467 | 10. Built for Humans + CTA | payoff/settle | 81% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5189 | 86483 | 10. Built for Humans + CTA | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5190 | 86500 | 10. Built for Humans + CTA | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5191 | 86517 | 10. Built for Humans + CTA | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5192 | 86533 | 10. Built for Humans + CTA | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5193 | 86550 | 10. Built for Humans + CTA | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5194 | 86567 | 10. Built for Humans + CTA | payoff/settle | 82% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5195 | 86583 | 10. Built for Humans + CTA | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5196 | 86600 | 10. Built for Humans + CTA | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5197 | 86617 | 10. Built for Humans + CTA | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5198 | 86633 | 10. Built for Humans + CTA | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5199 | 86650 | 10. Built for Humans + CTA | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5200 | 86667 | 10. Built for Humans + CTA | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5201 | 86683 | 10. Built for Humans + CTA | payoff/settle | 83% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5202 | 86700 | 10. Built for Humans + CTA | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5203 | 86717 | 10. Built for Humans + CTA | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5204 | 86733 | 10. Built for Humans + CTA | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5205 | 86750 | 10. Built for Humans + CTA | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5206 | 86767 | 10. Built for Humans + CTA | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5207 | 86783 | 10. Built for Humans + CTA | payoff/settle | 84% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5208 | 86800 | 10. Built for Humans + CTA | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5209 | 86817 | 10. Built for Humans + CTA | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5210 | 86833 | 10. Built for Humans + CTA | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5211 | 86850 | 10. Built for Humans + CTA | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5212 | 86867 | 10. Built for Humans + CTA | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5213 | 86883 | 10. Built for Humans + CTA | payoff/settle | 85% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5214 | 86900 | 10. Built for Humans + CTA | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5215 | 86917 | 10. Built for Humans + CTA | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5216 | 86933 | 10. Built for Humans + CTA | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5217 | 86950 | 10. Built for Humans + CTA | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5218 | 86967 | 10. Built for Humans + CTA | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5219 | 86983 | 10. Built for Humans + CTA | payoff/settle | 86% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5220 | 87000 | 10. Built for Humans + CTA | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5221 | 87017 | 10. Built for Humans + CTA | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5222 | 87033 | 10. Built for Humans + CTA | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5223 | 87050 | 10. Built for Humans + CTA | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5224 | 87067 | 10. Built for Humans + CTA | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5225 | 87083 | 10. Built for Humans + CTA | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5226 | 87100 | 10. Built for Humans + CTA | payoff/settle | 87% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5227 | 87117 | 10. Built for Humans + CTA | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5228 | 87133 | 10. Built for Humans + CTA | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5229 | 87150 | 10. Built for Humans + CTA | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5230 | 87167 | 10. Built for Humans + CTA | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5231 | 87183 | 10. Built for Humans + CTA | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5232 | 87200 | 10. Built for Humans + CTA | payoff/settle | 88% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5233 | 87217 | 10. Built for Humans + CTA | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5234 | 87233 | 10. Built for Humans + CTA | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5235 | 87250 | 10. Built for Humans + CTA | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5236 | 87267 | 10. Built for Humans + CTA | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5237 | 87283 | 10. Built for Humans + CTA | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5238 | 87300 | 10. Built for Humans + CTA | payoff/settle | 89% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5239 | 87317 | 10. Built for Humans + CTA | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5240 | 87333 | 10. Built for Humans + CTA | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5241 | 87350 | 10. Built for Humans + CTA | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5242 | 87367 | 10. Built for Humans + CTA | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5243 | 87383 | 10. Built for Humans + CTA | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5244 | 87400 | 10. Built for Humans + CTA | payoff/settle | 90% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5245 | 87417 | 10. Built for Humans + CTA | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5246 | 87433 | 10. Built for Humans + CTA | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5247 | 87450 | 10. Built for Humans + CTA | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5248 | 87467 | 10. Built for Humans + CTA | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5249 | 87483 | 10. Built for Humans + CTA | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5250 | 87500 | 10. Built for Humans + CTA | payoff/settle | 91% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5251 | 87517 | 10. Built for Humans + CTA | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5252 | 87533 | 10. Built for Humans + CTA | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5253 | 87550 | 10. Built for Humans + CTA | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5254 | 87567 | 10. Built for Humans + CTA | payoff/settle | 92% | settle | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5255 | 87583 | 10. Built for Humans + CTA | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5256 | 87600 | 10. Built for Humans + CTA | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5257 | 87617 | 10. Built for Humans + CTA | exit/overlap | 92% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5258 | 87633 | 10. Built for Humans + CTA | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5259 | 87650 | 10. Built for Humans + CTA | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5260 | 87667 | 10. Built for Humans + CTA | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5261 | 87683 | 10. Built for Humans + CTA | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5262 | 87700 | 10. Built for Humans + CTA | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5263 | 87717 | 10. Built for Humans + CTA | exit/overlap | 93% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5264 | 87733 | 10. Built for Humans + CTA | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5265 | 87750 | 10. Built for Humans + CTA | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5266 | 87767 | 10. Built for Humans + CTA | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5267 | 87783 | 10. Built for Humans + CTA | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5268 | 87800 | 10. Built for Humans + CTA | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5269 | 87817 | 10. Built for Humans + CTA | exit/overlap | 94% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5270 | 87833 | 10. Built for Humans + CTA | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5271 | 87850 | 10. Built for Humans + CTA | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5272 | 87867 | 10. Built for Humans + CTA | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5273 | 87883 | 10. Built for Humans + CTA | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5274 | 87900 | 10. Built for Humans + CTA | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5275 | 87917 | 10. Built for Humans + CTA | exit/overlap | 95% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5276 | 87933 | 10. Built for Humans + CTA | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5277 | 87950 | 10. Built for Humans + CTA | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5278 | 87967 | 10. Built for Humans + CTA | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5279 | 87983 | 10. Built for Humans + CTA | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5280 | 88000 | 10. Built for Humans + CTA | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5281 | 88017 | 10. Built for Humans + CTA | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5282 | 88033 | 10. Built for Humans + CTA | exit/overlap | 96% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5283 | 88050 | 10. Built for Humans + CTA | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5284 | 88067 | 10. Built for Humans + CTA | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5285 | 88083 | 10. Built for Humans + CTA | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5286 | 88100 | 10. Built for Humans + CTA | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5287 | 88117 | 10. Built for Humans + CTA | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5288 | 88133 | 10. Built for Humans + CTA | exit/overlap | 97% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5289 | 88150 | 10. Built for Humans + CTA | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5290 | 88167 | 10. Built for Humans + CTA | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5291 | 88183 | 10. Built for Humans + CTA | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5292 | 88200 | 10. Built for Humans + CTA | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5293 | 88217 | 10. Built for Humans + CTA | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5294 | 88233 | 10. Built for Humans + CTA | exit/overlap | 98% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5295 | 88250 | 10. Built for Humans + CTA | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5296 | 88267 | 10. Built for Humans + CTA | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5297 | 88283 | 10. Built for Humans + CTA | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5298 | 88300 | 10. Built for Humans + CTA | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5299 | 88317 | 10. Built for Humans + CTA | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5300 | 88333 | 10. Built for Humans + CTA | exit/overlap | 99% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5301 | 88350 | 10. Built for Humans + CTA | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5302 | 88367 | 10. Built for Humans + CTA | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5303 | 88383 | 10. Built for Humans + CTA | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |
| 5304 | 88400 | 10. Built for Humans + CTA | exit/overlap | 100% | exit fast + overlap | glass card deck + progress-bar-turned-light-beam; mascot Alvin |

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

