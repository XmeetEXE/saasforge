# Film breakdown — WasteProtection (73.4s, 30fps)

Reference (link only, video not included; rights stay with owners): https://www.youtube.com/watch?v=J6A7JcbkWvM

Learn the patterns; never copy assets, layouts, copy, logos or UI. Timings are measured from frame analysis at native fps, ±1 frame. Easing names are equivalents inferred from spacing/blur, not project files. Colours read from compressed frames. Audio loudness only where stated; VO/SFX sync unverified unless noted.

- **World:** deep violet void + black chapters + lavender-white
- **Protagonist:** giant chapter word + sparkle motif
- **Accent discipline:** violet; red exactly once = alarm
- **Duration / frames:** 73400 ms / ~2202 frames at 30fps (33.3 ms/frame)
- **Beats:** 14 measured beats below

## Essence

A launch film, not a demo: 13 seconds of typography theatre before any UI (small typed line, letters assembling over a particle wave, giant word flying past camera), then feature chapters each introduced by a giant word with the same fly-past grammar, floating UI panels, a dark map sequence, calm black lockup. Premium through restraint: huge type, slow holds, one accent, long easings.

## Colour system

Deep violet gradient void (darker, more saturated than typical) plus black chapters; light chapters lavender-white, UI panels white with violet accents. Particle wave (blue-violet dot terrain) bottom third only as the AI metaphor. Red once (alert glow on map) = single semantic alarm. Sparkle/star is the brand motif and grows to fill frame as transition.

Rules to extract: one accent owns identity; semantic colour only for state (success/alarm/warning); a warm colour used once in a cool film is a plot event; colour change = state change, never decoration; consistent light direction; glow/glass/gradient is the depth system; background is an actor with slow drift, never frozen, never competing.

## Typography

No captions; headline type only, two scales: tiny centred line (whisper) vs giant fly-past (shout). That contrast, repeated, is the identity. Words settle violet to white.

General law: kinetic type is the caption. Sentence case, one idea per line, keyword in accent, pain word warm, brand word accent. Arriving text tinted/blurred, settled neutral. Exits blur+drift, tracking-out, shrink-to-corner or camera move, never plain fade alone. Small type + generous negative space = confidence.

## Camera

Slower, cinematic: long dolly-through type, slow pull-backs, gentle pans across stat strip and marquee, near-static UI with micro-drift. Fly-past accelerates through letters then long ease-out tail into the tiny settled line; holds truly still (energy <1) make the next move feel bigger.

General law: calm camera, energetic objects. Slow push/pull/pan/orbit/tracking, dive to click target, pull back to reveal system. Whip is punctuation. UI planes enter 3D-tilted (perspective ~1200px, rotationY -15..-35deg, rotationX 8-18deg) and correct to front; cards lift toward camera 100-200 ms stagger; exit past camera with blur.

## Sound

Loudness not the measured focus here; assume nothing. Target about -14 LUFS, TP <= -1 dBTP. Sparse cues on letter convergence, fly-past whoosh (long, low), chapter cuts (silence can be the cue), map pin pops, sparkle wipes, lockup draw.

## Beat timeline (ms)

| # | Start ms | End ms | Dur ms | % of film | Beat | Visual | Technique (measured) | Typography | Camera | Transition in |
|---|---|---|---|---|---|---|---|---|---|---|

| 1 | 0 | 3000 | 3000 | 4.1% | Whisper typed line | Small line types centre: 'The Advanced Waste Management Platform'; long hold | Typing 200-1600 ms, block cursor, 60-90 ms/char, words violet to white; then ~1400 ms static hold (energy ~0.6): hold is the luxury signal | Tiny centred line | Locked, truly still | Cold open whisper |
| 2 | 3000 | 5100 | 2099 | 2.9% | Real-world line + particle wave | 'Built for real-world operations'; particle wave rises bottom third | Wave rise under type; type settle violet to white | Small line | Slow push | Background actor enters under type |
| 3 | 5100 | 6700 | 1600 | 2.2% | Letter scatter converge | 'Powered by AI' chars scattered across frame converge to baseline | Scatter offsets +-40% frame; converge 5100-5800 ms (~700 ms) ease-out expo, bulk travel 5430-5670 ms, micro-settle to 5830 ms; simultaneous, no stagger order, like magnets | Letters are the animation | Locked | Scatter-to-line morph |
| 4 | 6700 | 12800 | 6100 | 8.3% | Giant fly-past + icon orbit | GIANT 'Introducing WasteProtection' flies past camera, settles tiny centred; icon orbit ring | Fly-past 6700-10300 ms (~3600 ms) at ~400% frame width, motion blur at edges, diff spikes at word boundaries; ease-in-out long tail; ring expands, feature icons pop stagger 200-300 ms, gentle float, pull-back | Giant cropped to tiny settled: scale contrast is the trick | Dolly through/past type, then pull back | Chapter grammar: fly-past (repeated x3) |
| 5 | 12800 | 15200 | 2399 | 3.3% | Light world dashboard rise | 'All In One Integrated System'; dashboard rises | Hard-ish cut to light at 12833 ms (diff 184, biggest mid spike); panel rises + untilts ~900 ms; headline words stagger ~250 ms | Headline stagger | Push-in as panel untilts | World-flip cut (allowed punctuation) |
| 6 | 15200 | 24600 | 9400 | 12.8% | Dashboard tour | Cursor tour: Bins Pickup, Routes; longest UI beat ~9 s | Panel mostly frontal, cursor moves, rows highlight, page switches soft crossfade ~300 ms inside panel while panel slow scale-drifts; callout boxes draw around stats | UI labels; callouts annotate | Near-static micro-drift | Crossfades inside a continuous panel |
| 7 | 24600 | 30200 | 5599 | 7.6% | Stat strip + panel fan | 'Unified Platform' stat strip pans; panel stack fans out; background darkens to black | Stat pan 25600-28000 ms, numbers count/settle; 3 panels slide apart in Z-stack 28000-30200 ms; lighting change = transition into map chapter | KPI numbers as type | Pan across strip, then locked | Background colour morph while objects stay |
| 8 | 30200 | 35100 | 4900 | 6.7% | Dark map + red alert | Route line draws, bin pins pop, truck card, red alert glow | Route stroke-draw ~1200 ms from ~30600 ms; pins stagger ~150 ms; pulse rings from truck; info cards slide; red glow fade ~400 ms at 35000 ms, only red in film | Map labels minimal | Slow push over map | Lighting morph into chapter |
| 9 | 35100 | 38700 | 3600 | 4.9% | Map shrink-to-card + question | Full-frame map scales into rounded card on white; notification chips stack; 'But what happens next?' | Shrink 35100-35900 ms (~800 ms) ease-in-out, radius grows; chips stagger ~250 ms; question text slides from both sides around card | Question cliffhanger | Locked; object shrinks | Shrink-to-card |
| 10 | 38700 | 46400 | 7699 | 10.5% | Arlo chapter + chat cycle | Giant 'Arlo' fly-past, Ask Arlo chat panel, questions cycle | Fly-past 38700-40400 ms same grammar; chat question types/swaps every ~1300 ms 42500-46400 ms, previous shrinks up and fades (stacked history), panel still, only text moves | Chat text is the motion | Dolly-through, then locked | Fly-past chapter grammar |
| 11 | 46400 | 52000 | 5600 | 7.6% | Sparkle wipe + SmartOps | Sparkle grows to fill frame, waveform line, giant 'SmartOps', phone notifications | Sparkle wipe 46433-47800 ms (~1400 ms) grow-fill-shrink; SmartOps fly-past 49500-51200 ms | Giant word again | Through sparkle, then type | Sparkle scale wipe |
| 12 | 52000 | 59200 | 7200 | 9.8% | Skeleton build + photo tiles | Skeleton UI builds itself; photo tiles assemble, one enlarges, all shrink into sparkle shape | World cut 52033 ms; grey blocks wipe left-to-right stagger ~100 ms, colour/photos resolve; tiles scale-pop stagger, label chip, morph to brand motif | Labels on tiles | Locked; build is motion | World-flip cut, then self-build |
| 13 | 59200 | 64000 | 4799 | 6.5% | More than software + pill marquee | Sparkle text 'More than Software / It's a Smarter way'; keyword pill marquee 3 rows | Marquee rows scroll opposite directions 61200-62700 ms; camera pulls back, rows shrink to texture | Statement lines + keyword pills | Pull-back to texture | Pull-back reveal |
| 14 | 64000 | 73400 | 9400 | 12.8% | Globe, get started, lockup | Globe + 'Get started', URL, black logo lockup draw-on, hold; hard cut black 72067 ms | Shield icon stroke-draw ~600 ms from 67500 ms; wordmark mask reveal right-to-left ~500 ms; 2000 ms+ static hold on black | Wordmark draw-on | Locked stillness | Draw-on lockup, final black cut |

## Beat-by-beat deep notes

### Beat 1: Whisper typed line (0-3000 ms, 3000 ms)

- **What is on screen:** Small line types centre: 'The Advanced Waste Management Platform'; long hold.
- **Technique / measured timing:** Typing 200-1600 ms, block cursor, 60-90 ms/char, words violet to white; then ~1400 ms static hold (energy ~0.6): hold is the luxury signal.
- **Typography role:** Tiny centred line.
- **Camera:** Locked, truly still.
- **Transition in:** Cold open whisper.
- **Narrative job:** hook/recognition at 0-4% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 2: Real-world line + particle wave (3000-5100 ms, 2100 ms)

- **What is on screen:** 'Built for real-world operations'; particle wave rises bottom third.
- **Technique / measured timing:** Wave rise under type; type settle violet to white.
- **Typography role:** Small line.
- **Camera:** Slow push.
- **Transition in:** Background actor enters under type.
- **Narrative job:** claim, demonstration or proof at 4-7% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 3: Letter scatter converge (5100-6700 ms, 1600 ms)

- **What is on screen:** 'Powered by AI' chars scattered across frame converge to baseline.
- **Technique / measured timing:** Scatter offsets +-40% frame; converge 5100-5800 ms (~700 ms) ease-out expo, bulk travel 5430-5670 ms, micro-settle to 5830 ms; simultaneous, no stagger order, like magnets.
- **Typography role:** Letters are the animation.
- **Camera:** Locked.
- **Transition in:** Scatter-to-line morph.
- **Narrative job:** claim, demonstration or proof at 7-9% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 4: Giant fly-past + icon orbit (6700-12800 ms, 6100 ms)

- **What is on screen:** GIANT 'Introducing WasteProtection' flies past camera, settles tiny centred; icon orbit ring.
- **Technique / measured timing:** Fly-past 6700-10300 ms (~3600 ms) at ~400% frame width, motion blur at edges, diff spikes at word boundaries; ease-in-out long tail; ring expands, feature icons pop stagger 200-300 ms, gentle float, pull-back.
- **Typography role:** Giant cropped to tiny settled: scale contrast is the trick.
- **Camera:** Dolly through/past type, then pull back.
- **Transition in:** Chapter grammar: fly-past (repeated x3).
- **Narrative job:** claim, demonstration or proof at 9-17% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 5: Light world dashboard rise (12800-15200 ms, 2400 ms)

- **What is on screen:** 'All In One Integrated System'; dashboard rises.
- **Technique / measured timing:** Hard-ish cut to light at 12833 ms (diff 184, biggest mid spike); panel rises + untilts ~900 ms; headline words stagger ~250 ms.
- **Typography role:** Headline stagger.
- **Camera:** Push-in as panel untilts.
- **Transition in:** World-flip cut (allowed punctuation).
- **Narrative job:** claim, demonstration or proof at 17-21% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 6: Dashboard tour (15200-24600 ms, 9400 ms)

- **What is on screen:** Cursor tour: Bins Pickup, Routes; longest UI beat ~9 s.
- **Technique / measured timing:** Panel mostly frontal, cursor moves, rows highlight, page switches soft crossfade ~300 ms inside panel while panel slow scale-drifts; callout boxes draw around stats.
- **Typography role:** UI labels; callouts annotate.
- **Camera:** Near-static micro-drift.
- **Transition in:** Crossfades inside a continuous panel.
- **Narrative job:** claim, demonstration or proof at 21-34% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 7: Stat strip + panel fan (24600-30200 ms, 5600 ms)

- **What is on screen:** 'Unified Platform' stat strip pans; panel stack fans out; background darkens to black.
- **Technique / measured timing:** Stat pan 25600-28000 ms, numbers count/settle; 3 panels slide apart in Z-stack 28000-30200 ms; lighting change = transition into map chapter.
- **Typography role:** KPI numbers as type.
- **Camera:** Pan across strip, then locked.
- **Transition in:** Background colour morph while objects stay.
- **Narrative job:** claim, demonstration or proof at 34-41% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 8: Dark map + red alert (30200-35100 ms, 4900 ms)

- **What is on screen:** Route line draws, bin pins pop, truck card, red alert glow.
- **Technique / measured timing:** Route stroke-draw ~1200 ms from ~30600 ms; pins stagger ~150 ms; pulse rings from truck; info cards slide; red glow fade ~400 ms at 35000 ms, only red in film.
- **Typography role:** Map labels minimal.
- **Camera:** Slow push over map.
- **Transition in:** Lighting morph into chapter.
- **Narrative job:** claim, demonstration or proof at 41-48% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 9: Map shrink-to-card + question (35100-38700 ms, 3600 ms)

- **What is on screen:** Full-frame map scales into rounded card on white; notification chips stack; 'But what happens next?'.
- **Technique / measured timing:** Shrink 35100-35900 ms (~800 ms) ease-in-out, radius grows; chips stagger ~250 ms; question text slides from both sides around card.
- **Typography role:** Question cliffhanger.
- **Camera:** Locked; object shrinks.
- **Transition in:** Shrink-to-card.
- **Narrative job:** claim, demonstration or proof at 48-53% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 10: Arlo chapter + chat cycle (38700-46400 ms, 7700 ms)

- **What is on screen:** Giant 'Arlo' fly-past, Ask Arlo chat panel, questions cycle.
- **Technique / measured timing:** Fly-past 38700-40400 ms same grammar; chat question types/swaps every ~1300 ms 42500-46400 ms, previous shrinks up and fades (stacked history), panel still, only text moves.
- **Typography role:** Chat text is the motion.
- **Camera:** Dolly-through, then locked.
- **Transition in:** Fly-past chapter grammar.
- **Narrative job:** claim, demonstration or proof at 53-63% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 11: Sparkle wipe + SmartOps (46400-52000 ms, 5600 ms)

- **What is on screen:** Sparkle grows to fill frame, waveform line, giant 'SmartOps', phone notifications.
- **Technique / measured timing:** Sparkle wipe 46433-47800 ms (~1400 ms) grow-fill-shrink; SmartOps fly-past 49500-51200 ms.
- **Typography role:** Giant word again.
- **Camera:** Through sparkle, then type.
- **Transition in:** Sparkle scale wipe.
- **Narrative job:** claim, demonstration or proof at 63-71% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 12: Skeleton build + photo tiles (52000-59200 ms, 7200 ms)

- **What is on screen:** Skeleton UI builds itself; photo tiles assemble, one enlarges, all shrink into sparkle shape.
- **Technique / measured timing:** World cut 52033 ms; grey blocks wipe left-to-right stagger ~100 ms, colour/photos resolve; tiles scale-pop stagger, label chip, morph to brand motif.
- **Typography role:** Labels on tiles.
- **Camera:** Locked; build is motion.
- **Transition in:** World-flip cut, then self-build.
- **Narrative job:** claim, demonstration or proof at 71-81% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 13: More than software + pill marquee (59200-64000 ms, 4800 ms)

- **What is on screen:** Sparkle text 'More than Software / It's a Smarter way'; keyword pill marquee 3 rows.
- **Technique / measured timing:** Marquee rows scroll opposite directions 61200-62700 ms; camera pulls back, rows shrink to texture.
- **Typography role:** Statement lines + keyword pills.
- **Camera:** Pull-back to texture.
- **Transition in:** Pull-back reveal.
- **Narrative job:** claim, demonstration or proof at 81-87% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 14: Globe, get started, lockup (64000-73400 ms, 9400 ms)

- **What is on screen:** Globe + 'Get started', URL, black logo lockup draw-on, hold; hard cut black 72067 ms.
- **Technique / measured timing:** Shield icon stroke-draw ~600 ms from 67500 ms; wordmark mask reveal right-to-left ~500 ms; 2000 ms+ static hold on black.
- **Typography role:** Wordmark draw-on.
- **Camera:** Locked stillness.
- **Transition in:** Draw-on lockup, final black cut.
- **Narrative job:** lockup/memory at 87-100% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

## Transitions catalogue (this film)

- Beat 1 in: Cold open whisper. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 2 in: Background actor enters under type. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 3 in: Scatter-to-line morph. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 4 in: Chapter grammar: fly-past (repeated x3). Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 5 in: World-flip cut (allowed punctuation). Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 6 in: Crossfades inside a continuous panel. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 7 in: Background colour morph while objects stay. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 8 in: Lighting morph into chapter. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 9 in: Shrink-to-card. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 10 in: Fly-past chapter grammar. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 11 in: Sparkle scale wipe. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 12 in: World-flip cut, then self-build. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 13 in: Pull-back reveal. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 14 in: Draw-on lockup, final black cut. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.

## Steals (patterns, adapted — never assets)

1. **Whisper-line to giant-word scale contrast as a chapter system.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
2. **Letter-scatter convergence for the AI moment over a particle wave.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
3. **Map shrink-to-card with notifications stacking outside it.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
4. **Skeleton-UI self-build (grey blocks resolve to colour/photos).**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
5. **Photo tiles morphing into the logo motif.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
6. **One red alarm moment in an all-violet film.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
7. **Long static holds (~1400 ms+) as a premium signal.**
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

| 0 | 0 | 1. Whisper typed line | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1 | 33 | 1. Whisper typed line | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 2 | 67 | 1. Whisper typed line | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 3 | 100 | 1. Whisper typed line | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 4 | 133 | 1. Whisper typed line | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 5 | 167 | 1. Whisper typed line | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 6 | 200 | 1. Whisper typed line | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 7 | 233 | 1. Whisper typed line | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 8 | 267 | 1. Whisper typed line | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 9 | 300 | 1. Whisper typed line | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 10 | 333 | 1. Whisper typed line | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 11 | 367 | 1. Whisper typed line | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 12 | 400 | 1. Whisper typed line | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 13 | 433 | 1. Whisper typed line | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 14 | 467 | 1. Whisper typed line | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 15 | 500 | 1. Whisper typed line | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 16 | 533 | 1. Whisper typed line | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 17 | 567 | 1. Whisper typed line | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 18 | 600 | 1. Whisper typed line | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 19 | 633 | 1. Whisper typed line | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 20 | 667 | 1. Whisper typed line | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 21 | 700 | 1. Whisper typed line | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 22 | 733 | 1. Whisper typed line | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 23 | 767 | 1. Whisper typed line | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 24 | 800 | 1. Whisper typed line | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 25 | 833 | 1. Whisper typed line | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 26 | 867 | 1. Whisper typed line | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 27 | 900 | 1. Whisper typed line | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 28 | 933 | 1. Whisper typed line | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 29 | 967 | 1. Whisper typed line | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 30 | 1000 | 1. Whisper typed line | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 31 | 1033 | 1. Whisper typed line | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 32 | 1067 | 1. Whisper typed line | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 33 | 1100 | 1. Whisper typed line | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 34 | 1133 | 1. Whisper typed line | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 35 | 1167 | 1. Whisper typed line | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 36 | 1200 | 1. Whisper typed line | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 37 | 1233 | 1. Whisper typed line | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 38 | 1267 | 1. Whisper typed line | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 39 | 1300 | 1. Whisper typed line | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 40 | 1333 | 1. Whisper typed line | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 41 | 1367 | 1. Whisper typed line | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 42 | 1400 | 1. Whisper typed line | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 43 | 1433 | 1. Whisper typed line | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 44 | 1467 | 1. Whisper typed line | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 45 | 1500 | 1. Whisper typed line | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 46 | 1533 | 1. Whisper typed line | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 47 | 1567 | 1. Whisper typed line | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 48 | 1600 | 1. Whisper typed line | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 49 | 1633 | 1. Whisper typed line | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 50 | 1667 | 1. Whisper typed line | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 51 | 1700 | 1. Whisper typed line | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 52 | 1733 | 1. Whisper typed line | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 53 | 1767 | 1. Whisper typed line | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 54 | 1800 | 1. Whisper typed line | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 55 | 1833 | 1. Whisper typed line | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 56 | 1867 | 1. Whisper typed line | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 57 | 1900 | 1. Whisper typed line | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 58 | 1933 | 1. Whisper typed line | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 59 | 1967 | 1. Whisper typed line | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 60 | 2000 | 1. Whisper typed line | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 61 | 2033 | 1. Whisper typed line | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 62 | 2067 | 1. Whisper typed line | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 63 | 2100 | 1. Whisper typed line | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 64 | 2133 | 1. Whisper typed line | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 65 | 2167 | 1. Whisper typed line | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 66 | 2200 | 1. Whisper typed line | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 67 | 2233 | 1. Whisper typed line | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 68 | 2267 | 1. Whisper typed line | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 69 | 2300 | 1. Whisper typed line | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 70 | 2333 | 1. Whisper typed line | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 71 | 2367 | 1. Whisper typed line | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 72 | 2400 | 1. Whisper typed line | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 73 | 2433 | 1. Whisper typed line | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 74 | 2467 | 1. Whisper typed line | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 75 | 2500 | 1. Whisper typed line | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 76 | 2533 | 1. Whisper typed line | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 77 | 2567 | 1. Whisper typed line | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 78 | 2600 | 1. Whisper typed line | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 79 | 2633 | 1. Whisper typed line | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 80 | 2667 | 1. Whisper typed line | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 81 | 2700 | 1. Whisper typed line | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 82 | 2733 | 1. Whisper typed line | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 83 | 2767 | 1. Whisper typed line | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 84 | 2800 | 1. Whisper typed line | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 85 | 2833 | 1. Whisper typed line | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 86 | 2867 | 1. Whisper typed line | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 87 | 2900 | 1. Whisper typed line | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 88 | 2933 | 1. Whisper typed line | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 89 | 2967 | 1. Whisper typed line | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 90 | 3000 | 2. Real-world line + particle wave | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 91 | 3033 | 2. Real-world line + particle wave | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 92 | 3067 | 2. Real-world line + particle wave | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 93 | 3100 | 2. Real-world line + particle wave | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 94 | 3133 | 2. Real-world line + particle wave | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 95 | 3167 | 2. Real-world line + particle wave | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 96 | 3200 | 2. Real-world line + particle wave | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 97 | 3233 | 2. Real-world line + particle wave | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 98 | 3267 | 2. Real-world line + particle wave | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 99 | 3300 | 2. Real-world line + particle wave | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 100 | 3333 | 2. Real-world line + particle wave | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 101 | 3367 | 2. Real-world line + particle wave | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 102 | 3400 | 2. Real-world line + particle wave | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 103 | 3433 | 2. Real-world line + particle wave | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 104 | 3467 | 2. Real-world line + particle wave | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 105 | 3500 | 2. Real-world line + particle wave | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 106 | 3533 | 2. Real-world line + particle wave | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 107 | 3567 | 2. Real-world line + particle wave | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 108 | 3600 | 2. Real-world line + particle wave | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 109 | 3633 | 2. Real-world line + particle wave | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 110 | 3667 | 2. Real-world line + particle wave | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 111 | 3700 | 2. Real-world line + particle wave | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 112 | 3733 | 2. Real-world line + particle wave | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 113 | 3767 | 2. Real-world line + particle wave | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 114 | 3800 | 2. Real-world line + particle wave | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 115 | 3833 | 2. Real-world line + particle wave | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 116 | 3867 | 2. Real-world line + particle wave | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 117 | 3900 | 2. Real-world line + particle wave | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 118 | 3933 | 2. Real-world line + particle wave | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 119 | 3967 | 2. Real-world line + particle wave | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 120 | 4000 | 2. Real-world line + particle wave | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 121 | 4033 | 2. Real-world line + particle wave | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 122 | 4067 | 2. Real-world line + particle wave | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 123 | 4100 | 2. Real-world line + particle wave | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 124 | 4133 | 2. Real-world line + particle wave | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 125 | 4167 | 2. Real-world line + particle wave | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 126 | 4200 | 2. Real-world line + particle wave | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 127 | 4233 | 2. Real-world line + particle wave | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 128 | 4267 | 2. Real-world line + particle wave | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 129 | 4300 | 2. Real-world line + particle wave | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 130 | 4333 | 2. Real-world line + particle wave | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 131 | 4367 | 2. Real-world line + particle wave | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 132 | 4400 | 2. Real-world line + particle wave | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 133 | 4433 | 2. Real-world line + particle wave | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 134 | 4467 | 2. Real-world line + particle wave | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 135 | 4500 | 2. Real-world line + particle wave | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 136 | 4533 | 2. Real-world line + particle wave | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 137 | 4567 | 2. Real-world line + particle wave | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 138 | 4600 | 2. Real-world line + particle wave | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 139 | 4633 | 2. Real-world line + particle wave | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 140 | 4667 | 2. Real-world line + particle wave | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 141 | 4700 | 2. Real-world line + particle wave | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 142 | 4733 | 2. Real-world line + particle wave | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 143 | 4767 | 2. Real-world line + particle wave | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 144 | 4800 | 2. Real-world line + particle wave | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 145 | 4833 | 2. Real-world line + particle wave | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 146 | 4867 | 2. Real-world line + particle wave | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 147 | 4900 | 2. Real-world line + particle wave | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 148 | 4933 | 2. Real-world line + particle wave | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 149 | 4967 | 2. Real-world line + particle wave | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 150 | 5000 | 2. Real-world line + particle wave | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 151 | 5033 | 2. Real-world line + particle wave | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 152 | 5067 | 2. Real-world line + particle wave | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 153 | 5100 | 3. Letter scatter converge | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 154 | 5133 | 3. Letter scatter converge | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 155 | 5167 | 3. Letter scatter converge | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 156 | 5200 | 3. Letter scatter converge | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 157 | 5233 | 3. Letter scatter converge | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 158 | 5267 | 3. Letter scatter converge | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 159 | 5300 | 3. Letter scatter converge | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 160 | 5333 | 3. Letter scatter converge | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 161 | 5367 | 3. Letter scatter converge | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 162 | 5400 | 3. Letter scatter converge | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 163 | 5433 | 3. Letter scatter converge | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 164 | 5467 | 3. Letter scatter converge | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 165 | 5500 | 3. Letter scatter converge | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 166 | 5533 | 3. Letter scatter converge | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 167 | 5567 | 3. Letter scatter converge | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 168 | 5600 | 3. Letter scatter converge | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 169 | 5633 | 3. Letter scatter converge | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 170 | 5667 | 3. Letter scatter converge | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 171 | 5700 | 3. Letter scatter converge | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 172 | 5733 | 3. Letter scatter converge | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 173 | 5767 | 3. Letter scatter converge | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 174 | 5800 | 3. Letter scatter converge | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 175 | 5833 | 3. Letter scatter converge | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 176 | 5867 | 3. Letter scatter converge | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 177 | 5900 | 3. Letter scatter converge | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 178 | 5933 | 3. Letter scatter converge | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 179 | 5967 | 3. Letter scatter converge | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 180 | 6000 | 3. Letter scatter converge | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 181 | 6033 | 3. Letter scatter converge | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 182 | 6067 | 3. Letter scatter converge | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 183 | 6100 | 3. Letter scatter converge | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 184 | 6133 | 3. Letter scatter converge | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 185 | 6167 | 3. Letter scatter converge | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 186 | 6200 | 3. Letter scatter converge | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 187 | 6233 | 3. Letter scatter converge | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 188 | 6267 | 3. Letter scatter converge | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 189 | 6300 | 3. Letter scatter converge | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 190 | 6333 | 3. Letter scatter converge | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 191 | 6367 | 3. Letter scatter converge | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 192 | 6400 | 3. Letter scatter converge | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 193 | 6433 | 3. Letter scatter converge | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 194 | 6467 | 3. Letter scatter converge | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 195 | 6500 | 3. Letter scatter converge | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 196 | 6533 | 3. Letter scatter converge | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 197 | 6567 | 3. Letter scatter converge | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 198 | 6600 | 3. Letter scatter converge | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 199 | 6633 | 3. Letter scatter converge | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 200 | 6667 | 3. Letter scatter converge | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 201 | 6700 | 4. Giant fly-past + icon orbit | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 202 | 6733 | 4. Giant fly-past + icon orbit | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 203 | 6767 | 4. Giant fly-past + icon orbit | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 204 | 6800 | 4. Giant fly-past + icon orbit | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 205 | 6833 | 4. Giant fly-past + icon orbit | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 206 | 6867 | 4. Giant fly-past + icon orbit | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 207 | 6900 | 4. Giant fly-past + icon orbit | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 208 | 6933 | 4. Giant fly-past + icon orbit | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 209 | 6967 | 4. Giant fly-past + icon orbit | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 210 | 7000 | 4. Giant fly-past + icon orbit | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 211 | 7033 | 4. Giant fly-past + icon orbit | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 212 | 7067 | 4. Giant fly-past + icon orbit | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 213 | 7100 | 4. Giant fly-past + icon orbit | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 214 | 7133 | 4. Giant fly-past + icon orbit | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 215 | 7167 | 4. Giant fly-past + icon orbit | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 216 | 7200 | 4. Giant fly-past + icon orbit | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 217 | 7233 | 4. Giant fly-past + icon orbit | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 218 | 7267 | 4. Giant fly-past + icon orbit | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 219 | 7300 | 4. Giant fly-past + icon orbit | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 220 | 7333 | 4. Giant fly-past + icon orbit | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 221 | 7367 | 4. Giant fly-past + icon orbit | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 222 | 7400 | 4. Giant fly-past + icon orbit | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 223 | 7433 | 4. Giant fly-past + icon orbit | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 224 | 7467 | 4. Giant fly-past + icon orbit | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 225 | 7500 | 4. Giant fly-past + icon orbit | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 226 | 7533 | 4. Giant fly-past + icon orbit | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 227 | 7567 | 4. Giant fly-past + icon orbit | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 228 | 7600 | 4. Giant fly-past + icon orbit | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 229 | 7633 | 4. Giant fly-past + icon orbit | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 230 | 7667 | 4. Giant fly-past + icon orbit | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 231 | 7700 | 4. Giant fly-past + icon orbit | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 232 | 7733 | 4. Giant fly-past + icon orbit | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 233 | 7767 | 4. Giant fly-past + icon orbit | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 234 | 7800 | 4. Giant fly-past + icon orbit | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 235 | 7833 | 4. Giant fly-past + icon orbit | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 236 | 7867 | 4. Giant fly-past + icon orbit | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 237 | 7900 | 4. Giant fly-past + icon orbit | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 238 | 7933 | 4. Giant fly-past + icon orbit | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 239 | 7967 | 4. Giant fly-past + icon orbit | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 240 | 8000 | 4. Giant fly-past + icon orbit | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 241 | 8033 | 4. Giant fly-past + icon orbit | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 242 | 8067 | 4. Giant fly-past + icon orbit | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 243 | 8100 | 4. Giant fly-past + icon orbit | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 244 | 8133 | 4. Giant fly-past + icon orbit | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 245 | 8167 | 4. Giant fly-past + icon orbit | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 246 | 8200 | 4. Giant fly-past + icon orbit | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 247 | 8233 | 4. Giant fly-past + icon orbit | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 248 | 8267 | 4. Giant fly-past + icon orbit | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 249 | 8300 | 4. Giant fly-past + icon orbit | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 250 | 8333 | 4. Giant fly-past + icon orbit | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 251 | 8367 | 4. Giant fly-past + icon orbit | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 252 | 8400 | 4. Giant fly-past + icon orbit | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 253 | 8433 | 4. Giant fly-past + icon orbit | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 254 | 8467 | 4. Giant fly-past + icon orbit | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 255 | 8500 | 4. Giant fly-past + icon orbit | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 256 | 8533 | 4. Giant fly-past + icon orbit | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 257 | 8567 | 4. Giant fly-past + icon orbit | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 258 | 8600 | 4. Giant fly-past + icon orbit | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 259 | 8633 | 4. Giant fly-past + icon orbit | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 260 | 8667 | 4. Giant fly-past + icon orbit | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 261 | 8700 | 4. Giant fly-past + icon orbit | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 262 | 8733 | 4. Giant fly-past + icon orbit | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 263 | 8767 | 4. Giant fly-past + icon orbit | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 264 | 8800 | 4. Giant fly-past + icon orbit | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 265 | 8833 | 4. Giant fly-past + icon orbit | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 266 | 8867 | 4. Giant fly-past + icon orbit | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 267 | 8900 | 4. Giant fly-past + icon orbit | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 268 | 8933 | 4. Giant fly-past + icon orbit | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 269 | 8967 | 4. Giant fly-past + icon orbit | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 270 | 9000 | 4. Giant fly-past + icon orbit | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 271 | 9033 | 4. Giant fly-past + icon orbit | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 272 | 9067 | 4. Giant fly-past + icon orbit | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 273 | 9100 | 4. Giant fly-past + icon orbit | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 274 | 9133 | 4. Giant fly-past + icon orbit | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 275 | 9167 | 4. Giant fly-past + icon orbit | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 276 | 9200 | 4. Giant fly-past + icon orbit | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 277 | 9233 | 4. Giant fly-past + icon orbit | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 278 | 9267 | 4. Giant fly-past + icon orbit | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 279 | 9300 | 4. Giant fly-past + icon orbit | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 280 | 9333 | 4. Giant fly-past + icon orbit | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 281 | 9367 | 4. Giant fly-past + icon orbit | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 282 | 9400 | 4. Giant fly-past + icon orbit | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 283 | 9433 | 4. Giant fly-past + icon orbit | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 284 | 9467 | 4. Giant fly-past + icon orbit | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 285 | 9500 | 4. Giant fly-past + icon orbit | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 286 | 9533 | 4. Giant fly-past + icon orbit | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 287 | 9567 | 4. Giant fly-past + icon orbit | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 288 | 9600 | 4. Giant fly-past + icon orbit | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 289 | 9633 | 4. Giant fly-past + icon orbit | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 290 | 9667 | 4. Giant fly-past + icon orbit | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 291 | 9700 | 4. Giant fly-past + icon orbit | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 292 | 9733 | 4. Giant fly-past + icon orbit | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 293 | 9767 | 4. Giant fly-past + icon orbit | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 294 | 9800 | 4. Giant fly-past + icon orbit | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 295 | 9833 | 4. Giant fly-past + icon orbit | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 296 | 9867 | 4. Giant fly-past + icon orbit | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 297 | 9900 | 4. Giant fly-past + icon orbit | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 298 | 9933 | 4. Giant fly-past + icon orbit | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 299 | 9967 | 4. Giant fly-past + icon orbit | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 300 | 10000 | 4. Giant fly-past + icon orbit | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 301 | 10033 | 4. Giant fly-past + icon orbit | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 302 | 10067 | 4. Giant fly-past + icon orbit | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 303 | 10100 | 4. Giant fly-past + icon orbit | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 304 | 10133 | 4. Giant fly-past + icon orbit | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 305 | 10167 | 4. Giant fly-past + icon orbit | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 306 | 10200 | 4. Giant fly-past + icon orbit | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 307 | 10233 | 4. Giant fly-past + icon orbit | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 308 | 10267 | 4. Giant fly-past + icon orbit | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 309 | 10300 | 4. Giant fly-past + icon orbit | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 310 | 10333 | 4. Giant fly-past + icon orbit | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 311 | 10367 | 4. Giant fly-past + icon orbit | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 312 | 10400 | 4. Giant fly-past + icon orbit | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 313 | 10433 | 4. Giant fly-past + icon orbit | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 314 | 10467 | 4. Giant fly-past + icon orbit | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 315 | 10500 | 4. Giant fly-past + icon orbit | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 316 | 10533 | 4. Giant fly-past + icon orbit | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 317 | 10567 | 4. Giant fly-past + icon orbit | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 318 | 10600 | 4. Giant fly-past + icon orbit | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 319 | 10633 | 4. Giant fly-past + icon orbit | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 320 | 10667 | 4. Giant fly-past + icon orbit | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 321 | 10700 | 4. Giant fly-past + icon orbit | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 322 | 10733 | 4. Giant fly-past + icon orbit | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 323 | 10767 | 4. Giant fly-past + icon orbit | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 324 | 10800 | 4. Giant fly-past + icon orbit | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 325 | 10833 | 4. Giant fly-past + icon orbit | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 326 | 10867 | 4. Giant fly-past + icon orbit | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 327 | 10900 | 4. Giant fly-past + icon orbit | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 328 | 10933 | 4. Giant fly-past + icon orbit | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 329 | 10967 | 4. Giant fly-past + icon orbit | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 330 | 11000 | 4. Giant fly-past + icon orbit | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 331 | 11033 | 4. Giant fly-past + icon orbit | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 332 | 11067 | 4. Giant fly-past + icon orbit | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 333 | 11100 | 4. Giant fly-past + icon orbit | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 334 | 11133 | 4. Giant fly-past + icon orbit | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 335 | 11167 | 4. Giant fly-past + icon orbit | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 336 | 11200 | 4. Giant fly-past + icon orbit | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 337 | 11233 | 4. Giant fly-past + icon orbit | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 338 | 11267 | 4. Giant fly-past + icon orbit | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 339 | 11300 | 4. Giant fly-past + icon orbit | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 340 | 11333 | 4. Giant fly-past + icon orbit | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 341 | 11367 | 4. Giant fly-past + icon orbit | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 342 | 11400 | 4. Giant fly-past + icon orbit | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 343 | 11433 | 4. Giant fly-past + icon orbit | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 344 | 11467 | 4. Giant fly-past + icon orbit | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 345 | 11500 | 4. Giant fly-past + icon orbit | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 346 | 11533 | 4. Giant fly-past + icon orbit | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 347 | 11567 | 4. Giant fly-past + icon orbit | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 348 | 11600 | 4. Giant fly-past + icon orbit | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 349 | 11633 | 4. Giant fly-past + icon orbit | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 350 | 11667 | 4. Giant fly-past + icon orbit | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 351 | 11700 | 4. Giant fly-past + icon orbit | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 352 | 11733 | 4. Giant fly-past + icon orbit | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 353 | 11767 | 4. Giant fly-past + icon orbit | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 354 | 11800 | 4. Giant fly-past + icon orbit | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 355 | 11833 | 4. Giant fly-past + icon orbit | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 356 | 11867 | 4. Giant fly-past + icon orbit | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 357 | 11900 | 4. Giant fly-past + icon orbit | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 358 | 11933 | 4. Giant fly-past + icon orbit | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 359 | 11967 | 4. Giant fly-past + icon orbit | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 360 | 12000 | 4. Giant fly-past + icon orbit | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 361 | 12033 | 4. Giant fly-past + icon orbit | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 362 | 12067 | 4. Giant fly-past + icon orbit | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 363 | 12100 | 4. Giant fly-past + icon orbit | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 364 | 12133 | 4. Giant fly-past + icon orbit | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 365 | 12167 | 4. Giant fly-past + icon orbit | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 366 | 12200 | 4. Giant fly-past + icon orbit | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 367 | 12233 | 4. Giant fly-past + icon orbit | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 368 | 12267 | 4. Giant fly-past + icon orbit | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 369 | 12300 | 4. Giant fly-past + icon orbit | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 370 | 12333 | 4. Giant fly-past + icon orbit | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 371 | 12367 | 4. Giant fly-past + icon orbit | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 372 | 12400 | 4. Giant fly-past + icon orbit | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 373 | 12433 | 4. Giant fly-past + icon orbit | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 374 | 12467 | 4. Giant fly-past + icon orbit | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 375 | 12500 | 4. Giant fly-past + icon orbit | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 376 | 12533 | 4. Giant fly-past + icon orbit | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 377 | 12567 | 4. Giant fly-past + icon orbit | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 378 | 12600 | 4. Giant fly-past + icon orbit | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 379 | 12633 | 4. Giant fly-past + icon orbit | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 380 | 12667 | 4. Giant fly-past + icon orbit | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 381 | 12700 | 4. Giant fly-past + icon orbit | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 382 | 12733 | 4. Giant fly-past + icon orbit | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 383 | 12767 | 4. Giant fly-past + icon orbit | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 384 | 12800 | 5. Light world dashboard rise | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 385 | 12833 | 5. Light world dashboard rise | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 386 | 12867 | 5. Light world dashboard rise | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 387 | 12900 | 5. Light world dashboard rise | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 388 | 12933 | 5. Light world dashboard rise | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 389 | 12967 | 5. Light world dashboard rise | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 390 | 13000 | 5. Light world dashboard rise | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 391 | 13033 | 5. Light world dashboard rise | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 392 | 13067 | 5. Light world dashboard rise | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 393 | 13100 | 5. Light world dashboard rise | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 394 | 13133 | 5. Light world dashboard rise | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 395 | 13167 | 5. Light world dashboard rise | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 396 | 13200 | 5. Light world dashboard rise | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 397 | 13233 | 5. Light world dashboard rise | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 398 | 13267 | 5. Light world dashboard rise | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 399 | 13300 | 5. Light world dashboard rise | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 400 | 13333 | 5. Light world dashboard rise | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 401 | 13367 | 5. Light world dashboard rise | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 402 | 13400 | 5. Light world dashboard rise | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 403 | 13433 | 5. Light world dashboard rise | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 404 | 13467 | 5. Light world dashboard rise | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 405 | 13500 | 5. Light world dashboard rise | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 406 | 13533 | 5. Light world dashboard rise | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 407 | 13567 | 5. Light world dashboard rise | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 408 | 13600 | 5. Light world dashboard rise | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 409 | 13633 | 5. Light world dashboard rise | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 410 | 13667 | 5. Light world dashboard rise | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 411 | 13700 | 5. Light world dashboard rise | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 412 | 13733 | 5. Light world dashboard rise | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 413 | 13767 | 5. Light world dashboard rise | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 414 | 13800 | 5. Light world dashboard rise | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 415 | 13833 | 5. Light world dashboard rise | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 416 | 13867 | 5. Light world dashboard rise | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 417 | 13900 | 5. Light world dashboard rise | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 418 | 13933 | 5. Light world dashboard rise | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 419 | 13967 | 5. Light world dashboard rise | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 420 | 14000 | 5. Light world dashboard rise | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 421 | 14033 | 5. Light world dashboard rise | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 422 | 14067 | 5. Light world dashboard rise | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 423 | 14100 | 5. Light world dashboard rise | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 424 | 14133 | 5. Light world dashboard rise | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 425 | 14167 | 5. Light world dashboard rise | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 426 | 14200 | 5. Light world dashboard rise | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 427 | 14233 | 5. Light world dashboard rise | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 428 | 14267 | 5. Light world dashboard rise | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 429 | 14300 | 5. Light world dashboard rise | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 430 | 14333 | 5. Light world dashboard rise | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 431 | 14367 | 5. Light world dashboard rise | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 432 | 14400 | 5. Light world dashboard rise | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 433 | 14433 | 5. Light world dashboard rise | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 434 | 14467 | 5. Light world dashboard rise | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 435 | 14500 | 5. Light world dashboard rise | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 436 | 14533 | 5. Light world dashboard rise | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 437 | 14567 | 5. Light world dashboard rise | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 438 | 14600 | 5. Light world dashboard rise | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 439 | 14633 | 5. Light world dashboard rise | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 440 | 14667 | 5. Light world dashboard rise | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 441 | 14700 | 5. Light world dashboard rise | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 442 | 14733 | 5. Light world dashboard rise | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 443 | 14767 | 5. Light world dashboard rise | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 444 | 14800 | 5. Light world dashboard rise | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 445 | 14833 | 5. Light world dashboard rise | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 446 | 14867 | 5. Light world dashboard rise | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 447 | 14900 | 5. Light world dashboard rise | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 448 | 14933 | 5. Light world dashboard rise | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 449 | 14967 | 5. Light world dashboard rise | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 450 | 15000 | 5. Light world dashboard rise | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 451 | 15033 | 5. Light world dashboard rise | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 452 | 15067 | 5. Light world dashboard rise | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 453 | 15100 | 5. Light world dashboard rise | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 454 | 15133 | 5. Light world dashboard rise | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 455 | 15167 | 5. Light world dashboard rise | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 456 | 15200 | 6. Dashboard tour | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 457 | 15233 | 6. Dashboard tour | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 458 | 15267 | 6. Dashboard tour | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 459 | 15300 | 6. Dashboard tour | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 460 | 15333 | 6. Dashboard tour | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 461 | 15367 | 6. Dashboard tour | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 462 | 15400 | 6. Dashboard tour | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 463 | 15433 | 6. Dashboard tour | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 464 | 15467 | 6. Dashboard tour | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 465 | 15500 | 6. Dashboard tour | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 466 | 15533 | 6. Dashboard tour | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 467 | 15567 | 6. Dashboard tour | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 468 | 15600 | 6. Dashboard tour | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 469 | 15633 | 6. Dashboard tour | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 470 | 15667 | 6. Dashboard tour | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 471 | 15700 | 6. Dashboard tour | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 472 | 15733 | 6. Dashboard tour | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 473 | 15767 | 6. Dashboard tour | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 474 | 15800 | 6. Dashboard tour | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 475 | 15833 | 6. Dashboard tour | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 476 | 15867 | 6. Dashboard tour | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 477 | 15900 | 6. Dashboard tour | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 478 | 15933 | 6. Dashboard tour | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 479 | 15967 | 6. Dashboard tour | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 480 | 16000 | 6. Dashboard tour | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 481 | 16033 | 6. Dashboard tour | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 482 | 16067 | 6. Dashboard tour | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 483 | 16100 | 6. Dashboard tour | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 484 | 16133 | 6. Dashboard tour | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 485 | 16167 | 6. Dashboard tour | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 486 | 16200 | 6. Dashboard tour | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 487 | 16233 | 6. Dashboard tour | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 488 | 16267 | 6. Dashboard tour | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 489 | 16300 | 6. Dashboard tour | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 490 | 16333 | 6. Dashboard tour | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 491 | 16367 | 6. Dashboard tour | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 492 | 16400 | 6. Dashboard tour | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 493 | 16433 | 6. Dashboard tour | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 494 | 16467 | 6. Dashboard tour | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 495 | 16500 | 6. Dashboard tour | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 496 | 16533 | 6. Dashboard tour | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 497 | 16567 | 6. Dashboard tour | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 498 | 16600 | 6. Dashboard tour | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 499 | 16633 | 6. Dashboard tour | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 500 | 16667 | 6. Dashboard tour | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 501 | 16700 | 6. Dashboard tour | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 502 | 16733 | 6. Dashboard tour | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 503 | 16767 | 6. Dashboard tour | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 504 | 16800 | 6. Dashboard tour | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 505 | 16833 | 6. Dashboard tour | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 506 | 16867 | 6. Dashboard tour | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 507 | 16900 | 6. Dashboard tour | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 508 | 16933 | 6. Dashboard tour | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 509 | 16967 | 6. Dashboard tour | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 510 | 17000 | 6. Dashboard tour | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 511 | 17033 | 6. Dashboard tour | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 512 | 17067 | 6. Dashboard tour | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 513 | 17100 | 6. Dashboard tour | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 514 | 17133 | 6. Dashboard tour | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 515 | 17167 | 6. Dashboard tour | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 516 | 17200 | 6. Dashboard tour | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 517 | 17233 | 6. Dashboard tour | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 518 | 17267 | 6. Dashboard tour | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 519 | 17300 | 6. Dashboard tour | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 520 | 17333 | 6. Dashboard tour | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 521 | 17367 | 6. Dashboard tour | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 522 | 17400 | 6. Dashboard tour | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 523 | 17433 | 6. Dashboard tour | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 524 | 17467 | 6. Dashboard tour | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 525 | 17500 | 6. Dashboard tour | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 526 | 17533 | 6. Dashboard tour | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 527 | 17567 | 6. Dashboard tour | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 528 | 17600 | 6. Dashboard tour | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 529 | 17633 | 6. Dashboard tour | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 530 | 17667 | 6. Dashboard tour | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 531 | 17700 | 6. Dashboard tour | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 532 | 17733 | 6. Dashboard tour | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 533 | 17767 | 6. Dashboard tour | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 534 | 17800 | 6. Dashboard tour | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 535 | 17833 | 6. Dashboard tour | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 536 | 17867 | 6. Dashboard tour | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 537 | 17900 | 6. Dashboard tour | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 538 | 17933 | 6. Dashboard tour | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 539 | 17967 | 6. Dashboard tour | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 540 | 18000 | 6. Dashboard tour | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 541 | 18033 | 6. Dashboard tour | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 542 | 18067 | 6. Dashboard tour | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 543 | 18100 | 6. Dashboard tour | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 544 | 18133 | 6. Dashboard tour | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 545 | 18167 | 6. Dashboard tour | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 546 | 18200 | 6. Dashboard tour | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 547 | 18233 | 6. Dashboard tour | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 548 | 18267 | 6. Dashboard tour | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 549 | 18300 | 6. Dashboard tour | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 550 | 18333 | 6. Dashboard tour | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 551 | 18367 | 6. Dashboard tour | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 552 | 18400 | 6. Dashboard tour | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 553 | 18433 | 6. Dashboard tour | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 554 | 18467 | 6. Dashboard tour | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 555 | 18500 | 6. Dashboard tour | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 556 | 18533 | 6. Dashboard tour | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 557 | 18567 | 6. Dashboard tour | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 558 | 18600 | 6. Dashboard tour | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 559 | 18633 | 6. Dashboard tour | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 560 | 18667 | 6. Dashboard tour | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 561 | 18700 | 6. Dashboard tour | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 562 | 18733 | 6. Dashboard tour | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 563 | 18767 | 6. Dashboard tour | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 564 | 18800 | 6. Dashboard tour | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 565 | 18833 | 6. Dashboard tour | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 566 | 18867 | 6. Dashboard tour | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 567 | 18900 | 6. Dashboard tour | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 568 | 18933 | 6. Dashboard tour | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 569 | 18967 | 6. Dashboard tour | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 570 | 19000 | 6. Dashboard tour | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 571 | 19033 | 6. Dashboard tour | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 572 | 19067 | 6. Dashboard tour | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 573 | 19100 | 6. Dashboard tour | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 574 | 19133 | 6. Dashboard tour | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 575 | 19167 | 6. Dashboard tour | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 576 | 19200 | 6. Dashboard tour | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 577 | 19233 | 6. Dashboard tour | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 578 | 19267 | 6. Dashboard tour | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 579 | 19300 | 6. Dashboard tour | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 580 | 19333 | 6. Dashboard tour | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 581 | 19367 | 6. Dashboard tour | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 582 | 19400 | 6. Dashboard tour | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 583 | 19433 | 6. Dashboard tour | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 584 | 19467 | 6. Dashboard tour | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 585 | 19500 | 6. Dashboard tour | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 586 | 19533 | 6. Dashboard tour | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 587 | 19567 | 6. Dashboard tour | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 588 | 19600 | 6. Dashboard tour | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 589 | 19633 | 6. Dashboard tour | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 590 | 19667 | 6. Dashboard tour | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 591 | 19700 | 6. Dashboard tour | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 592 | 19733 | 6. Dashboard tour | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 593 | 19767 | 6. Dashboard tour | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 594 | 19800 | 6. Dashboard tour | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 595 | 19833 | 6. Dashboard tour | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 596 | 19867 | 6. Dashboard tour | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 597 | 19900 | 6. Dashboard tour | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 598 | 19933 | 6. Dashboard tour | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 599 | 19967 | 6. Dashboard tour | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 600 | 20000 | 6. Dashboard tour | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 601 | 20033 | 6. Dashboard tour | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 602 | 20067 | 6. Dashboard tour | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 603 | 20100 | 6. Dashboard tour | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 604 | 20133 | 6. Dashboard tour | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 605 | 20167 | 6. Dashboard tour | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 606 | 20200 | 6. Dashboard tour | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 607 | 20233 | 6. Dashboard tour | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 608 | 20267 | 6. Dashboard tour | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 609 | 20300 | 6. Dashboard tour | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 610 | 20333 | 6. Dashboard tour | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 611 | 20367 | 6. Dashboard tour | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 612 | 20400 | 6. Dashboard tour | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 613 | 20433 | 6. Dashboard tour | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 614 | 20467 | 6. Dashboard tour | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 615 | 20500 | 6. Dashboard tour | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 616 | 20533 | 6. Dashboard tour | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 617 | 20567 | 6. Dashboard tour | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 618 | 20600 | 6. Dashboard tour | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 619 | 20633 | 6. Dashboard tour | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 620 | 20667 | 6. Dashboard tour | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 621 | 20700 | 6. Dashboard tour | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 622 | 20733 | 6. Dashboard tour | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 623 | 20767 | 6. Dashboard tour | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 624 | 20800 | 6. Dashboard tour | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 625 | 20833 | 6. Dashboard tour | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 626 | 20867 | 6. Dashboard tour | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 627 | 20900 | 6. Dashboard tour | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 628 | 20933 | 6. Dashboard tour | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 629 | 20967 | 6. Dashboard tour | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 630 | 21000 | 6. Dashboard tour | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 631 | 21033 | 6. Dashboard tour | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 632 | 21067 | 6. Dashboard tour | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 633 | 21100 | 6. Dashboard tour | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 634 | 21133 | 6. Dashboard tour | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 635 | 21167 | 6. Dashboard tour | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 636 | 21200 | 6. Dashboard tour | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 637 | 21233 | 6. Dashboard tour | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 638 | 21267 | 6. Dashboard tour | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 639 | 21300 | 6. Dashboard tour | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 640 | 21333 | 6. Dashboard tour | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 641 | 21367 | 6. Dashboard tour | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 642 | 21400 | 6. Dashboard tour | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 643 | 21433 | 6. Dashboard tour | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 644 | 21467 | 6. Dashboard tour | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 645 | 21500 | 6. Dashboard tour | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 646 | 21533 | 6. Dashboard tour | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 647 | 21567 | 6. Dashboard tour | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 648 | 21600 | 6. Dashboard tour | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 649 | 21633 | 6. Dashboard tour | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 650 | 21667 | 6. Dashboard tour | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 651 | 21700 | 6. Dashboard tour | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 652 | 21733 | 6. Dashboard tour | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 653 | 21767 | 6. Dashboard tour | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 654 | 21800 | 6. Dashboard tour | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 655 | 21833 | 6. Dashboard tour | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 656 | 21867 | 6. Dashboard tour | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 657 | 21900 | 6. Dashboard tour | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 658 | 21933 | 6. Dashboard tour | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 659 | 21967 | 6. Dashboard tour | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 660 | 22000 | 6. Dashboard tour | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 661 | 22033 | 6. Dashboard tour | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 662 | 22067 | 6. Dashboard tour | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 663 | 22100 | 6. Dashboard tour | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 664 | 22133 | 6. Dashboard tour | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 665 | 22167 | 6. Dashboard tour | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 666 | 22200 | 6. Dashboard tour | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 667 | 22233 | 6. Dashboard tour | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 668 | 22267 | 6. Dashboard tour | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 669 | 22300 | 6. Dashboard tour | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 670 | 22333 | 6. Dashboard tour | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 671 | 22367 | 6. Dashboard tour | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 672 | 22400 | 6. Dashboard tour | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 673 | 22433 | 6. Dashboard tour | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 674 | 22467 | 6. Dashboard tour | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 675 | 22500 | 6. Dashboard tour | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 676 | 22533 | 6. Dashboard tour | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 677 | 22567 | 6. Dashboard tour | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 678 | 22600 | 6. Dashboard tour | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 679 | 22633 | 6. Dashboard tour | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 680 | 22667 | 6. Dashboard tour | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 681 | 22700 | 6. Dashboard tour | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 682 | 22733 | 6. Dashboard tour | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 683 | 22767 | 6. Dashboard tour | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 684 | 22800 | 6. Dashboard tour | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 685 | 22833 | 6. Dashboard tour | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 686 | 22867 | 6. Dashboard tour | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 687 | 22900 | 6. Dashboard tour | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 688 | 22933 | 6. Dashboard tour | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 689 | 22967 | 6. Dashboard tour | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 690 | 23000 | 6. Dashboard tour | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 691 | 23033 | 6. Dashboard tour | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 692 | 23067 | 6. Dashboard tour | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 693 | 23100 | 6. Dashboard tour | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 694 | 23133 | 6. Dashboard tour | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 695 | 23167 | 6. Dashboard tour | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 696 | 23200 | 6. Dashboard tour | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 697 | 23233 | 6. Dashboard tour | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 698 | 23267 | 6. Dashboard tour | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 699 | 23300 | 6. Dashboard tour | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 700 | 23333 | 6. Dashboard tour | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 701 | 23367 | 6. Dashboard tour | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 702 | 23400 | 6. Dashboard tour | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 703 | 23433 | 6. Dashboard tour | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 704 | 23467 | 6. Dashboard tour | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 705 | 23500 | 6. Dashboard tour | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 706 | 23533 | 6. Dashboard tour | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 707 | 23567 | 6. Dashboard tour | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 708 | 23600 | 6. Dashboard tour | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 709 | 23633 | 6. Dashboard tour | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 710 | 23667 | 6. Dashboard tour | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 711 | 23700 | 6. Dashboard tour | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 712 | 23733 | 6. Dashboard tour | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 713 | 23767 | 6. Dashboard tour | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 714 | 23800 | 6. Dashboard tour | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 715 | 23833 | 6. Dashboard tour | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 716 | 23867 | 6. Dashboard tour | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 717 | 23900 | 6. Dashboard tour | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 718 | 23933 | 6. Dashboard tour | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 719 | 23967 | 6. Dashboard tour | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 720 | 24000 | 6. Dashboard tour | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 721 | 24033 | 6. Dashboard tour | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 722 | 24067 | 6. Dashboard tour | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 723 | 24100 | 6. Dashboard tour | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 724 | 24133 | 6. Dashboard tour | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 725 | 24167 | 6. Dashboard tour | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 726 | 24200 | 6. Dashboard tour | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 727 | 24233 | 6. Dashboard tour | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 728 | 24267 | 6. Dashboard tour | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 729 | 24300 | 6. Dashboard tour | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 730 | 24333 | 6. Dashboard tour | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 731 | 24367 | 6. Dashboard tour | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 732 | 24400 | 6. Dashboard tour | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 733 | 24433 | 6. Dashboard tour | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 734 | 24467 | 6. Dashboard tour | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 735 | 24500 | 6. Dashboard tour | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 736 | 24533 | 6. Dashboard tour | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 737 | 24567 | 6. Dashboard tour | exit/overlap | 100% | exit fast + overlap | giant chapter word + sparkle motif |
| 738 | 24600 | 7. Stat strip + panel fan | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 739 | 24633 | 7. Stat strip + panel fan | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 740 | 24667 | 7. Stat strip + panel fan | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 741 | 24700 | 7. Stat strip + panel fan | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 742 | 24733 | 7. Stat strip + panel fan | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 743 | 24767 | 7. Stat strip + panel fan | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 744 | 24800 | 7. Stat strip + panel fan | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 745 | 24833 | 7. Stat strip + panel fan | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 746 | 24867 | 7. Stat strip + panel fan | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 747 | 24900 | 7. Stat strip + panel fan | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 748 | 24933 | 7. Stat strip + panel fan | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 749 | 24967 | 7. Stat strip + panel fan | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 750 | 25000 | 7. Stat strip + panel fan | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 751 | 25033 | 7. Stat strip + panel fan | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 752 | 25067 | 7. Stat strip + panel fan | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 753 | 25100 | 7. Stat strip + panel fan | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 754 | 25133 | 7. Stat strip + panel fan | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 755 | 25167 | 7. Stat strip + panel fan | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 756 | 25200 | 7. Stat strip + panel fan | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 757 | 25233 | 7. Stat strip + panel fan | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 758 | 25267 | 7. Stat strip + panel fan | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 759 | 25300 | 7. Stat strip + panel fan | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 760 | 25333 | 7. Stat strip + panel fan | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 761 | 25367 | 7. Stat strip + panel fan | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 762 | 25400 | 7. Stat strip + panel fan | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 763 | 25433 | 7. Stat strip + panel fan | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 764 | 25467 | 7. Stat strip + panel fan | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 765 | 25500 | 7. Stat strip + panel fan | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 766 | 25533 | 7. Stat strip + panel fan | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 767 | 25567 | 7. Stat strip + panel fan | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 768 | 25600 | 7. Stat strip + panel fan | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 769 | 25633 | 7. Stat strip + panel fan | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 770 | 25667 | 7. Stat strip + panel fan | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 771 | 25700 | 7. Stat strip + panel fan | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 772 | 25733 | 7. Stat strip + panel fan | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 773 | 25767 | 7. Stat strip + panel fan | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 774 | 25800 | 7. Stat strip + panel fan | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 775 | 25833 | 7. Stat strip + panel fan | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 776 | 25867 | 7. Stat strip + panel fan | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 777 | 25900 | 7. Stat strip + panel fan | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 778 | 25933 | 7. Stat strip + panel fan | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 779 | 25967 | 7. Stat strip + panel fan | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 780 | 26000 | 7. Stat strip + panel fan | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 781 | 26033 | 7. Stat strip + panel fan | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 782 | 26067 | 7. Stat strip + panel fan | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 783 | 26100 | 7. Stat strip + panel fan | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 784 | 26133 | 7. Stat strip + panel fan | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 785 | 26167 | 7. Stat strip + panel fan | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 786 | 26200 | 7. Stat strip + panel fan | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 787 | 26233 | 7. Stat strip + panel fan | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 788 | 26267 | 7. Stat strip + panel fan | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 789 | 26300 | 7. Stat strip + panel fan | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 790 | 26333 | 7. Stat strip + panel fan | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 791 | 26367 | 7. Stat strip + panel fan | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 792 | 26400 | 7. Stat strip + panel fan | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 793 | 26433 | 7. Stat strip + panel fan | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 794 | 26467 | 7. Stat strip + panel fan | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 795 | 26500 | 7. Stat strip + panel fan | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 796 | 26533 | 7. Stat strip + panel fan | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 797 | 26567 | 7. Stat strip + panel fan | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 798 | 26600 | 7. Stat strip + panel fan | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 799 | 26633 | 7. Stat strip + panel fan | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 800 | 26667 | 7. Stat strip + panel fan | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 801 | 26700 | 7. Stat strip + panel fan | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 802 | 26733 | 7. Stat strip + panel fan | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 803 | 26767 | 7. Stat strip + panel fan | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 804 | 26800 | 7. Stat strip + panel fan | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 805 | 26833 | 7. Stat strip + panel fan | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 806 | 26867 | 7. Stat strip + panel fan | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 807 | 26900 | 7. Stat strip + panel fan | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 808 | 26933 | 7. Stat strip + panel fan | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 809 | 26967 | 7. Stat strip + panel fan | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 810 | 27000 | 7. Stat strip + panel fan | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 811 | 27033 | 7. Stat strip + panel fan | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 812 | 27067 | 7. Stat strip + panel fan | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 813 | 27100 | 7. Stat strip + panel fan | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 814 | 27133 | 7. Stat strip + panel fan | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 815 | 27167 | 7. Stat strip + panel fan | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 816 | 27200 | 7. Stat strip + panel fan | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 817 | 27233 | 7. Stat strip + panel fan | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 818 | 27267 | 7. Stat strip + panel fan | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 819 | 27300 | 7. Stat strip + panel fan | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 820 | 27333 | 7. Stat strip + panel fan | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 821 | 27367 | 7. Stat strip + panel fan | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 822 | 27400 | 7. Stat strip + panel fan | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 823 | 27433 | 7. Stat strip + panel fan | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 824 | 27467 | 7. Stat strip + panel fan | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 825 | 27500 | 7. Stat strip + panel fan | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 826 | 27533 | 7. Stat strip + panel fan | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 827 | 27567 | 7. Stat strip + panel fan | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 828 | 27600 | 7. Stat strip + panel fan | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 829 | 27633 | 7. Stat strip + panel fan | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 830 | 27667 | 7. Stat strip + panel fan | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 831 | 27700 | 7. Stat strip + panel fan | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 832 | 27733 | 7. Stat strip + panel fan | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 833 | 27767 | 7. Stat strip + panel fan | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 834 | 27800 | 7. Stat strip + panel fan | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 835 | 27833 | 7. Stat strip + panel fan | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 836 | 27867 | 7. Stat strip + panel fan | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 837 | 27900 | 7. Stat strip + panel fan | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 838 | 27933 | 7. Stat strip + panel fan | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 839 | 27967 | 7. Stat strip + panel fan | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 840 | 28000 | 7. Stat strip + panel fan | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 841 | 28033 | 7. Stat strip + panel fan | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 842 | 28067 | 7. Stat strip + panel fan | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 843 | 28100 | 7. Stat strip + panel fan | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 844 | 28133 | 7. Stat strip + panel fan | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 845 | 28167 | 7. Stat strip + panel fan | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 846 | 28200 | 7. Stat strip + panel fan | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 847 | 28233 | 7. Stat strip + panel fan | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 848 | 28267 | 7. Stat strip + panel fan | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 849 | 28300 | 7. Stat strip + panel fan | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 850 | 28333 | 7. Stat strip + panel fan | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 851 | 28367 | 7. Stat strip + panel fan | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 852 | 28400 | 7. Stat strip + panel fan | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 853 | 28433 | 7. Stat strip + panel fan | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 854 | 28467 | 7. Stat strip + panel fan | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 855 | 28500 | 7. Stat strip + panel fan | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 856 | 28533 | 7. Stat strip + panel fan | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 857 | 28567 | 7. Stat strip + panel fan | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 858 | 28600 | 7. Stat strip + panel fan | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 859 | 28633 | 7. Stat strip + panel fan | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 860 | 28667 | 7. Stat strip + panel fan | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 861 | 28700 | 7. Stat strip + panel fan | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 862 | 28733 | 7. Stat strip + panel fan | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 863 | 28767 | 7. Stat strip + panel fan | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 864 | 28800 | 7. Stat strip + panel fan | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 865 | 28833 | 7. Stat strip + panel fan | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 866 | 28867 | 7. Stat strip + panel fan | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 867 | 28900 | 7. Stat strip + panel fan | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 868 | 28933 | 7. Stat strip + panel fan | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 869 | 28967 | 7. Stat strip + panel fan | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 870 | 29000 | 7. Stat strip + panel fan | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 871 | 29033 | 7. Stat strip + panel fan | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 872 | 29067 | 7. Stat strip + panel fan | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 873 | 29100 | 7. Stat strip + panel fan | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 874 | 29133 | 7. Stat strip + panel fan | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 875 | 29167 | 7. Stat strip + panel fan | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 876 | 29200 | 7. Stat strip + panel fan | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 877 | 29233 | 7. Stat strip + panel fan | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 878 | 29267 | 7. Stat strip + panel fan | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 879 | 29300 | 7. Stat strip + panel fan | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 880 | 29333 | 7. Stat strip + panel fan | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 881 | 29367 | 7. Stat strip + panel fan | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 882 | 29400 | 7. Stat strip + panel fan | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 883 | 29433 | 7. Stat strip + panel fan | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 884 | 29467 | 7. Stat strip + panel fan | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 885 | 29500 | 7. Stat strip + panel fan | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 886 | 29533 | 7. Stat strip + panel fan | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 887 | 29567 | 7. Stat strip + panel fan | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 888 | 29600 | 7. Stat strip + panel fan | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 889 | 29633 | 7. Stat strip + panel fan | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 890 | 29667 | 7. Stat strip + panel fan | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 891 | 29700 | 7. Stat strip + panel fan | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 892 | 29733 | 7. Stat strip + panel fan | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 893 | 29767 | 7. Stat strip + panel fan | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 894 | 29800 | 7. Stat strip + panel fan | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 895 | 29833 | 7. Stat strip + panel fan | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 896 | 29867 | 7. Stat strip + panel fan | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 897 | 29900 | 7. Stat strip + panel fan | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 898 | 29933 | 7. Stat strip + panel fan | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 899 | 29967 | 7. Stat strip + panel fan | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 900 | 30000 | 7. Stat strip + panel fan | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 901 | 30033 | 7. Stat strip + panel fan | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 902 | 30067 | 7. Stat strip + panel fan | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 903 | 30100 | 7. Stat strip + panel fan | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 904 | 30133 | 7. Stat strip + panel fan | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 905 | 30167 | 7. Stat strip + panel fan | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 906 | 30200 | 8. Dark map + red alert | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 907 | 30233 | 8. Dark map + red alert | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 908 | 30267 | 8. Dark map + red alert | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 909 | 30300 | 8. Dark map + red alert | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 910 | 30333 | 8. Dark map + red alert | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 911 | 30367 | 8. Dark map + red alert | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 912 | 30400 | 8. Dark map + red alert | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 913 | 30433 | 8. Dark map + red alert | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 914 | 30467 | 8. Dark map + red alert | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 915 | 30500 | 8. Dark map + red alert | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 916 | 30533 | 8. Dark map + red alert | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 917 | 30567 | 8. Dark map + red alert | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 918 | 30600 | 8. Dark map + red alert | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 919 | 30633 | 8. Dark map + red alert | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 920 | 30667 | 8. Dark map + red alert | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 921 | 30700 | 8. Dark map + red alert | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 922 | 30733 | 8. Dark map + red alert | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 923 | 30767 | 8. Dark map + red alert | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 924 | 30800 | 8. Dark map + red alert | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 925 | 30833 | 8. Dark map + red alert | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 926 | 30867 | 8. Dark map + red alert | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 927 | 30900 | 8. Dark map + red alert | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 928 | 30933 | 8. Dark map + red alert | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 929 | 30967 | 8. Dark map + red alert | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 930 | 31000 | 8. Dark map + red alert | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 931 | 31033 | 8. Dark map + red alert | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 932 | 31067 | 8. Dark map + red alert | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 933 | 31100 | 8. Dark map + red alert | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 934 | 31133 | 8. Dark map + red alert | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 935 | 31167 | 8. Dark map + red alert | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 936 | 31200 | 8. Dark map + red alert | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 937 | 31233 | 8. Dark map + red alert | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 938 | 31267 | 8. Dark map + red alert | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 939 | 31300 | 8. Dark map + red alert | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 940 | 31333 | 8. Dark map + red alert | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 941 | 31367 | 8. Dark map + red alert | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 942 | 31400 | 8. Dark map + red alert | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 943 | 31433 | 8. Dark map + red alert | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 944 | 31467 | 8. Dark map + red alert | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 945 | 31500 | 8. Dark map + red alert | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 946 | 31533 | 8. Dark map + red alert | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 947 | 31567 | 8. Dark map + red alert | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 948 | 31600 | 8. Dark map + red alert | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 949 | 31633 | 8. Dark map + red alert | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 950 | 31667 | 8. Dark map + red alert | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 951 | 31700 | 8. Dark map + red alert | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 952 | 31733 | 8. Dark map + red alert | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 953 | 31767 | 8. Dark map + red alert | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 954 | 31800 | 8. Dark map + red alert | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 955 | 31833 | 8. Dark map + red alert | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 956 | 31867 | 8. Dark map + red alert | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 957 | 31900 | 8. Dark map + red alert | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 958 | 31933 | 8. Dark map + red alert | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 959 | 31967 | 8. Dark map + red alert | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 960 | 32000 | 8. Dark map + red alert | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 961 | 32033 | 8. Dark map + red alert | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 962 | 32067 | 8. Dark map + red alert | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 963 | 32100 | 8. Dark map + red alert | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 964 | 32133 | 8. Dark map + red alert | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 965 | 32167 | 8. Dark map + red alert | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 966 | 32200 | 8. Dark map + red alert | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 967 | 32233 | 8. Dark map + red alert | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 968 | 32267 | 8. Dark map + red alert | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 969 | 32300 | 8. Dark map + red alert | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 970 | 32333 | 8. Dark map + red alert | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 971 | 32367 | 8. Dark map + red alert | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 972 | 32400 | 8. Dark map + red alert | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 973 | 32433 | 8. Dark map + red alert | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 974 | 32467 | 8. Dark map + red alert | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 975 | 32500 | 8. Dark map + red alert | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 976 | 32533 | 8. Dark map + red alert | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 977 | 32567 | 8. Dark map + red alert | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 978 | 32600 | 8. Dark map + red alert | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 979 | 32633 | 8. Dark map + red alert | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 980 | 32667 | 8. Dark map + red alert | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 981 | 32700 | 8. Dark map + red alert | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 982 | 32733 | 8. Dark map + red alert | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 983 | 32767 | 8. Dark map + red alert | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 984 | 32800 | 8. Dark map + red alert | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 985 | 32833 | 8. Dark map + red alert | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 986 | 32867 | 8. Dark map + red alert | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 987 | 32900 | 8. Dark map + red alert | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 988 | 32933 | 8. Dark map + red alert | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 989 | 32967 | 8. Dark map + red alert | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 990 | 33000 | 8. Dark map + red alert | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 991 | 33033 | 8. Dark map + red alert | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 992 | 33067 | 8. Dark map + red alert | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 993 | 33100 | 8. Dark map + red alert | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 994 | 33133 | 8. Dark map + red alert | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 995 | 33167 | 8. Dark map + red alert | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 996 | 33200 | 8. Dark map + red alert | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 997 | 33233 | 8. Dark map + red alert | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 998 | 33267 | 8. Dark map + red alert | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 999 | 33300 | 8. Dark map + red alert | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1000 | 33333 | 8. Dark map + red alert | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1001 | 33367 | 8. Dark map + red alert | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1002 | 33400 | 8. Dark map + red alert | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1003 | 33433 | 8. Dark map + red alert | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1004 | 33467 | 8. Dark map + red alert | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1005 | 33500 | 8. Dark map + red alert | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1006 | 33533 | 8. Dark map + red alert | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1007 | 33567 | 8. Dark map + red alert | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1008 | 33600 | 8. Dark map + red alert | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1009 | 33633 | 8. Dark map + red alert | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1010 | 33667 | 8. Dark map + red alert | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1011 | 33700 | 8. Dark map + red alert | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1012 | 33733 | 8. Dark map + red alert | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1013 | 33767 | 8. Dark map + red alert | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1014 | 33800 | 8. Dark map + red alert | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1015 | 33833 | 8. Dark map + red alert | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1016 | 33867 | 8. Dark map + red alert | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1017 | 33900 | 8. Dark map + red alert | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1018 | 33933 | 8. Dark map + red alert | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1019 | 33967 | 8. Dark map + red alert | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1020 | 34000 | 8. Dark map + red alert | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 1021 | 34033 | 8. Dark map + red alert | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 1022 | 34067 | 8. Dark map + red alert | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1023 | 34100 | 8. Dark map + red alert | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1024 | 34133 | 8. Dark map + red alert | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1025 | 34167 | 8. Dark map + red alert | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1026 | 34200 | 8. Dark map + red alert | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1027 | 34233 | 8. Dark map + red alert | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1028 | 34267 | 8. Dark map + red alert | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1029 | 34300 | 8. Dark map + red alert | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1030 | 34333 | 8. Dark map + red alert | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1031 | 34367 | 8. Dark map + red alert | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1032 | 34400 | 8. Dark map + red alert | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1033 | 34433 | 8. Dark map + red alert | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1034 | 34467 | 8. Dark map + red alert | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1035 | 34500 | 8. Dark map + red alert | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1036 | 34533 | 8. Dark map + red alert | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1037 | 34567 | 8. Dark map + red alert | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1038 | 34600 | 8. Dark map + red alert | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1039 | 34633 | 8. Dark map + red alert | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1040 | 34667 | 8. Dark map + red alert | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1041 | 34700 | 8. Dark map + red alert | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 1042 | 34733 | 8. Dark map + red alert | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1043 | 34767 | 8. Dark map + red alert | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1044 | 34800 | 8. Dark map + red alert | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1045 | 34833 | 8. Dark map + red alert | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1046 | 34867 | 8. Dark map + red alert | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1047 | 34900 | 8. Dark map + red alert | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1048 | 34933 | 8. Dark map + red alert | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1049 | 34967 | 8. Dark map + red alert | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1050 | 35000 | 8. Dark map + red alert | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1051 | 35033 | 8. Dark map + red alert | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1052 | 35067 | 8. Dark map + red alert | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1053 | 35100 | 9. Map shrink-to-card + question | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1054 | 35133 | 9. Map shrink-to-card + question | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1055 | 35167 | 9. Map shrink-to-card + question | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1056 | 35200 | 9. Map shrink-to-card + question | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1057 | 35233 | 9. Map shrink-to-card + question | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1058 | 35267 | 9. Map shrink-to-card + question | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1059 | 35300 | 9. Map shrink-to-card + question | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1060 | 35333 | 9. Map shrink-to-card + question | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1061 | 35367 | 9. Map shrink-to-card + question | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1062 | 35400 | 9. Map shrink-to-card + question | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1063 | 35433 | 9. Map shrink-to-card + question | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1064 | 35467 | 9. Map shrink-to-card + question | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1065 | 35500 | 9. Map shrink-to-card + question | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1066 | 35533 | 9. Map shrink-to-card + question | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1067 | 35567 | 9. Map shrink-to-card + question | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1068 | 35600 | 9. Map shrink-to-card + question | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1069 | 35633 | 9. Map shrink-to-card + question | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1070 | 35667 | 9. Map shrink-to-card + question | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1071 | 35700 | 9. Map shrink-to-card + question | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1072 | 35733 | 9. Map shrink-to-card + question | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 1073 | 35767 | 9. Map shrink-to-card + question | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1074 | 35800 | 9. Map shrink-to-card + question | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1075 | 35833 | 9. Map shrink-to-card + question | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1076 | 35867 | 9. Map shrink-to-card + question | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1077 | 35900 | 9. Map shrink-to-card + question | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1078 | 35933 | 9. Map shrink-to-card + question | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1079 | 35967 | 9. Map shrink-to-card + question | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1080 | 36000 | 9. Map shrink-to-card + question | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1081 | 36033 | 9. Map shrink-to-card + question | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1082 | 36067 | 9. Map shrink-to-card + question | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1083 | 36100 | 9. Map shrink-to-card + question | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1084 | 36133 | 9. Map shrink-to-card + question | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1085 | 36167 | 9. Map shrink-to-card + question | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1086 | 36200 | 9. Map shrink-to-card + question | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1087 | 36233 | 9. Map shrink-to-card + question | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1088 | 36267 | 9. Map shrink-to-card + question | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1089 | 36300 | 9. Map shrink-to-card + question | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1090 | 36333 | 9. Map shrink-to-card + question | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 1091 | 36367 | 9. Map shrink-to-card + question | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1092 | 36400 | 9. Map shrink-to-card + question | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1093 | 36433 | 9. Map shrink-to-card + question | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1094 | 36467 | 9. Map shrink-to-card + question | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1095 | 36500 | 9. Map shrink-to-card + question | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1096 | 36533 | 9. Map shrink-to-card + question | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1097 | 36567 | 9. Map shrink-to-card + question | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 1098 | 36600 | 9. Map shrink-to-card + question | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1099 | 36633 | 9. Map shrink-to-card + question | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1100 | 36667 | 9. Map shrink-to-card + question | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1101 | 36700 | 9. Map shrink-to-card + question | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1102 | 36733 | 9. Map shrink-to-card + question | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1103 | 36767 | 9. Map shrink-to-card + question | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1104 | 36800 | 9. Map shrink-to-card + question | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1105 | 36833 | 9. Map shrink-to-card + question | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1106 | 36867 | 9. Map shrink-to-card + question | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1107 | 36900 | 9. Map shrink-to-card + question | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1108 | 36933 | 9. Map shrink-to-card + question | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1109 | 36967 | 9. Map shrink-to-card + question | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1110 | 37000 | 9. Map shrink-to-card + question | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1111 | 37033 | 9. Map shrink-to-card + question | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1112 | 37067 | 9. Map shrink-to-card + question | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1113 | 37100 | 9. Map shrink-to-card + question | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1114 | 37133 | 9. Map shrink-to-card + question | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1115 | 37167 | 9. Map shrink-to-card + question | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1116 | 37200 | 9. Map shrink-to-card + question | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1117 | 37233 | 9. Map shrink-to-card + question | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 1118 | 37267 | 9. Map shrink-to-card + question | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1119 | 37300 | 9. Map shrink-to-card + question | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1120 | 37333 | 9. Map shrink-to-card + question | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1121 | 37367 | 9. Map shrink-to-card + question | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1122 | 37400 | 9. Map shrink-to-card + question | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1123 | 37433 | 9. Map shrink-to-card + question | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1124 | 37467 | 9. Map shrink-to-card + question | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1125 | 37500 | 9. Map shrink-to-card + question | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1126 | 37533 | 9. Map shrink-to-card + question | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1127 | 37567 | 9. Map shrink-to-card + question | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1128 | 37600 | 9. Map shrink-to-card + question | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1129 | 37633 | 9. Map shrink-to-card + question | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1130 | 37667 | 9. Map shrink-to-card + question | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1131 | 37700 | 9. Map shrink-to-card + question | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1132 | 37733 | 9. Map shrink-to-card + question | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1133 | 37767 | 9. Map shrink-to-card + question | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1134 | 37800 | 9. Map shrink-to-card + question | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1135 | 37833 | 9. Map shrink-to-card + question | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1136 | 37867 | 9. Map shrink-to-card + question | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1137 | 37900 | 9. Map shrink-to-card + question | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 1138 | 37933 | 9. Map shrink-to-card + question | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1139 | 37967 | 9. Map shrink-to-card + question | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1140 | 38000 | 9. Map shrink-to-card + question | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1141 | 38033 | 9. Map shrink-to-card + question | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1142 | 38067 | 9. Map shrink-to-card + question | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1143 | 38100 | 9. Map shrink-to-card + question | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1144 | 38133 | 9. Map shrink-to-card + question | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1145 | 38167 | 9. Map shrink-to-card + question | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1146 | 38200 | 9. Map shrink-to-card + question | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1147 | 38233 | 9. Map shrink-to-card + question | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1148 | 38267 | 9. Map shrink-to-card + question | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1149 | 38300 | 9. Map shrink-to-card + question | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1150 | 38333 | 9. Map shrink-to-card + question | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1151 | 38367 | 9. Map shrink-to-card + question | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1152 | 38400 | 9. Map shrink-to-card + question | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 1153 | 38433 | 9. Map shrink-to-card + question | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1154 | 38467 | 9. Map shrink-to-card + question | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1155 | 38500 | 9. Map shrink-to-card + question | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1156 | 38533 | 9. Map shrink-to-card + question | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1157 | 38567 | 9. Map shrink-to-card + question | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1158 | 38600 | 9. Map shrink-to-card + question | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1159 | 38633 | 9. Map shrink-to-card + question | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1160 | 38667 | 9. Map shrink-to-card + question | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1161 | 38700 | 10. Arlo chapter + chat cycle | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1162 | 38733 | 10. Arlo chapter + chat cycle | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1163 | 38767 | 10. Arlo chapter + chat cycle | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1164 | 38800 | 10. Arlo chapter + chat cycle | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1165 | 38833 | 10. Arlo chapter + chat cycle | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1166 | 38867 | 10. Arlo chapter + chat cycle | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1167 | 38900 | 10. Arlo chapter + chat cycle | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1168 | 38933 | 10. Arlo chapter + chat cycle | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1169 | 38967 | 10. Arlo chapter + chat cycle | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1170 | 39000 | 10. Arlo chapter + chat cycle | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1171 | 39033 | 10. Arlo chapter + chat cycle | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1172 | 39067 | 10. Arlo chapter + chat cycle | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1173 | 39100 | 10. Arlo chapter + chat cycle | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1174 | 39133 | 10. Arlo chapter + chat cycle | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1175 | 39167 | 10. Arlo chapter + chat cycle | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1176 | 39200 | 10. Arlo chapter + chat cycle | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1177 | 39233 | 10. Arlo chapter + chat cycle | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1178 | 39267 | 10. Arlo chapter + chat cycle | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1179 | 39300 | 10. Arlo chapter + chat cycle | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1180 | 39333 | 10. Arlo chapter + chat cycle | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1181 | 39367 | 10. Arlo chapter + chat cycle | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1182 | 39400 | 10. Arlo chapter + chat cycle | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1183 | 39433 | 10. Arlo chapter + chat cycle | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1184 | 39467 | 10. Arlo chapter + chat cycle | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1185 | 39500 | 10. Arlo chapter + chat cycle | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1186 | 39533 | 10. Arlo chapter + chat cycle | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1187 | 39567 | 10. Arlo chapter + chat cycle | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1188 | 39600 | 10. Arlo chapter + chat cycle | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1189 | 39633 | 10. Arlo chapter + chat cycle | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1190 | 39667 | 10. Arlo chapter + chat cycle | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1191 | 39700 | 10. Arlo chapter + chat cycle | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1192 | 39733 | 10. Arlo chapter + chat cycle | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1193 | 39767 | 10. Arlo chapter + chat cycle | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1194 | 39800 | 10. Arlo chapter + chat cycle | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1195 | 39833 | 10. Arlo chapter + chat cycle | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1196 | 39867 | 10. Arlo chapter + chat cycle | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1197 | 39900 | 10. Arlo chapter + chat cycle | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1198 | 39933 | 10. Arlo chapter + chat cycle | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1199 | 39967 | 10. Arlo chapter + chat cycle | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1200 | 40000 | 10. Arlo chapter + chat cycle | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1201 | 40033 | 10. Arlo chapter + chat cycle | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1202 | 40067 | 10. Arlo chapter + chat cycle | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 1203 | 40100 | 10. Arlo chapter + chat cycle | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 1204 | 40133 | 10. Arlo chapter + chat cycle | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1205 | 40167 | 10. Arlo chapter + chat cycle | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1206 | 40200 | 10. Arlo chapter + chat cycle | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1207 | 40233 | 10. Arlo chapter + chat cycle | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1208 | 40267 | 10. Arlo chapter + chat cycle | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1209 | 40300 | 10. Arlo chapter + chat cycle | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1210 | 40333 | 10. Arlo chapter + chat cycle | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1211 | 40367 | 10. Arlo chapter + chat cycle | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1212 | 40400 | 10. Arlo chapter + chat cycle | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1213 | 40433 | 10. Arlo chapter + chat cycle | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1214 | 40467 | 10. Arlo chapter + chat cycle | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1215 | 40500 | 10. Arlo chapter + chat cycle | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1216 | 40533 | 10. Arlo chapter + chat cycle | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1217 | 40567 | 10. Arlo chapter + chat cycle | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1218 | 40600 | 10. Arlo chapter + chat cycle | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1219 | 40633 | 10. Arlo chapter + chat cycle | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1220 | 40667 | 10. Arlo chapter + chat cycle | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1221 | 40700 | 10. Arlo chapter + chat cycle | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1222 | 40733 | 10. Arlo chapter + chat cycle | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1223 | 40767 | 10. Arlo chapter + chat cycle | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1224 | 40800 | 10. Arlo chapter + chat cycle | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1225 | 40833 | 10. Arlo chapter + chat cycle | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1226 | 40867 | 10. Arlo chapter + chat cycle | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1227 | 40900 | 10. Arlo chapter + chat cycle | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1228 | 40933 | 10. Arlo chapter + chat cycle | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1229 | 40967 | 10. Arlo chapter + chat cycle | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1230 | 41000 | 10. Arlo chapter + chat cycle | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1231 | 41033 | 10. Arlo chapter + chat cycle | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1232 | 41067 | 10. Arlo chapter + chat cycle | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1233 | 41100 | 10. Arlo chapter + chat cycle | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1234 | 41133 | 10. Arlo chapter + chat cycle | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1235 | 41167 | 10. Arlo chapter + chat cycle | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1236 | 41200 | 10. Arlo chapter + chat cycle | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1237 | 41233 | 10. Arlo chapter + chat cycle | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1238 | 41267 | 10. Arlo chapter + chat cycle | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1239 | 41300 | 10. Arlo chapter + chat cycle | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 1240 | 41333 | 10. Arlo chapter + chat cycle | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 1241 | 41367 | 10. Arlo chapter + chat cycle | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1242 | 41400 | 10. Arlo chapter + chat cycle | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1243 | 41433 | 10. Arlo chapter + chat cycle | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1244 | 41467 | 10. Arlo chapter + chat cycle | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1245 | 41500 | 10. Arlo chapter + chat cycle | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1246 | 41533 | 10. Arlo chapter + chat cycle | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1247 | 41567 | 10. Arlo chapter + chat cycle | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1248 | 41600 | 10. Arlo chapter + chat cycle | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1249 | 41633 | 10. Arlo chapter + chat cycle | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1250 | 41667 | 10. Arlo chapter + chat cycle | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1251 | 41700 | 10. Arlo chapter + chat cycle | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1252 | 41733 | 10. Arlo chapter + chat cycle | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1253 | 41767 | 10. Arlo chapter + chat cycle | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1254 | 41800 | 10. Arlo chapter + chat cycle | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1255 | 41833 | 10. Arlo chapter + chat cycle | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 1256 | 41867 | 10. Arlo chapter + chat cycle | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 1257 | 41900 | 10. Arlo chapter + chat cycle | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1258 | 41933 | 10. Arlo chapter + chat cycle | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1259 | 41967 | 10. Arlo chapter + chat cycle | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1260 | 42000 | 10. Arlo chapter + chat cycle | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1261 | 42033 | 10. Arlo chapter + chat cycle | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1262 | 42067 | 10. Arlo chapter + chat cycle | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1263 | 42100 | 10. Arlo chapter + chat cycle | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1264 | 42133 | 10. Arlo chapter + chat cycle | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1265 | 42167 | 10. Arlo chapter + chat cycle | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1266 | 42200 | 10. Arlo chapter + chat cycle | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1267 | 42233 | 10. Arlo chapter + chat cycle | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1268 | 42267 | 10. Arlo chapter + chat cycle | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1269 | 42300 | 10. Arlo chapter + chat cycle | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1270 | 42333 | 10. Arlo chapter + chat cycle | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1271 | 42367 | 10. Arlo chapter + chat cycle | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1272 | 42400 | 10. Arlo chapter + chat cycle | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1273 | 42433 | 10. Arlo chapter + chat cycle | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1274 | 42467 | 10. Arlo chapter + chat cycle | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1275 | 42500 | 10. Arlo chapter + chat cycle | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1276 | 42533 | 10. Arlo chapter + chat cycle | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1277 | 42567 | 10. Arlo chapter + chat cycle | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1278 | 42600 | 10. Arlo chapter + chat cycle | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1279 | 42633 | 10. Arlo chapter + chat cycle | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1280 | 42667 | 10. Arlo chapter + chat cycle | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1281 | 42700 | 10. Arlo chapter + chat cycle | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1282 | 42733 | 10. Arlo chapter + chat cycle | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1283 | 42767 | 10. Arlo chapter + chat cycle | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1284 | 42800 | 10. Arlo chapter + chat cycle | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1285 | 42833 | 10. Arlo chapter + chat cycle | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1286 | 42867 | 10. Arlo chapter + chat cycle | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1287 | 42900 | 10. Arlo chapter + chat cycle | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1288 | 42933 | 10. Arlo chapter + chat cycle | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1289 | 42967 | 10. Arlo chapter + chat cycle | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1290 | 43000 | 10. Arlo chapter + chat cycle | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1291 | 43033 | 10. Arlo chapter + chat cycle | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1292 | 43067 | 10. Arlo chapter + chat cycle | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1293 | 43100 | 10. Arlo chapter + chat cycle | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1294 | 43133 | 10. Arlo chapter + chat cycle | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1295 | 43167 | 10. Arlo chapter + chat cycle | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1296 | 43200 | 10. Arlo chapter + chat cycle | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1297 | 43233 | 10. Arlo chapter + chat cycle | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 1298 | 43267 | 10. Arlo chapter + chat cycle | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 1299 | 43300 | 10. Arlo chapter + chat cycle | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1300 | 43333 | 10. Arlo chapter + chat cycle | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1301 | 43367 | 10. Arlo chapter + chat cycle | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1302 | 43400 | 10. Arlo chapter + chat cycle | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1303 | 43433 | 10. Arlo chapter + chat cycle | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1304 | 43467 | 10. Arlo chapter + chat cycle | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1305 | 43500 | 10. Arlo chapter + chat cycle | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1306 | 43533 | 10. Arlo chapter + chat cycle | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1307 | 43567 | 10. Arlo chapter + chat cycle | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1308 | 43600 | 10. Arlo chapter + chat cycle | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1309 | 43633 | 10. Arlo chapter + chat cycle | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1310 | 43667 | 10. Arlo chapter + chat cycle | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1311 | 43700 | 10. Arlo chapter + chat cycle | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1312 | 43733 | 10. Arlo chapter + chat cycle | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1313 | 43767 | 10. Arlo chapter + chat cycle | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1314 | 43800 | 10. Arlo chapter + chat cycle | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1315 | 43833 | 10. Arlo chapter + chat cycle | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1316 | 43867 | 10. Arlo chapter + chat cycle | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1317 | 43900 | 10. Arlo chapter + chat cycle | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1318 | 43933 | 10. Arlo chapter + chat cycle | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1319 | 43967 | 10. Arlo chapter + chat cycle | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1320 | 44000 | 10. Arlo chapter + chat cycle | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1321 | 44033 | 10. Arlo chapter + chat cycle | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1322 | 44067 | 10. Arlo chapter + chat cycle | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1323 | 44100 | 10. Arlo chapter + chat cycle | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1324 | 44133 | 10. Arlo chapter + chat cycle | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1325 | 44167 | 10. Arlo chapter + chat cycle | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1326 | 44200 | 10. Arlo chapter + chat cycle | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1327 | 44233 | 10. Arlo chapter + chat cycle | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1328 | 44267 | 10. Arlo chapter + chat cycle | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1329 | 44300 | 10. Arlo chapter + chat cycle | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1330 | 44333 | 10. Arlo chapter + chat cycle | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1331 | 44367 | 10. Arlo chapter + chat cycle | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1332 | 44400 | 10. Arlo chapter + chat cycle | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1333 | 44433 | 10. Arlo chapter + chat cycle | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1334 | 44467 | 10. Arlo chapter + chat cycle | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1335 | 44500 | 10. Arlo chapter + chat cycle | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1336 | 44533 | 10. Arlo chapter + chat cycle | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1337 | 44567 | 10. Arlo chapter + chat cycle | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1338 | 44600 | 10. Arlo chapter + chat cycle | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1339 | 44633 | 10. Arlo chapter + chat cycle | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1340 | 44667 | 10. Arlo chapter + chat cycle | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1341 | 44700 | 10. Arlo chapter + chat cycle | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 1342 | 44733 | 10. Arlo chapter + chat cycle | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 1343 | 44767 | 10. Arlo chapter + chat cycle | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1344 | 44800 | 10. Arlo chapter + chat cycle | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1345 | 44833 | 10. Arlo chapter + chat cycle | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1346 | 44867 | 10. Arlo chapter + chat cycle | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1347 | 44900 | 10. Arlo chapter + chat cycle | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1348 | 44933 | 10. Arlo chapter + chat cycle | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1349 | 44967 | 10. Arlo chapter + chat cycle | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1350 | 45000 | 10. Arlo chapter + chat cycle | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1351 | 45033 | 10. Arlo chapter + chat cycle | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1352 | 45067 | 10. Arlo chapter + chat cycle | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1353 | 45100 | 10. Arlo chapter + chat cycle | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1354 | 45133 | 10. Arlo chapter + chat cycle | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1355 | 45167 | 10. Arlo chapter + chat cycle | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1356 | 45200 | 10. Arlo chapter + chat cycle | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1357 | 45233 | 10. Arlo chapter + chat cycle | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1358 | 45267 | 10. Arlo chapter + chat cycle | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1359 | 45300 | 10. Arlo chapter + chat cycle | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1360 | 45333 | 10. Arlo chapter + chat cycle | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1361 | 45367 | 10. Arlo chapter + chat cycle | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1362 | 45400 | 10. Arlo chapter + chat cycle | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1363 | 45433 | 10. Arlo chapter + chat cycle | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1364 | 45467 | 10. Arlo chapter + chat cycle | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1365 | 45500 | 10. Arlo chapter + chat cycle | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1366 | 45533 | 10. Arlo chapter + chat cycle | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1367 | 45567 | 10. Arlo chapter + chat cycle | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1368 | 45600 | 10. Arlo chapter + chat cycle | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1369 | 45633 | 10. Arlo chapter + chat cycle | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1370 | 45667 | 10. Arlo chapter + chat cycle | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1371 | 45700 | 10. Arlo chapter + chat cycle | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1372 | 45733 | 10. Arlo chapter + chat cycle | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1373 | 45767 | 10. Arlo chapter + chat cycle | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 1374 | 45800 | 10. Arlo chapter + chat cycle | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 1375 | 45833 | 10. Arlo chapter + chat cycle | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1376 | 45867 | 10. Arlo chapter + chat cycle | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1377 | 45900 | 10. Arlo chapter + chat cycle | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1378 | 45933 | 10. Arlo chapter + chat cycle | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1379 | 45967 | 10. Arlo chapter + chat cycle | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1380 | 46000 | 10. Arlo chapter + chat cycle | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1381 | 46033 | 10. Arlo chapter + chat cycle | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1382 | 46067 | 10. Arlo chapter + chat cycle | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1383 | 46100 | 10. Arlo chapter + chat cycle | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1384 | 46133 | 10. Arlo chapter + chat cycle | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1385 | 46167 | 10. Arlo chapter + chat cycle | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1386 | 46200 | 10. Arlo chapter + chat cycle | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1387 | 46233 | 10. Arlo chapter + chat cycle | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1388 | 46267 | 10. Arlo chapter + chat cycle | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1389 | 46300 | 10. Arlo chapter + chat cycle | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1390 | 46333 | 10. Arlo chapter + chat cycle | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1391 | 46367 | 10. Arlo chapter + chat cycle | exit/overlap | 100% | exit fast + overlap | giant chapter word + sparkle motif |
| 1392 | 46400 | 11. Sparkle wipe + SmartOps | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1393 | 46433 | 11. Sparkle wipe + SmartOps | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1394 | 46467 | 11. Sparkle wipe + SmartOps | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1395 | 46500 | 11. Sparkle wipe + SmartOps | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1396 | 46533 | 11. Sparkle wipe + SmartOps | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1397 | 46567 | 11. Sparkle wipe + SmartOps | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1398 | 46600 | 11. Sparkle wipe + SmartOps | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1399 | 46633 | 11. Sparkle wipe + SmartOps | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1400 | 46667 | 11. Sparkle wipe + SmartOps | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1401 | 46700 | 11. Sparkle wipe + SmartOps | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1402 | 46733 | 11. Sparkle wipe + SmartOps | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1403 | 46767 | 11. Sparkle wipe + SmartOps | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1404 | 46800 | 11. Sparkle wipe + SmartOps | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1405 | 46833 | 11. Sparkle wipe + SmartOps | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1406 | 46867 | 11. Sparkle wipe + SmartOps | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1407 | 46900 | 11. Sparkle wipe + SmartOps | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1408 | 46933 | 11. Sparkle wipe + SmartOps | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1409 | 46967 | 11. Sparkle wipe + SmartOps | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1410 | 47000 | 11. Sparkle wipe + SmartOps | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1411 | 47033 | 11. Sparkle wipe + SmartOps | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1412 | 47067 | 11. Sparkle wipe + SmartOps | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1413 | 47100 | 11. Sparkle wipe + SmartOps | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1414 | 47133 | 11. Sparkle wipe + SmartOps | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1415 | 47167 | 11. Sparkle wipe + SmartOps | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1416 | 47200 | 11. Sparkle wipe + SmartOps | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1417 | 47233 | 11. Sparkle wipe + SmartOps | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1418 | 47267 | 11. Sparkle wipe + SmartOps | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1419 | 47300 | 11. Sparkle wipe + SmartOps | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1420 | 47333 | 11. Sparkle wipe + SmartOps | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1421 | 47367 | 11. Sparkle wipe + SmartOps | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1422 | 47400 | 11. Sparkle wipe + SmartOps | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 1423 | 47433 | 11. Sparkle wipe + SmartOps | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 1424 | 47467 | 11. Sparkle wipe + SmartOps | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1425 | 47500 | 11. Sparkle wipe + SmartOps | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1426 | 47533 | 11. Sparkle wipe + SmartOps | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1427 | 47567 | 11. Sparkle wipe + SmartOps | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1428 | 47600 | 11. Sparkle wipe + SmartOps | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1429 | 47633 | 11. Sparkle wipe + SmartOps | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1430 | 47667 | 11. Sparkle wipe + SmartOps | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1431 | 47700 | 11. Sparkle wipe + SmartOps | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1432 | 47733 | 11. Sparkle wipe + SmartOps | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1433 | 47767 | 11. Sparkle wipe + SmartOps | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1434 | 47800 | 11. Sparkle wipe + SmartOps | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1435 | 47833 | 11. Sparkle wipe + SmartOps | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1436 | 47867 | 11. Sparkle wipe + SmartOps | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1437 | 47900 | 11. Sparkle wipe + SmartOps | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1438 | 47933 | 11. Sparkle wipe + SmartOps | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1439 | 47967 | 11. Sparkle wipe + SmartOps | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1440 | 48000 | 11. Sparkle wipe + SmartOps | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1441 | 48033 | 11. Sparkle wipe + SmartOps | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1442 | 48067 | 11. Sparkle wipe + SmartOps | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1443 | 48100 | 11. Sparkle wipe + SmartOps | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1444 | 48133 | 11. Sparkle wipe + SmartOps | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1445 | 48167 | 11. Sparkle wipe + SmartOps | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1446 | 48200 | 11. Sparkle wipe + SmartOps | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1447 | 48233 | 11. Sparkle wipe + SmartOps | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1448 | 48267 | 11. Sparkle wipe + SmartOps | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1449 | 48300 | 11. Sparkle wipe + SmartOps | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 1450 | 48333 | 11. Sparkle wipe + SmartOps | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1451 | 48367 | 11. Sparkle wipe + SmartOps | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1452 | 48400 | 11. Sparkle wipe + SmartOps | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1453 | 48433 | 11. Sparkle wipe + SmartOps | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1454 | 48467 | 11. Sparkle wipe + SmartOps | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1455 | 48500 | 11. Sparkle wipe + SmartOps | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1456 | 48533 | 11. Sparkle wipe + SmartOps | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1457 | 48567 | 11. Sparkle wipe + SmartOps | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1458 | 48600 | 11. Sparkle wipe + SmartOps | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1459 | 48633 | 11. Sparkle wipe + SmartOps | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1460 | 48667 | 11. Sparkle wipe + SmartOps | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1461 | 48700 | 11. Sparkle wipe + SmartOps | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 1462 | 48733 | 11. Sparkle wipe + SmartOps | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1463 | 48767 | 11. Sparkle wipe + SmartOps | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1464 | 48800 | 11. Sparkle wipe + SmartOps | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1465 | 48833 | 11. Sparkle wipe + SmartOps | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1466 | 48867 | 11. Sparkle wipe + SmartOps | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1467 | 48900 | 11. Sparkle wipe + SmartOps | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1468 | 48933 | 11. Sparkle wipe + SmartOps | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1469 | 48967 | 11. Sparkle wipe + SmartOps | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1470 | 49000 | 11. Sparkle wipe + SmartOps | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1471 | 49033 | 11. Sparkle wipe + SmartOps | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1472 | 49067 | 11. Sparkle wipe + SmartOps | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1473 | 49100 | 11. Sparkle wipe + SmartOps | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1474 | 49133 | 11. Sparkle wipe + SmartOps | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1475 | 49167 | 11. Sparkle wipe + SmartOps | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1476 | 49200 | 11. Sparkle wipe + SmartOps | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1477 | 49233 | 11. Sparkle wipe + SmartOps | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1478 | 49267 | 11. Sparkle wipe + SmartOps | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1479 | 49300 | 11. Sparkle wipe + SmartOps | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1480 | 49333 | 11. Sparkle wipe + SmartOps | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1481 | 49367 | 11. Sparkle wipe + SmartOps | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1482 | 49400 | 11. Sparkle wipe + SmartOps | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1483 | 49433 | 11. Sparkle wipe + SmartOps | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1484 | 49467 | 11. Sparkle wipe + SmartOps | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1485 | 49500 | 11. Sparkle wipe + SmartOps | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1486 | 49533 | 11. Sparkle wipe + SmartOps | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1487 | 49567 | 11. Sparkle wipe + SmartOps | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1488 | 49600 | 11. Sparkle wipe + SmartOps | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1489 | 49633 | 11. Sparkle wipe + SmartOps | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1490 | 49667 | 11. Sparkle wipe + SmartOps | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1491 | 49700 | 11. Sparkle wipe + SmartOps | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 1492 | 49733 | 11. Sparkle wipe + SmartOps | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1493 | 49767 | 11. Sparkle wipe + SmartOps | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1494 | 49800 | 11. Sparkle wipe + SmartOps | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1495 | 49833 | 11. Sparkle wipe + SmartOps | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1496 | 49867 | 11. Sparkle wipe + SmartOps | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1497 | 49900 | 11. Sparkle wipe + SmartOps | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1498 | 49933 | 11. Sparkle wipe + SmartOps | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1499 | 49967 | 11. Sparkle wipe + SmartOps | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1500 | 50000 | 11. Sparkle wipe + SmartOps | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1501 | 50033 | 11. Sparkle wipe + SmartOps | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1502 | 50067 | 11. Sparkle wipe + SmartOps | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1503 | 50100 | 11. Sparkle wipe + SmartOps | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1504 | 50133 | 11. Sparkle wipe + SmartOps | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1505 | 50167 | 11. Sparkle wipe + SmartOps | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1506 | 50200 | 11. Sparkle wipe + SmartOps | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1507 | 50233 | 11. Sparkle wipe + SmartOps | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1508 | 50267 | 11. Sparkle wipe + SmartOps | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1509 | 50300 | 11. Sparkle wipe + SmartOps | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1510 | 50333 | 11. Sparkle wipe + SmartOps | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1511 | 50367 | 11. Sparkle wipe + SmartOps | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1512 | 50400 | 11. Sparkle wipe + SmartOps | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1513 | 50433 | 11. Sparkle wipe + SmartOps | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1514 | 50467 | 11. Sparkle wipe + SmartOps | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1515 | 50500 | 11. Sparkle wipe + SmartOps | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1516 | 50533 | 11. Sparkle wipe + SmartOps | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1517 | 50567 | 11. Sparkle wipe + SmartOps | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1518 | 50600 | 11. Sparkle wipe + SmartOps | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1519 | 50633 | 11. Sparkle wipe + SmartOps | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1520 | 50667 | 11. Sparkle wipe + SmartOps | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1521 | 50700 | 11. Sparkle wipe + SmartOps | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1522 | 50733 | 11. Sparkle wipe + SmartOps | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1523 | 50767 | 11. Sparkle wipe + SmartOps | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 1524 | 50800 | 11. Sparkle wipe + SmartOps | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1525 | 50833 | 11. Sparkle wipe + SmartOps | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1526 | 50867 | 11. Sparkle wipe + SmartOps | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1527 | 50900 | 11. Sparkle wipe + SmartOps | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1528 | 50933 | 11. Sparkle wipe + SmartOps | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1529 | 50967 | 11. Sparkle wipe + SmartOps | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1530 | 51000 | 11. Sparkle wipe + SmartOps | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1531 | 51033 | 11. Sparkle wipe + SmartOps | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1532 | 51067 | 11. Sparkle wipe + SmartOps | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1533 | 51100 | 11. Sparkle wipe + SmartOps | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1534 | 51133 | 11. Sparkle wipe + SmartOps | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1535 | 51167 | 11. Sparkle wipe + SmartOps | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1536 | 51200 | 11. Sparkle wipe + SmartOps | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1537 | 51233 | 11. Sparkle wipe + SmartOps | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1538 | 51267 | 11. Sparkle wipe + SmartOps | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1539 | 51300 | 11. Sparkle wipe + SmartOps | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1540 | 51333 | 11. Sparkle wipe + SmartOps | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1541 | 51367 | 11. Sparkle wipe + SmartOps | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1542 | 51400 | 11. Sparkle wipe + SmartOps | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1543 | 51433 | 11. Sparkle wipe + SmartOps | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1544 | 51467 | 11. Sparkle wipe + SmartOps | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1545 | 51500 | 11. Sparkle wipe + SmartOps | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1546 | 51533 | 11. Sparkle wipe + SmartOps | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 1547 | 51567 | 11. Sparkle wipe + SmartOps | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 1548 | 51600 | 11. Sparkle wipe + SmartOps | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1549 | 51633 | 11. Sparkle wipe + SmartOps | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1550 | 51667 | 11. Sparkle wipe + SmartOps | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1551 | 51700 | 11. Sparkle wipe + SmartOps | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1552 | 51733 | 11. Sparkle wipe + SmartOps | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1553 | 51767 | 11. Sparkle wipe + SmartOps | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1554 | 51800 | 11. Sparkle wipe + SmartOps | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1555 | 51833 | 11. Sparkle wipe + SmartOps | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1556 | 51867 | 11. Sparkle wipe + SmartOps | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1557 | 51900 | 11. Sparkle wipe + SmartOps | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1558 | 51933 | 11. Sparkle wipe + SmartOps | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1559 | 51967 | 11. Sparkle wipe + SmartOps | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1560 | 52000 | 12. Skeleton build + photo tiles | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1561 | 52033 | 12. Skeleton build + photo tiles | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1562 | 52067 | 12. Skeleton build + photo tiles | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1563 | 52100 | 12. Skeleton build + photo tiles | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1564 | 52133 | 12. Skeleton build + photo tiles | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1565 | 52167 | 12. Skeleton build + photo tiles | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1566 | 52200 | 12. Skeleton build + photo tiles | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1567 | 52233 | 12. Skeleton build + photo tiles | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1568 | 52267 | 12. Skeleton build + photo tiles | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1569 | 52300 | 12. Skeleton build + photo tiles | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1570 | 52333 | 12. Skeleton build + photo tiles | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1571 | 52367 | 12. Skeleton build + photo tiles | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1572 | 52400 | 12. Skeleton build + photo tiles | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1573 | 52433 | 12. Skeleton build + photo tiles | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1574 | 52467 | 12. Skeleton build + photo tiles | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1575 | 52500 | 12. Skeleton build + photo tiles | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1576 | 52533 | 12. Skeleton build + photo tiles | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1577 | 52567 | 12. Skeleton build + photo tiles | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1578 | 52600 | 12. Skeleton build + photo tiles | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1579 | 52633 | 12. Skeleton build + photo tiles | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1580 | 52667 | 12. Skeleton build + photo tiles | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1581 | 52700 | 12. Skeleton build + photo tiles | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1582 | 52733 | 12. Skeleton build + photo tiles | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1583 | 52767 | 12. Skeleton build + photo tiles | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1584 | 52800 | 12. Skeleton build + photo tiles | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1585 | 52833 | 12. Skeleton build + photo tiles | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1586 | 52867 | 12. Skeleton build + photo tiles | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1587 | 52900 | 12. Skeleton build + photo tiles | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1588 | 52933 | 12. Skeleton build + photo tiles | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1589 | 52967 | 12. Skeleton build + photo tiles | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1590 | 53000 | 12. Skeleton build + photo tiles | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1591 | 53033 | 12. Skeleton build + photo tiles | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1592 | 53067 | 12. Skeleton build + photo tiles | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1593 | 53100 | 12. Skeleton build + photo tiles | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1594 | 53133 | 12. Skeleton build + photo tiles | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1595 | 53167 | 12. Skeleton build + photo tiles | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1596 | 53200 | 12. Skeleton build + photo tiles | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1597 | 53233 | 12. Skeleton build + photo tiles | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1598 | 53267 | 12. Skeleton build + photo tiles | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 1599 | 53300 | 12. Skeleton build + photo tiles | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 1600 | 53333 | 12. Skeleton build + photo tiles | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1601 | 53367 | 12. Skeleton build + photo tiles | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1602 | 53400 | 12. Skeleton build + photo tiles | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1603 | 53433 | 12. Skeleton build + photo tiles | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1604 | 53467 | 12. Skeleton build + photo tiles | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1605 | 53500 | 12. Skeleton build + photo tiles | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1606 | 53533 | 12. Skeleton build + photo tiles | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1607 | 53567 | 12. Skeleton build + photo tiles | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1608 | 53600 | 12. Skeleton build + photo tiles | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1609 | 53633 | 12. Skeleton build + photo tiles | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1610 | 53667 | 12. Skeleton build + photo tiles | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1611 | 53700 | 12. Skeleton build + photo tiles | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1612 | 53733 | 12. Skeleton build + photo tiles | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1613 | 53767 | 12. Skeleton build + photo tiles | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1614 | 53800 | 12. Skeleton build + photo tiles | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1615 | 53833 | 12. Skeleton build + photo tiles | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1616 | 53867 | 12. Skeleton build + photo tiles | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1617 | 53900 | 12. Skeleton build + photo tiles | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1618 | 53933 | 12. Skeleton build + photo tiles | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1619 | 53967 | 12. Skeleton build + photo tiles | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1620 | 54000 | 12. Skeleton build + photo tiles | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1621 | 54033 | 12. Skeleton build + photo tiles | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1622 | 54067 | 12. Skeleton build + photo tiles | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1623 | 54100 | 12. Skeleton build + photo tiles | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1624 | 54133 | 12. Skeleton build + photo tiles | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1625 | 54167 | 12. Skeleton build + photo tiles | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1626 | 54200 | 12. Skeleton build + photo tiles | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1627 | 54233 | 12. Skeleton build + photo tiles | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1628 | 54267 | 12. Skeleton build + photo tiles | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1629 | 54300 | 12. Skeleton build + photo tiles | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1630 | 54333 | 12. Skeleton build + photo tiles | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1631 | 54367 | 12. Skeleton build + photo tiles | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1632 | 54400 | 12. Skeleton build + photo tiles | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1633 | 54433 | 12. Skeleton build + photo tiles | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 1634 | 54467 | 12. Skeleton build + photo tiles | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 1635 | 54500 | 12. Skeleton build + photo tiles | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1636 | 54533 | 12. Skeleton build + photo tiles | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1637 | 54567 | 12. Skeleton build + photo tiles | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1638 | 54600 | 12. Skeleton build + photo tiles | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1639 | 54633 | 12. Skeleton build + photo tiles | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1640 | 54667 | 12. Skeleton build + photo tiles | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1641 | 54700 | 12. Skeleton build + photo tiles | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1642 | 54733 | 12. Skeleton build + photo tiles | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1643 | 54767 | 12. Skeleton build + photo tiles | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1644 | 54800 | 12. Skeleton build + photo tiles | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1645 | 54833 | 12. Skeleton build + photo tiles | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1646 | 54867 | 12. Skeleton build + photo tiles | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1647 | 54900 | 12. Skeleton build + photo tiles | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1648 | 54933 | 12. Skeleton build + photo tiles | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 1649 | 54967 | 12. Skeleton build + photo tiles | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 1650 | 55000 | 12. Skeleton build + photo tiles | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1651 | 55033 | 12. Skeleton build + photo tiles | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1652 | 55067 | 12. Skeleton build + photo tiles | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1653 | 55100 | 12. Skeleton build + photo tiles | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1654 | 55133 | 12. Skeleton build + photo tiles | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1655 | 55167 | 12. Skeleton build + photo tiles | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1656 | 55200 | 12. Skeleton build + photo tiles | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1657 | 55233 | 12. Skeleton build + photo tiles | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1658 | 55267 | 12. Skeleton build + photo tiles | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1659 | 55300 | 12. Skeleton build + photo tiles | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1660 | 55333 | 12. Skeleton build + photo tiles | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1661 | 55367 | 12. Skeleton build + photo tiles | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1662 | 55400 | 12. Skeleton build + photo tiles | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1663 | 55433 | 12. Skeleton build + photo tiles | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1664 | 55467 | 12. Skeleton build + photo tiles | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1665 | 55500 | 12. Skeleton build + photo tiles | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1666 | 55533 | 12. Skeleton build + photo tiles | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1667 | 55567 | 12. Skeleton build + photo tiles | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1668 | 55600 | 12. Skeleton build + photo tiles | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1669 | 55633 | 12. Skeleton build + photo tiles | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1670 | 55667 | 12. Skeleton build + photo tiles | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1671 | 55700 | 12. Skeleton build + photo tiles | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1672 | 55733 | 12. Skeleton build + photo tiles | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1673 | 55767 | 12. Skeleton build + photo tiles | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1674 | 55800 | 12. Skeleton build + photo tiles | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1675 | 55833 | 12. Skeleton build + photo tiles | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1676 | 55867 | 12. Skeleton build + photo tiles | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1677 | 55900 | 12. Skeleton build + photo tiles | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1678 | 55933 | 12. Skeleton build + photo tiles | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1679 | 55967 | 12. Skeleton build + photo tiles | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1680 | 56000 | 12. Skeleton build + photo tiles | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1681 | 56033 | 12. Skeleton build + photo tiles | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1682 | 56067 | 12. Skeleton build + photo tiles | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1683 | 56100 | 12. Skeleton build + photo tiles | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1684 | 56133 | 12. Skeleton build + photo tiles | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1685 | 56167 | 12. Skeleton build + photo tiles | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1686 | 56200 | 12. Skeleton build + photo tiles | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1687 | 56233 | 12. Skeleton build + photo tiles | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 1688 | 56267 | 12. Skeleton build + photo tiles | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 1689 | 56300 | 12. Skeleton build + photo tiles | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1690 | 56333 | 12. Skeleton build + photo tiles | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1691 | 56367 | 12. Skeleton build + photo tiles | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1692 | 56400 | 12. Skeleton build + photo tiles | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1693 | 56433 | 12. Skeleton build + photo tiles | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1694 | 56467 | 12. Skeleton build + photo tiles | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1695 | 56500 | 12. Skeleton build + photo tiles | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1696 | 56533 | 12. Skeleton build + photo tiles | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1697 | 56567 | 12. Skeleton build + photo tiles | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1698 | 56600 | 12. Skeleton build + photo tiles | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1699 | 56633 | 12. Skeleton build + photo tiles | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1700 | 56667 | 12. Skeleton build + photo tiles | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1701 | 56700 | 12. Skeleton build + photo tiles | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1702 | 56733 | 12. Skeleton build + photo tiles | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1703 | 56767 | 12. Skeleton build + photo tiles | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1704 | 56800 | 12. Skeleton build + photo tiles | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1705 | 56833 | 12. Skeleton build + photo tiles | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1706 | 56867 | 12. Skeleton build + photo tiles | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1707 | 56900 | 12. Skeleton build + photo tiles | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1708 | 56933 | 12. Skeleton build + photo tiles | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1709 | 56967 | 12. Skeleton build + photo tiles | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1710 | 57000 | 12. Skeleton build + photo tiles | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1711 | 57033 | 12. Skeleton build + photo tiles | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1712 | 57067 | 12. Skeleton build + photo tiles | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1713 | 57100 | 12. Skeleton build + photo tiles | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1714 | 57133 | 12. Skeleton build + photo tiles | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1715 | 57167 | 12. Skeleton build + photo tiles | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1716 | 57200 | 12. Skeleton build + photo tiles | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1717 | 57233 | 12. Skeleton build + photo tiles | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1718 | 57267 | 12. Skeleton build + photo tiles | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1719 | 57300 | 12. Skeleton build + photo tiles | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1720 | 57333 | 12. Skeleton build + photo tiles | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1721 | 57367 | 12. Skeleton build + photo tiles | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1722 | 57400 | 12. Skeleton build + photo tiles | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1723 | 57433 | 12. Skeleton build + photo tiles | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1724 | 57467 | 12. Skeleton build + photo tiles | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1725 | 57500 | 12. Skeleton build + photo tiles | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1726 | 57533 | 12. Skeleton build + photo tiles | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1727 | 57567 | 12. Skeleton build + photo tiles | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1728 | 57600 | 12. Skeleton build + photo tiles | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 1729 | 57633 | 12. Skeleton build + photo tiles | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 1730 | 57667 | 12. Skeleton build + photo tiles | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1731 | 57700 | 12. Skeleton build + photo tiles | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1732 | 57733 | 12. Skeleton build + photo tiles | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1733 | 57767 | 12. Skeleton build + photo tiles | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1734 | 57800 | 12. Skeleton build + photo tiles | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1735 | 57833 | 12. Skeleton build + photo tiles | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1736 | 57867 | 12. Skeleton build + photo tiles | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1737 | 57900 | 12. Skeleton build + photo tiles | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1738 | 57933 | 12. Skeleton build + photo tiles | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1739 | 57967 | 12. Skeleton build + photo tiles | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1740 | 58000 | 12. Skeleton build + photo tiles | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1741 | 58033 | 12. Skeleton build + photo tiles | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1742 | 58067 | 12. Skeleton build + photo tiles | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1743 | 58100 | 12. Skeleton build + photo tiles | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1744 | 58133 | 12. Skeleton build + photo tiles | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1745 | 58167 | 12. Skeleton build + photo tiles | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1746 | 58200 | 12. Skeleton build + photo tiles | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1747 | 58233 | 12. Skeleton build + photo tiles | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1748 | 58267 | 12. Skeleton build + photo tiles | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1749 | 58300 | 12. Skeleton build + photo tiles | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1750 | 58333 | 12. Skeleton build + photo tiles | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1751 | 58367 | 12. Skeleton build + photo tiles | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1752 | 58400 | 12. Skeleton build + photo tiles | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1753 | 58433 | 12. Skeleton build + photo tiles | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1754 | 58467 | 12. Skeleton build + photo tiles | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1755 | 58500 | 12. Skeleton build + photo tiles | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1756 | 58533 | 12. Skeleton build + photo tiles | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1757 | 58567 | 12. Skeleton build + photo tiles | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1758 | 58600 | 12. Skeleton build + photo tiles | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 1759 | 58633 | 12. Skeleton build + photo tiles | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 1760 | 58667 | 12. Skeleton build + photo tiles | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1761 | 58700 | 12. Skeleton build + photo tiles | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1762 | 58733 | 12. Skeleton build + photo tiles | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1763 | 58767 | 12. Skeleton build + photo tiles | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1764 | 58800 | 12. Skeleton build + photo tiles | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1765 | 58833 | 12. Skeleton build + photo tiles | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1766 | 58867 | 12. Skeleton build + photo tiles | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1767 | 58900 | 12. Skeleton build + photo tiles | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1768 | 58933 | 12. Skeleton build + photo tiles | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1769 | 58967 | 12. Skeleton build + photo tiles | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1770 | 59000 | 12. Skeleton build + photo tiles | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1771 | 59033 | 12. Skeleton build + photo tiles | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1772 | 59067 | 12. Skeleton build + photo tiles | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1773 | 59100 | 12. Skeleton build + photo tiles | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1774 | 59133 | 12. Skeleton build + photo tiles | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1775 | 59167 | 12. Skeleton build + photo tiles | exit/overlap | 100% | exit fast + overlap | giant chapter word + sparkle motif |
| 1776 | 59200 | 13. More than software + pill marquee | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1777 | 59233 | 13. More than software + pill marquee | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1778 | 59267 | 13. More than software + pill marquee | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1779 | 59300 | 13. More than software + pill marquee | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1780 | 59333 | 13. More than software + pill marquee | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1781 | 59367 | 13. More than software + pill marquee | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1782 | 59400 | 13. More than software + pill marquee | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1783 | 59433 | 13. More than software + pill marquee | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1784 | 59467 | 13. More than software + pill marquee | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1785 | 59500 | 13. More than software + pill marquee | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1786 | 59533 | 13. More than software + pill marquee | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1787 | 59567 | 13. More than software + pill marquee | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1788 | 59600 | 13. More than software + pill marquee | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1789 | 59633 | 13. More than software + pill marquee | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1790 | 59667 | 13. More than software + pill marquee | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1791 | 59700 | 13. More than software + pill marquee | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1792 | 59733 | 13. More than software + pill marquee | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1793 | 59767 | 13. More than software + pill marquee | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1794 | 59800 | 13. More than software + pill marquee | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1795 | 59833 | 13. More than software + pill marquee | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1796 | 59867 | 13. More than software + pill marquee | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1797 | 59900 | 13. More than software + pill marquee | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1798 | 59933 | 13. More than software + pill marquee | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1799 | 59967 | 13. More than software + pill marquee | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1800 | 60000 | 13. More than software + pill marquee | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1801 | 60033 | 13. More than software + pill marquee | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1802 | 60067 | 13. More than software + pill marquee | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 1803 | 60100 | 13. More than software + pill marquee | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1804 | 60133 | 13. More than software + pill marquee | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1805 | 60167 | 13. More than software + pill marquee | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1806 | 60200 | 13. More than software + pill marquee | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1807 | 60233 | 13. More than software + pill marquee | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1808 | 60267 | 13. More than software + pill marquee | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1809 | 60300 | 13. More than software + pill marquee | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1810 | 60333 | 13. More than software + pill marquee | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1811 | 60367 | 13. More than software + pill marquee | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1812 | 60400 | 13. More than software + pill marquee | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1813 | 60433 | 13. More than software + pill marquee | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1814 | 60467 | 13. More than software + pill marquee | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1815 | 60500 | 13. More than software + pill marquee | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1816 | 60533 | 13. More than software + pill marquee | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1817 | 60567 | 13. More than software + pill marquee | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1818 | 60600 | 13. More than software + pill marquee | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 1819 | 60633 | 13. More than software + pill marquee | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 1820 | 60667 | 13. More than software + pill marquee | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1821 | 60700 | 13. More than software + pill marquee | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 1822 | 60733 | 13. More than software + pill marquee | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 1823 | 60767 | 13. More than software + pill marquee | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1824 | 60800 | 13. More than software + pill marquee | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 1825 | 60833 | 13. More than software + pill marquee | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 1826 | 60867 | 13. More than software + pill marquee | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1827 | 60900 | 13. More than software + pill marquee | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 1828 | 60933 | 13. More than software + pill marquee | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 1829 | 60967 | 13. More than software + pill marquee | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1830 | 61000 | 13. More than software + pill marquee | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 1831 | 61033 | 13. More than software + pill marquee | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 1832 | 61067 | 13. More than software + pill marquee | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 1833 | 61100 | 13. More than software + pill marquee | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1834 | 61133 | 13. More than software + pill marquee | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 1835 | 61167 | 13. More than software + pill marquee | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 1836 | 61200 | 13. More than software + pill marquee | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1837 | 61233 | 13. More than software + pill marquee | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 1838 | 61267 | 13. More than software + pill marquee | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 1839 | 61300 | 13. More than software + pill marquee | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1840 | 61333 | 13. More than software + pill marquee | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 1841 | 61367 | 13. More than software + pill marquee | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 1842 | 61400 | 13. More than software + pill marquee | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 1843 | 61433 | 13. More than software + pill marquee | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1844 | 61467 | 13. More than software + pill marquee | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 1845 | 61500 | 13. More than software + pill marquee | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 1846 | 61533 | 13. More than software + pill marquee | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1847 | 61567 | 13. More than software + pill marquee | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 1848 | 61600 | 13. More than software + pill marquee | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 1849 | 61633 | 13. More than software + pill marquee | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1850 | 61667 | 13. More than software + pill marquee | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 1851 | 61700 | 13. More than software + pill marquee | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 1852 | 61733 | 13. More than software + pill marquee | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1853 | 61767 | 13. More than software + pill marquee | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 1854 | 61800 | 13. More than software + pill marquee | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 1855 | 61833 | 13. More than software + pill marquee | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 1856 | 61867 | 13. More than software + pill marquee | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1857 | 61900 | 13. More than software + pill marquee | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 1858 | 61933 | 13. More than software + pill marquee | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 1859 | 61967 | 13. More than software + pill marquee | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1860 | 62000 | 13. More than software + pill marquee | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 1861 | 62033 | 13. More than software + pill marquee | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 1862 | 62067 | 13. More than software + pill marquee | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1863 | 62100 | 13. More than software + pill marquee | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 1864 | 62133 | 13. More than software + pill marquee | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 1865 | 62167 | 13. More than software + pill marquee | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 1866 | 62200 | 13. More than software + pill marquee | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1867 | 62233 | 13. More than software + pill marquee | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 1868 | 62267 | 13. More than software + pill marquee | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 1869 | 62300 | 13. More than software + pill marquee | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1870 | 62333 | 13. More than software + pill marquee | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 1871 | 62367 | 13. More than software + pill marquee | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 1872 | 62400 | 13. More than software + pill marquee | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1873 | 62433 | 13. More than software + pill marquee | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 1874 | 62467 | 13. More than software + pill marquee | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 1875 | 62500 | 13. More than software + pill marquee | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1876 | 62533 | 13. More than software + pill marquee | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 1877 | 62567 | 13. More than software + pill marquee | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 1878 | 62600 | 13. More than software + pill marquee | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 1879 | 62633 | 13. More than software + pill marquee | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1880 | 62667 | 13. More than software + pill marquee | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 1881 | 62700 | 13. More than software + pill marquee | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 1882 | 62733 | 13. More than software + pill marquee | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1883 | 62767 | 13. More than software + pill marquee | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 1884 | 62800 | 13. More than software + pill marquee | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 1885 | 62833 | 13. More than software + pill marquee | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1886 | 62867 | 13. More than software + pill marquee | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 1887 | 62900 | 13. More than software + pill marquee | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 1888 | 62933 | 13. More than software + pill marquee | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 1889 | 62967 | 13. More than software + pill marquee | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 1890 | 63000 | 13. More than software + pill marquee | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 1891 | 63033 | 13. More than software + pill marquee | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 1892 | 63067 | 13. More than software + pill marquee | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1893 | 63100 | 13. More than software + pill marquee | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 1894 | 63133 | 13. More than software + pill marquee | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 1895 | 63167 | 13. More than software + pill marquee | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1896 | 63200 | 13. More than software + pill marquee | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 1897 | 63233 | 13. More than software + pill marquee | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 1898 | 63267 | 13. More than software + pill marquee | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1899 | 63300 | 13. More than software + pill marquee | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 1900 | 63333 | 13. More than software + pill marquee | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 1901 | 63367 | 13. More than software + pill marquee | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1902 | 63400 | 13. More than software + pill marquee | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 1903 | 63433 | 13. More than software + pill marquee | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 1904 | 63467 | 13. More than software + pill marquee | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 1905 | 63500 | 13. More than software + pill marquee | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1906 | 63533 | 13. More than software + pill marquee | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 1907 | 63567 | 13. More than software + pill marquee | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 1908 | 63600 | 13. More than software + pill marquee | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 1909 | 63633 | 13. More than software + pill marquee | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 1910 | 63667 | 13. More than software + pill marquee | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 1911 | 63700 | 13. More than software + pill marquee | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1912 | 63733 | 13. More than software + pill marquee | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 1913 | 63767 | 13. More than software + pill marquee | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 1914 | 63800 | 13. More than software + pill marquee | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 1915 | 63833 | 13. More than software + pill marquee | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1916 | 63867 | 13. More than software + pill marquee | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 1917 | 63900 | 13. More than software + pill marquee | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 1918 | 63933 | 13. More than software + pill marquee | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1919 | 63967 | 13. More than software + pill marquee | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 1920 | 64000 | 14. Globe, get started, lockup | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1921 | 64033 | 14. Globe, get started, lockup | entrance | 0% | spike (ease-out) | giant chapter word + sparkle motif |
| 1922 | 64067 | 14. Globe, get started, lockup | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1923 | 64100 | 14. Globe, get started, lockup | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1924 | 64133 | 14. Globe, get started, lockup | entrance | 1% | spike (ease-out) | giant chapter word + sparkle motif |
| 1925 | 64167 | 14. Globe, get started, lockup | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1926 | 64200 | 14. Globe, get started, lockup | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1927 | 64233 | 14. Globe, get started, lockup | entrance | 2% | spike (ease-out) | giant chapter word + sparkle motif |
| 1928 | 64267 | 14. Globe, get started, lockup | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1929 | 64300 | 14. Globe, get started, lockup | entrance | 3% | spike (ease-out) | giant chapter word + sparkle motif |
| 1930 | 64333 | 14. Globe, get started, lockup | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1931 | 64367 | 14. Globe, get started, lockup | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1932 | 64400 | 14. Globe, get started, lockup | entrance | 4% | spike (ease-out) | giant chapter word + sparkle motif |
| 1933 | 64433 | 14. Globe, get started, lockup | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1934 | 64467 | 14. Globe, get started, lockup | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1935 | 64500 | 14. Globe, get started, lockup | entrance | 5% | spike (ease-out) | giant chapter word + sparkle motif |
| 1936 | 64533 | 14. Globe, get started, lockup | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1937 | 64567 | 14. Globe, get started, lockup | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1938 | 64600 | 14. Globe, get started, lockup | entrance | 6% | spike (ease-out) | giant chapter word + sparkle motif |
| 1939 | 64633 | 14. Globe, get started, lockup | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1940 | 64667 | 14. Globe, get started, lockup | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1941 | 64700 | 14. Globe, get started, lockup | entrance | 7% | spike (ease-out) | giant chapter word + sparkle motif |
| 1942 | 64733 | 14. Globe, get started, lockup | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1943 | 64767 | 14. Globe, get started, lockup | entrance | 8% | spike (ease-out) | giant chapter word + sparkle motif |
| 1944 | 64800 | 14. Globe, get started, lockup | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1945 | 64833 | 14. Globe, get started, lockup | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1946 | 64867 | 14. Globe, get started, lockup | entrance | 9% | spike (ease-out) | giant chapter word + sparkle motif |
| 1947 | 64900 | 14. Globe, get started, lockup | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1948 | 64933 | 14. Globe, get started, lockup | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1949 | 64967 | 14. Globe, get started, lockup | entrance | 10% | spike (ease-out) | giant chapter word + sparkle motif |
| 1950 | 65000 | 14. Globe, get started, lockup | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1951 | 65033 | 14. Globe, get started, lockup | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1952 | 65067 | 14. Globe, get started, lockup | entrance | 11% | spike (ease-out) | giant chapter word + sparkle motif |
| 1953 | 65100 | 14. Globe, get started, lockup | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1954 | 65133 | 14. Globe, get started, lockup | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1955 | 65167 | 14. Globe, get started, lockup | entrance | 12% | spike (ease-out) | giant chapter word + sparkle motif |
| 1956 | 65200 | 14. Globe, get started, lockup | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1957 | 65233 | 14. Globe, get started, lockup | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1958 | 65267 | 14. Globe, get started, lockup | entrance | 13% | spike (ease-out) | giant chapter word + sparkle motif |
| 1959 | 65300 | 14. Globe, get started, lockup | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1960 | 65333 | 14. Globe, get started, lockup | entrance | 14% | spike (ease-out) | giant chapter word + sparkle motif |
| 1961 | 65367 | 14. Globe, get started, lockup | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1962 | 65400 | 14. Globe, get started, lockup | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1963 | 65433 | 14. Globe, get started, lockup | entrance | 15% | spike (ease-out) | giant chapter word + sparkle motif |
| 1964 | 65467 | 14. Globe, get started, lockup | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1965 | 65500 | 14. Globe, get started, lockup | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1966 | 65533 | 14. Globe, get started, lockup | entrance | 16% | spike (ease-out) | giant chapter word + sparkle motif |
| 1967 | 65567 | 14. Globe, get started, lockup | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1968 | 65600 | 14. Globe, get started, lockup | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1969 | 65633 | 14. Globe, get started, lockup | entrance | 17% | spike (ease-out) | giant chapter word + sparkle motif |
| 1970 | 65667 | 14. Globe, get started, lockup | entrance | 18% | spike (ease-out) | giant chapter word + sparkle motif |
| 1971 | 65700 | 14. Globe, get started, lockup | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 1972 | 65733 | 14. Globe, get started, lockup | develop/hold | 18% | drift/hold | giant chapter word + sparkle motif |
| 1973 | 65767 | 14. Globe, get started, lockup | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1974 | 65800 | 14. Globe, get started, lockup | develop/hold | 19% | drift/hold | giant chapter word + sparkle motif |
| 1975 | 65833 | 14. Globe, get started, lockup | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1976 | 65867 | 14. Globe, get started, lockup | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1977 | 65900 | 14. Globe, get started, lockup | develop/hold | 20% | drift/hold | giant chapter word + sparkle motif |
| 1978 | 65933 | 14. Globe, get started, lockup | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1979 | 65967 | 14. Globe, get started, lockup | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1980 | 66000 | 14. Globe, get started, lockup | develop/hold | 21% | drift/hold | giant chapter word + sparkle motif |
| 1981 | 66033 | 14. Globe, get started, lockup | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1982 | 66067 | 14. Globe, get started, lockup | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1983 | 66100 | 14. Globe, get started, lockup | develop/hold | 22% | drift/hold | giant chapter word + sparkle motif |
| 1984 | 66133 | 14. Globe, get started, lockup | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1985 | 66167 | 14. Globe, get started, lockup | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1986 | 66200 | 14. Globe, get started, lockup | develop/hold | 23% | drift/hold | giant chapter word + sparkle motif |
| 1987 | 66233 | 14. Globe, get started, lockup | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1988 | 66267 | 14. Globe, get started, lockup | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1989 | 66300 | 14. Globe, get started, lockup | develop/hold | 24% | drift/hold | giant chapter word + sparkle motif |
| 1990 | 66333 | 14. Globe, get started, lockup | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1991 | 66367 | 14. Globe, get started, lockup | develop/hold | 25% | drift/hold | giant chapter word + sparkle motif |
| 1992 | 66400 | 14. Globe, get started, lockup | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1993 | 66433 | 14. Globe, get started, lockup | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1994 | 66467 | 14. Globe, get started, lockup | develop/hold | 26% | drift/hold | giant chapter word + sparkle motif |
| 1995 | 66500 | 14. Globe, get started, lockup | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1996 | 66533 | 14. Globe, get started, lockup | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1997 | 66567 | 14. Globe, get started, lockup | develop/hold | 27% | drift/hold | giant chapter word + sparkle motif |
| 1998 | 66600 | 14. Globe, get started, lockup | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 1999 | 66633 | 14. Globe, get started, lockup | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 2000 | 66667 | 14. Globe, get started, lockup | develop/hold | 28% | drift/hold | giant chapter word + sparkle motif |
| 2001 | 66700 | 14. Globe, get started, lockup | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 2002 | 66733 | 14. Globe, get started, lockup | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 2003 | 66767 | 14. Globe, get started, lockup | develop/hold | 29% | drift/hold | giant chapter word + sparkle motif |
| 2004 | 66800 | 14. Globe, get started, lockup | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 2005 | 66833 | 14. Globe, get started, lockup | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 2006 | 66867 | 14. Globe, get started, lockup | develop/hold | 30% | drift/hold | giant chapter word + sparkle motif |
| 2007 | 66900 | 14. Globe, get started, lockup | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 2008 | 66933 | 14. Globe, get started, lockup | develop/hold | 31% | drift/hold | giant chapter word + sparkle motif |
| 2009 | 66967 | 14. Globe, get started, lockup | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 2010 | 67000 | 14. Globe, get started, lockup | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 2011 | 67033 | 14. Globe, get started, lockup | develop/hold | 32% | drift/hold | giant chapter word + sparkle motif |
| 2012 | 67067 | 14. Globe, get started, lockup | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 2013 | 67100 | 14. Globe, get started, lockup | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 2014 | 67133 | 14. Globe, get started, lockup | develop/hold | 33% | drift/hold | giant chapter word + sparkle motif |
| 2015 | 67167 | 14. Globe, get started, lockup | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 2016 | 67200 | 14. Globe, get started, lockup | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 2017 | 67233 | 14. Globe, get started, lockup | develop/hold | 34% | drift/hold | giant chapter word + sparkle motif |
| 2018 | 67267 | 14. Globe, get started, lockup | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 2019 | 67300 | 14. Globe, get started, lockup | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 2020 | 67333 | 14. Globe, get started, lockup | develop/hold | 35% | drift/hold | giant chapter word + sparkle motif |
| 2021 | 67367 | 14. Globe, get started, lockup | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 2022 | 67400 | 14. Globe, get started, lockup | develop/hold | 36% | drift/hold | giant chapter word + sparkle motif |
| 2023 | 67433 | 14. Globe, get started, lockup | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 2024 | 67467 | 14. Globe, get started, lockup | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 2025 | 67500 | 14. Globe, get started, lockup | develop/hold | 37% | drift/hold | giant chapter word + sparkle motif |
| 2026 | 67533 | 14. Globe, get started, lockup | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 2027 | 67567 | 14. Globe, get started, lockup | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 2028 | 67600 | 14. Globe, get started, lockup | develop/hold | 38% | drift/hold | giant chapter word + sparkle motif |
| 2029 | 67633 | 14. Globe, get started, lockup | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 2030 | 67667 | 14. Globe, get started, lockup | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 2031 | 67700 | 14. Globe, get started, lockup | develop/hold | 39% | drift/hold | giant chapter word + sparkle motif |
| 2032 | 67733 | 14. Globe, get started, lockup | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 2033 | 67767 | 14. Globe, get started, lockup | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 2034 | 67800 | 14. Globe, get started, lockup | develop/hold | 40% | drift/hold | giant chapter word + sparkle motif |
| 2035 | 67833 | 14. Globe, get started, lockup | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 2036 | 67867 | 14. Globe, get started, lockup | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 2037 | 67900 | 14. Globe, get started, lockup | develop/hold | 41% | drift/hold | giant chapter word + sparkle motif |
| 2038 | 67933 | 14. Globe, get started, lockup | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 2039 | 67967 | 14. Globe, get started, lockup | develop/hold | 42% | drift/hold | giant chapter word + sparkle motif |
| 2040 | 68000 | 14. Globe, get started, lockup | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 2041 | 68033 | 14. Globe, get started, lockup | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 2042 | 68067 | 14. Globe, get started, lockup | develop/hold | 43% | drift/hold | giant chapter word + sparkle motif |
| 2043 | 68100 | 14. Globe, get started, lockup | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 2044 | 68133 | 14. Globe, get started, lockup | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 2045 | 68167 | 14. Globe, get started, lockup | develop/hold | 44% | drift/hold | giant chapter word + sparkle motif |
| 2046 | 68200 | 14. Globe, get started, lockup | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 2047 | 68233 | 14. Globe, get started, lockup | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 2048 | 68267 | 14. Globe, get started, lockup | develop/hold | 45% | drift/hold | giant chapter word + sparkle motif |
| 2049 | 68300 | 14. Globe, get started, lockup | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 2050 | 68333 | 14. Globe, get started, lockup | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 2051 | 68367 | 14. Globe, get started, lockup | develop/hold | 46% | drift/hold | giant chapter word + sparkle motif |
| 2052 | 68400 | 14. Globe, get started, lockup | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 2053 | 68433 | 14. Globe, get started, lockup | develop/hold | 47% | drift/hold | giant chapter word + sparkle motif |
| 2054 | 68467 | 14. Globe, get started, lockup | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 2055 | 68500 | 14. Globe, get started, lockup | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 2056 | 68533 | 14. Globe, get started, lockup | develop/hold | 48% | drift/hold | giant chapter word + sparkle motif |
| 2057 | 68567 | 14. Globe, get started, lockup | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 2058 | 68600 | 14. Globe, get started, lockup | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 2059 | 68633 | 14. Globe, get started, lockup | develop/hold | 49% | drift/hold | giant chapter word + sparkle motif |
| 2060 | 68667 | 14. Globe, get started, lockup | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 2061 | 68700 | 14. Globe, get started, lockup | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 2062 | 68733 | 14. Globe, get started, lockup | develop/hold | 50% | drift/hold | giant chapter word + sparkle motif |
| 2063 | 68767 | 14. Globe, get started, lockup | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 2064 | 68800 | 14. Globe, get started, lockup | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 2065 | 68833 | 14. Globe, get started, lockup | develop/hold | 51% | drift/hold | giant chapter word + sparkle motif |
| 2066 | 68867 | 14. Globe, get started, lockup | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 2067 | 68900 | 14. Globe, get started, lockup | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 2068 | 68933 | 14. Globe, get started, lockup | develop/hold | 52% | drift/hold | giant chapter word + sparkle motif |
| 2069 | 68967 | 14. Globe, get started, lockup | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 2070 | 69000 | 14. Globe, get started, lockup | develop/hold | 53% | drift/hold | giant chapter word + sparkle motif |
| 2071 | 69033 | 14. Globe, get started, lockup | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 2072 | 69067 | 14. Globe, get started, lockup | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 2073 | 69100 | 14. Globe, get started, lockup | develop/hold | 54% | drift/hold | giant chapter word + sparkle motif |
| 2074 | 69133 | 14. Globe, get started, lockup | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 2075 | 69167 | 14. Globe, get started, lockup | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 2076 | 69200 | 14. Globe, get started, lockup | develop/hold | 55% | drift/hold | giant chapter word + sparkle motif |
| 2077 | 69233 | 14. Globe, get started, lockup | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 2078 | 69267 | 14. Globe, get started, lockup | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 2079 | 69300 | 14. Globe, get started, lockup | develop/hold | 56% | drift/hold | giant chapter word + sparkle motif |
| 2080 | 69333 | 14. Globe, get started, lockup | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 2081 | 69367 | 14. Globe, get started, lockup | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 2082 | 69400 | 14. Globe, get started, lockup | develop/hold | 57% | drift/hold | giant chapter word + sparkle motif |
| 2083 | 69433 | 14. Globe, get started, lockup | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 2084 | 69467 | 14. Globe, get started, lockup | develop/hold | 58% | drift/hold | giant chapter word + sparkle motif |
| 2085 | 69500 | 14. Globe, get started, lockup | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 2086 | 69533 | 14. Globe, get started, lockup | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 2087 | 69567 | 14. Globe, get started, lockup | develop/hold | 59% | drift/hold | giant chapter word + sparkle motif |
| 2088 | 69600 | 14. Globe, get started, lockup | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 2089 | 69633 | 14. Globe, get started, lockup | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 2090 | 69667 | 14. Globe, get started, lockup | develop/hold | 60% | drift/hold | giant chapter word + sparkle motif |
| 2091 | 69700 | 14. Globe, get started, lockup | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 2092 | 69733 | 14. Globe, get started, lockup | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 2093 | 69767 | 14. Globe, get started, lockup | develop/hold | 61% | drift/hold | giant chapter word + sparkle motif |
| 2094 | 69800 | 14. Globe, get started, lockup | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 2095 | 69833 | 14. Globe, get started, lockup | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 2096 | 69867 | 14. Globe, get started, lockup | develop/hold | 62% | drift/hold | giant chapter word + sparkle motif |
| 2097 | 69900 | 14. Globe, get started, lockup | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 2098 | 69933 | 14. Globe, get started, lockup | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 2099 | 69967 | 14. Globe, get started, lockup | develop/hold | 63% | drift/hold | giant chapter word + sparkle motif |
| 2100 | 70000 | 14. Globe, get started, lockup | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 2101 | 70033 | 14. Globe, get started, lockup | develop/hold | 64% | drift/hold | giant chapter word + sparkle motif |
| 2102 | 70067 | 14. Globe, get started, lockup | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 2103 | 70100 | 14. Globe, get started, lockup | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 2104 | 70133 | 14. Globe, get started, lockup | develop/hold | 65% | drift/hold | giant chapter word + sparkle motif |
| 2105 | 70167 | 14. Globe, get started, lockup | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 2106 | 70200 | 14. Globe, get started, lockup | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 2107 | 70233 | 14. Globe, get started, lockup | develop/hold | 66% | drift/hold | giant chapter word + sparkle motif |
| 2108 | 70267 | 14. Globe, get started, lockup | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 2109 | 70300 | 14. Globe, get started, lockup | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 2110 | 70333 | 14. Globe, get started, lockup | develop/hold | 67% | drift/hold | giant chapter word + sparkle motif |
| 2111 | 70367 | 14. Globe, get started, lockup | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 2112 | 70400 | 14. Globe, get started, lockup | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 2113 | 70433 | 14. Globe, get started, lockup | develop/hold | 68% | drift/hold | giant chapter word + sparkle motif |
| 2114 | 70467 | 14. Globe, get started, lockup | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 2115 | 70500 | 14. Globe, get started, lockup | develop/hold | 69% | drift/hold | giant chapter word + sparkle motif |
| 2116 | 70533 | 14. Globe, get started, lockup | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 2117 | 70567 | 14. Globe, get started, lockup | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 2118 | 70600 | 14. Globe, get started, lockup | develop/hold | 70% | drift/hold | giant chapter word + sparkle motif |
| 2119 | 70633 | 14. Globe, get started, lockup | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 2120 | 70667 | 14. Globe, get started, lockup | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 2121 | 70700 | 14. Globe, get started, lockup | develop/hold | 71% | drift/hold | giant chapter word + sparkle motif |
| 2122 | 70733 | 14. Globe, get started, lockup | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 2123 | 70767 | 14. Globe, get started, lockup | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 2124 | 70800 | 14. Globe, get started, lockup | develop/hold | 72% | drift/hold | giant chapter word + sparkle motif |
| 2125 | 70833 | 14. Globe, get started, lockup | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 2126 | 70867 | 14. Globe, get started, lockup | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 2127 | 70900 | 14. Globe, get started, lockup | develop/hold | 73% | drift/hold | giant chapter word + sparkle motif |
| 2128 | 70933 | 14. Globe, get started, lockup | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 2129 | 70967 | 14. Globe, get started, lockup | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 2130 | 71000 | 14. Globe, get started, lockup | develop/hold | 74% | drift/hold | giant chapter word + sparkle motif |
| 2131 | 71033 | 14. Globe, get started, lockup | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 2132 | 71067 | 14. Globe, get started, lockup | develop/hold | 75% | drift/hold | giant chapter word + sparkle motif |
| 2133 | 71100 | 14. Globe, get started, lockup | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 2134 | 71133 | 14. Globe, get started, lockup | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 2135 | 71167 | 14. Globe, get started, lockup | develop/hold | 76% | drift/hold | giant chapter word + sparkle motif |
| 2136 | 71200 | 14. Globe, get started, lockup | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 2137 | 71233 | 14. Globe, get started, lockup | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 2138 | 71267 | 14. Globe, get started, lockup | develop/hold | 77% | drift/hold | giant chapter word + sparkle motif |
| 2139 | 71300 | 14. Globe, get started, lockup | develop/hold | 78% | drift/hold | giant chapter word + sparkle motif |
| 2140 | 71333 | 14. Globe, get started, lockup | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 2141 | 71367 | 14. Globe, get started, lockup | payoff/settle | 78% | settle | giant chapter word + sparkle motif |
| 2142 | 71400 | 14. Globe, get started, lockup | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 2143 | 71433 | 14. Globe, get started, lockup | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 2144 | 71467 | 14. Globe, get started, lockup | payoff/settle | 79% | settle | giant chapter word + sparkle motif |
| 2145 | 71500 | 14. Globe, get started, lockup | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 2146 | 71533 | 14. Globe, get started, lockup | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 2147 | 71567 | 14. Globe, get started, lockup | payoff/settle | 80% | settle | giant chapter word + sparkle motif |
| 2148 | 71600 | 14. Globe, get started, lockup | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 2149 | 71633 | 14. Globe, get started, lockup | payoff/settle | 81% | settle | giant chapter word + sparkle motif |
| 2150 | 71667 | 14. Globe, get started, lockup | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 2151 | 71700 | 14. Globe, get started, lockup | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 2152 | 71733 | 14. Globe, get started, lockup | payoff/settle | 82% | settle | giant chapter word + sparkle motif |
| 2153 | 71767 | 14. Globe, get started, lockup | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 2154 | 71800 | 14. Globe, get started, lockup | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 2155 | 71833 | 14. Globe, get started, lockup | payoff/settle | 83% | settle | giant chapter word + sparkle motif |
| 2156 | 71867 | 14. Globe, get started, lockup | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 2157 | 71900 | 14. Globe, get started, lockup | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 2158 | 71933 | 14. Globe, get started, lockup | payoff/settle | 84% | settle | giant chapter word + sparkle motif |
| 2159 | 71967 | 14. Globe, get started, lockup | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 2160 | 72000 | 14. Globe, get started, lockup | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 2161 | 72033 | 14. Globe, get started, lockup | payoff/settle | 85% | settle | giant chapter word + sparkle motif |
| 2162 | 72067 | 14. Globe, get started, lockup | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 2163 | 72100 | 14. Globe, get started, lockup | payoff/settle | 86% | settle | giant chapter word + sparkle motif |
| 2164 | 72133 | 14. Globe, get started, lockup | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 2165 | 72167 | 14. Globe, get started, lockup | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 2166 | 72200 | 14. Globe, get started, lockup | payoff/settle | 87% | settle | giant chapter word + sparkle motif |
| 2167 | 72233 | 14. Globe, get started, lockup | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 2168 | 72267 | 14. Globe, get started, lockup | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 2169 | 72300 | 14. Globe, get started, lockup | payoff/settle | 88% | settle | giant chapter word + sparkle motif |
| 2170 | 72333 | 14. Globe, get started, lockup | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 2171 | 72367 | 14. Globe, get started, lockup | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 2172 | 72400 | 14. Globe, get started, lockup | payoff/settle | 89% | settle | giant chapter word + sparkle motif |
| 2173 | 72433 | 14. Globe, get started, lockup | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 2174 | 72467 | 14. Globe, get started, lockup | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 2175 | 72500 | 14. Globe, get started, lockup | payoff/settle | 90% | settle | giant chapter word + sparkle motif |
| 2176 | 72533 | 14. Globe, get started, lockup | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 2177 | 72567 | 14. Globe, get started, lockup | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 2178 | 72600 | 14. Globe, get started, lockup | payoff/settle | 91% | settle | giant chapter word + sparkle motif |
| 2179 | 72633 | 14. Globe, get started, lockup | payoff/settle | 92% | settle | giant chapter word + sparkle motif |
| 2180 | 72667 | 14. Globe, get started, lockup | exit/overlap | 92% | exit fast + overlap | giant chapter word + sparkle motif |
| 2181 | 72700 | 14. Globe, get started, lockup | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 2182 | 72733 | 14. Globe, get started, lockup | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 2183 | 72767 | 14. Globe, get started, lockup | exit/overlap | 93% | exit fast + overlap | giant chapter word + sparkle motif |
| 2184 | 72800 | 14. Globe, get started, lockup | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 2185 | 72833 | 14. Globe, get started, lockup | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 2186 | 72867 | 14. Globe, get started, lockup | exit/overlap | 94% | exit fast + overlap | giant chapter word + sparkle motif |
| 2187 | 72900 | 14. Globe, get started, lockup | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 2188 | 72933 | 14. Globe, get started, lockup | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 2189 | 72967 | 14. Globe, get started, lockup | exit/overlap | 95% | exit fast + overlap | giant chapter word + sparkle motif |
| 2190 | 73000 | 14. Globe, get started, lockup | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 2191 | 73033 | 14. Globe, get started, lockup | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 2192 | 73067 | 14. Globe, get started, lockup | exit/overlap | 96% | exit fast + overlap | giant chapter word + sparkle motif |
| 2193 | 73100 | 14. Globe, get started, lockup | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 2194 | 73133 | 14. Globe, get started, lockup | exit/overlap | 97% | exit fast + overlap | giant chapter word + sparkle motif |
| 2195 | 73167 | 14. Globe, get started, lockup | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 2196 | 73200 | 14. Globe, get started, lockup | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 2197 | 73233 | 14. Globe, get started, lockup | exit/overlap | 98% | exit fast + overlap | giant chapter word + sparkle motif |
| 2198 | 73267 | 14. Globe, get started, lockup | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 2199 | 73300 | 14. Globe, get started, lockup | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 2200 | 73333 | 14. Globe, get started, lockup | exit/overlap | 99% | exit fast + overlap | giant chapter word + sparkle motif |
| 2201 | 73367 | 14. Globe, get started, lockup | exit/overlap | 100% | exit fast + overlap | giant chapter word + sparkle motif |
| 2202 | 73400 | 14. Globe, get started, lockup | exit/overlap | 100% | exit fast + overlap | giant chapter word + sparkle motif |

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

