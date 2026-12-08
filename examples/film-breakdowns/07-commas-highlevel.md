# Film breakdown — Commas x HighLevel (51.1s, 30fps)

Reference (link only, video not included; rights stay with owners): https://www.youtube.com/watch?v=jnxIPiUKL6s

Learn the patterns; never copy assets, layouts, copy, logos or UI. Timings are measured from frame analysis at native fps, ±1 frame. Easing names are equivalents inferred from spacing/blur, not project files. Colours read from compressed frames. Audio loudness only where stated; VO/SFX sync unverified unless noted.

- **World:** white + azure, premium paper
- **Protagonist:** blue 3D cursor for the whole film; logo morphs into cursor
- **Accent discipline:** azure blue only; red = declined/failing, green = approved/recovered
- **Duration / frames:** 51100 ms / ~1533 frames at 30fps (33.3 ms/frame)
- **Beats:** 14 measured beats below

## Essence

A single blue 3D cursor-arrow narrates the entire film: clicks, types, routes payments, drags the camera through one continuous white world. Every feature is a pain-to-fix micro-story (declined checkout, routing fork, financing, subscription reviver), never a feature list. Number drama: revenue counter crashes, then recovers.

## Colour system

Near-white premium paper with soft grey diagonal sheen bands, never flat white. One brand hue (azure) for cursor, buttons, pills, chart, gradient type; ink-black text, light grey UI. Semantic colour is narration: red declined/failing, green approved/recovered; state understood before reading. Gradient type reserved for headline moments. Glossy 3D hero objects vs flat UI cards = depth contrast.

Rules to extract: one accent owns identity; semantic colour only for state (success/alarm/warning); a warm colour used once in a cool film is a plot event; colour change = state change, never decoration; consistent light direction; glow/glass/gradient is the depth system; background is an actor with slow drift, never frozen, never competing.

## Typography

Sentence-case Inter-like sans, tight tracking, one idea per line; brand/action words blue, pain words dark red. Word-by-word blur-rise stagger 200-300 ms, key word often last with colour. Exits by camera move/wipe, never fade alone. No subtitle captions; headlines are captions.

General law: kinetic type is the caption. Sentence case, one idea per line, keyword in accent, pain word warm, brand word accent. Arriving text tinted/blurred, settled neutral. Exits blur+drift, tracking-out, shrink-to-corner or camera move, never plain fade alone. Small type + generous negative space = confidence.

## Camera

Constant slow push-in during demos (scale 1 to 1.15 per beat); tracking pan following cursor field to field; dive zooms into clickable elements at click moment; pull-back reveals for diagrams/charts. Background shapes parallax slower; foreground blur blobs at headline beat. No whip, no shake: calm camera, energetic cursor + type.

General law: calm camera, energetic objects. Slow push/pull/pan/orbit/tracking, dive to click target, pull back to reveal system. Whip is punctuation. UI planes enter 3D-tilted (perspective ~1200px, rotationY -15..-35deg, rotationX 8-18deg) and correct to front; cards lift toward camera 100-200 ms stagger; exit past camera with blur.

## Sound

Audio present with music+VO bed inferred from waveform (RMS about -9 to -20 dB); exact VO sync unverifiable from frames. Target about -14 LUFS, TP <= -1 dBTP. Sparse cues: cursor clicks, typing (sparse), decline thud (single), fork ticks, counter crash/recovery, capsule click.

## Beat timeline (ms)

| # | Start ms | End ms | Dur ms | % of film | Beat | Visual | Technique (measured) | Typography | Camera | Transition in |
|---|---|---|---|---|---|---|---|---|---|---|

| 1 | 0 | 2500 | 2500 | 4.9% | Logo becomes cursor | Glassy comma mark floats; blue 3D cursor flies in, clicks it; comma pixelates into tile grid resolving into giant cursor swoosh | Pixelate resolve transition as spectacle; click dip + glow | No type; brand object speaks | Push toward mark | Pixelate resolve: logo to protagonist |
| 2 | 2500 | 6500 | 4000 | 7.8% | Checkout pain demo | Checkout UI scales in; cursor fills name/email/phone/country char by char | Entrance scale 0.92 to 1 + y+24 + blur-sharp 400-600 ms; typing 30-50 ms/char, cursor parked beside field; camera pushes following each field | Form labels; typing is demo | Tracking push field to field | Scale-in continuity |
| 3 | 6500 | 8000 | 1500 | 2.9% | Pay capsule dive | Camera dives into Pay Now pill until it fills frame as glossy 3D capsule; cursor clicks | Zoom-through to element origin; click dip 0.9 + ripple ~150 ms | Button label hero scale | Dive zoom | Zoom-through transition |
| 4 | 8000 | 9500 | 1500 | 2.9% | Declined failure | Payment card, red outline, red 'Declined' bar; held ~1200 ms | Hard cut for emotional shock (allowed); payoff/failure hold 600-1200 ms near-still | Declined bar red | Locked on failure | Shock cut |
| 5 | 9500 | 12000 | 2500 | 4.9% | Solution intro pill | Blue pill types 'Plug in Commas to your funnel.'; giant soft blue comma shapes drift behind | Typing in pill; parallax background shapes slower than UI | Typed pill sentence | Slow drift | Shape parallax handoff |
| 6 | 12000 | 14000 | 2000 | 3.9% | Smart payments headline | Gradient type 'Smart payments' + 'route to the best processor' word by word over blurred blue bokeh | Word stagger 200-300 ms blur-rise; gradient type headline-only; foreground blur depth | Gradient headline + support line | Slow push through bokeh | Blur depth transition |
| 7 | 14000 | 17500 | 3500 | 6.8% | Routing fork diagram acts | 'until your buyer gets a yes.' types; cursor at 3-way fork; paths light blue, turn red with X one by one, middle turns green Approved | Rule of three: fail, fail, succeed; connector segments light sequentially; semantic colour narration | Typed line above diagram | Pull-back to diagram, push to fork | Diagram continuity |
| 8 | 17500 | 21000 | 3500 | 6.8% | Financing question | Coin + giant blue cone/funnel; 'What if a buyer can't pay it all today?' word-staggers inside cone | Question beat chapter; 3D hero objects glossy vs flat UI | Question inside object | Orbit/push on cone | Object hero transition |
| 9 | 21000 | 26000 | 5000 | 9.8% | Financing demo | 'Financing closes it.' checkout; cursor toggles 'Pay over time', BNPL logos pop, Pay now | Toggle morph; logo chips pop stagger; cursor click | Claim then UI labels | Push following cursor | UI state continuity |
| 10 | 26000 | 30000 | 4000 | 7.8% | Subscription pain + counter crash | 'Buyers subscriptions failing?' dark red; 'One month later.'; revenue chart draws up, red cliff drop, counter crashes | Chart stroke-draw 1500-2000 ms; cliff near-instant ~200 ms shock; counter synced to line position, fast ease-out | Pain headline red; counter huge | Pull-back to chart | Chart-as-bridge begins |
| 11 | 30000 | 36000 | 6000 | 11.7% | Reviver demo | 'Subscription reviver saves it'; renewal card, red PAY to 'Payment Failed', red flatline drags across frame | Flatline literally drags camera to next card; failure state held | Claim + failed state | Tracking with flatline | Chart line carries camera |
| 12 | 36000 | 42000 | 6000 | 11.7% | Recovered + counter recovery | 'Recovered.' 3-step node flow Retry to Update Card to Recovered green glow; counter climbs back, green chart segment draws up | Node connectors light sequentially; recovery draw slower ~2000 ms relief vs 200 ms cliff; counter ease-out settle exact | Recovered single word + number | Push to nodes, pull to chart | Node flow continuity |
| 13 | 42000 | 46000 | 4000 | 7.8% | CTA line shape wipe | Blue comma shapes wipe; 'Integrate Commas payments into your GoHighLevel funnels today.' word-stagger, brand words blue | Oversized blurred shape sweep masks cut; word stagger 200-300 ms | CTA sentence, brand blue | Locked after wipe | Shape wipe |
| 14 | 46000 | 51100 | 5100 | 10.0% | Lockup | Comma mark to wordmark letters resolve, URL pill, 'Come chat at our booth.' types; hold, fade black | Letter resolve; typed booth line; quiet hold | Wordmark + URL + typed line | Locked stillness | Resolve to lockup, final fade |

## Beat-by-beat deep notes

### Beat 1: Logo becomes cursor (0-2500 ms, 2500 ms)

- **What is on screen:** Glassy comma mark floats; blue 3D cursor flies in, clicks it; comma pixelates into tile grid resolving into giant cursor swoosh.
- **Technique / measured timing:** Pixelate resolve transition as spectacle; click dip + glow.
- **Typography role:** No type; brand object speaks.
- **Camera:** Push toward mark.
- **Transition in:** Pixelate resolve: logo to protagonist.
- **Narrative job:** hook/recognition at 0-5% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 2: Checkout pain demo (2500-6500 ms, 4000 ms)

- **What is on screen:** Checkout UI scales in; cursor fills name/email/phone/country char by char.
- **Technique / measured timing:** Entrance scale 0.92 to 1 + y+24 + blur-sharp 400-600 ms; typing 30-50 ms/char, cursor parked beside field; camera pushes following each field.
- **Typography role:** Form labels; typing is demo.
- **Camera:** Tracking push field to field.
- **Transition in:** Scale-in continuity.
- **Narrative job:** claim, demonstration or proof at 5-13% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 3: Pay capsule dive (6500-8000 ms, 1500 ms)

- **What is on screen:** Camera dives into Pay Now pill until it fills frame as glossy 3D capsule; cursor clicks.
- **Technique / measured timing:** Zoom-through to element origin; click dip 0.9 + ripple ~150 ms.
- **Typography role:** Button label hero scale.
- **Camera:** Dive zoom.
- **Transition in:** Zoom-through transition.
- **Narrative job:** claim, demonstration or proof at 13-16% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 4: Declined failure (8000-9500 ms, 1500 ms)

- **What is on screen:** Payment card, red outline, red 'Declined' bar; held ~1200 ms.
- **Technique / measured timing:** Hard cut for emotional shock (allowed); payoff/failure hold 600-1200 ms near-still.
- **Typography role:** Declined bar red.
- **Camera:** Locked on failure.
- **Transition in:** Shock cut.
- **Narrative job:** claim, demonstration or proof at 16-19% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 5: Solution intro pill (9500-12000 ms, 2500 ms)

- **What is on screen:** Blue pill types 'Plug in Commas to your funnel.'; giant soft blue comma shapes drift behind.
- **Technique / measured timing:** Typing in pill; parallax background shapes slower than UI.
- **Typography role:** Typed pill sentence.
- **Camera:** Slow drift.
- **Transition in:** Shape parallax handoff.
- **Narrative job:** claim, demonstration or proof at 19-23% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 6: Smart payments headline (12000-14000 ms, 2000 ms)

- **What is on screen:** Gradient type 'Smart payments' + 'route to the best processor' word by word over blurred blue bokeh.
- **Technique / measured timing:** Word stagger 200-300 ms blur-rise; gradient type headline-only; foreground blur depth.
- **Typography role:** Gradient headline + support line.
- **Camera:** Slow push through bokeh.
- **Transition in:** Blur depth transition.
- **Narrative job:** claim, demonstration or proof at 23-27% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 7: Routing fork diagram acts (14000-17500 ms, 3500 ms)

- **What is on screen:** 'until your buyer gets a yes.' types; cursor at 3-way fork; paths light blue, turn red with X one by one, middle turns green Approved.
- **Technique / measured timing:** Rule of three: fail, fail, succeed; connector segments light sequentially; semantic colour narration.
- **Typography role:** Typed line above diagram.
- **Camera:** Pull-back to diagram, push to fork.
- **Transition in:** Diagram continuity.
- **Narrative job:** claim, demonstration or proof at 27-34% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 8: Financing question (17500-21000 ms, 3500 ms)

- **What is on screen:** Coin + giant blue cone/funnel; 'What if a buyer can't pay it all today?' word-staggers inside cone.
- **Technique / measured timing:** Question beat chapter; 3D hero objects glossy vs flat UI.
- **Typography role:** Question inside object.
- **Camera:** Orbit/push on cone.
- **Transition in:** Object hero transition.
- **Narrative job:** claim, demonstration or proof at 34-41% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 9: Financing demo (21000-26000 ms, 5000 ms)

- **What is on screen:** 'Financing closes it.' checkout; cursor toggles 'Pay over time', BNPL logos pop, Pay now.
- **Technique / measured timing:** Toggle morph; logo chips pop stagger; cursor click.
- **Typography role:** Claim then UI labels.
- **Camera:** Push following cursor.
- **Transition in:** UI state continuity.
- **Narrative job:** claim, demonstration or proof at 41-51% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 10: Subscription pain + counter crash (26000-30000 ms, 4000 ms)

- **What is on screen:** 'Buyers subscriptions failing?' dark red; 'One month later.'; revenue chart draws up, red cliff drop, counter crashes.
- **Technique / measured timing:** Chart stroke-draw 1500-2000 ms; cliff near-instant ~200 ms shock; counter synced to line position, fast ease-out.
- **Typography role:** Pain headline red; counter huge.
- **Camera:** Pull-back to chart.
- **Transition in:** Chart-as-bridge begins.
- **Narrative job:** claim, demonstration or proof at 51-59% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 11: Reviver demo (30000-36000 ms, 6000 ms)

- **What is on screen:** 'Subscription reviver saves it'; renewal card, red PAY to 'Payment Failed', red flatline drags across frame.
- **Technique / measured timing:** Flatline literally drags camera to next card; failure state held.
- **Typography role:** Claim + failed state.
- **Camera:** Tracking with flatline.
- **Transition in:** Chart line carries camera.
- **Narrative job:** claim, demonstration or proof at 59-70% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 12: Recovered + counter recovery (36000-42000 ms, 6000 ms)

- **What is on screen:** 'Recovered.' 3-step node flow Retry to Update Card to Recovered green glow; counter climbs back, green chart segment draws up.
- **Technique / measured timing:** Node connectors light sequentially; recovery draw slower ~2000 ms relief vs 200 ms cliff; counter ease-out settle exact.
- **Typography role:** Recovered single word + number.
- **Camera:** Push to nodes, pull to chart.
- **Transition in:** Node flow continuity.
- **Narrative job:** claim, demonstration or proof at 70-82% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 13: CTA line shape wipe (42000-46000 ms, 4000 ms)

- **What is on screen:** Blue comma shapes wipe; 'Integrate Commas payments into your GoHighLevel funnels today.' word-stagger, brand words blue.
- **Technique / measured timing:** Oversized blurred shape sweep masks cut; word stagger 200-300 ms.
- **Typography role:** CTA sentence, brand blue.
- **Camera:** Locked after wipe.
- **Transition in:** Shape wipe.
- **Narrative job:** claim, demonstration or proof at 82-90% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

### Beat 14: Lockup (46000-51100 ms, 5100 ms)

- **What is on screen:** Comma mark to wordmark letters resolve, URL pill, 'Come chat at our booth.' types; hold, fade black.
- **Technique / measured timing:** Letter resolve; typed booth line; quiet hold.
- **Typography role:** Wordmark + URL + typed line.
- **Camera:** Locked stillness.
- **Transition in:** Resolve to lockup, final fade.
- **Narrative job:** lockup/memory at 90-100% of runtime. Structure reference: pain/promise 0-15%, product enters ~25%, demo story 30-70%, payoff 70-85%, lockup 85-100% (this film may deliberately break it; note where and why before imitating).
- **Recreation spec (equivalent, not a copy):** entrance 350-800 ms ease-out (expo/power3.out), overshoot ≤3-5% on small elements only; stagger words 150-300 ms, cards 100-200 ms, rows 150-300 ms unless the beat note says slower for story; hold claim 600-1400 ms; exit 50-250 ms ease-in, always faster than entrance; next beat overlaps 100-400 ms early so frame is never empty; one element stays continuous across the join; motion blur on fast type/camera only, UI and cursor crisp.
- **Failure mode if copied badly:** constant medium motion instead of spike-and-hold; every object moving at once; decorative type with no proof; cursor without intent/dwell; flat static screenshot; transition that resets orientation instead of carrying one element across.
- **QC for this beat:** freeze first/mid/last frame; check hierarchy reads in 300 ms; check keyword colour is the only accent; check proof is a UI state not a claim; check exit direction matches next entrance.

## Transitions catalogue (this film)

- Beat 1 in: Pixelate resolve: logo to protagonist. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 2 in: Scale-in continuity. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 3 in: Zoom-through transition. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 4 in: Shock cut. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 5 in: Shape parallax handoff. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 6 in: Blur depth transition. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 7 in: Diagram continuity. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 8 in: Object hero transition. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 9 in: UI state continuity. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 10 in: Chart-as-bridge begins. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 11 in: Chart line carries camera. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 12 in: Node flow continuity. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 13 in: Shape wipe. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.
- Beat 14 in: Resolve to lockup, final fade. Priority order overall: morph/shared element > scale-through > match-zoom > shape/sparkle/bloom wipe > whip > world-flip cut. Outgoing blurs/shrinks (depth exit), incoming starts 100-400 ms early, direction matches, one element continuous. Target 0-5 hard cuts per film, only at world flips, emotional shock, or final black.

## Steals (patterns, adapted — never assets)

1. **Mascot cursor as narrator: one character performs every demo.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
2. **Logo morphs into the tool (comma to cursor): brand = protagonist.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
3. **Pain-to-fix micro-stories; each feature gets a villain (Declined, cliff chart).**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
4. **Semantic colour storytelling across the whole film.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
5. **Number as drama: counter crash/recovery synced to chart.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
6. **UI at cinematic scale: button becomes frame-filling glossy capsule.**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
7. **Diagram acts live: routing fork fails twice, succeeds third (rule of three).**
   - Adapt: rename the object to your product's own protagonist (cursor/dot/file/pill/thread), keep the timing grammar, change layout/copy/colour to your brand system, prove with your real UI state. Test: if removing it makes the story clearer, remove it. If it needs invented metrics/features to work, it does not work — use a qualitative demo and label illustrative data.
8. **Question beats as chapter titles creating curiosity gaps.**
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

| 0 | 0 | 1. Logo becomes cursor | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1 | 33 | 1. Logo becomes cursor | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 2 | 67 | 1. Logo becomes cursor | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 3 | 100 | 1. Logo becomes cursor | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 4 | 133 | 1. Logo becomes cursor | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 5 | 167 | 1. Logo becomes cursor | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 6 | 200 | 1. Logo becomes cursor | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 7 | 233 | 1. Logo becomes cursor | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 8 | 267 | 1. Logo becomes cursor | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 9 | 300 | 1. Logo becomes cursor | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 10 | 333 | 1. Logo becomes cursor | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 11 | 367 | 1. Logo becomes cursor | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 12 | 400 | 1. Logo becomes cursor | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 13 | 433 | 1. Logo becomes cursor | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 14 | 467 | 1. Logo becomes cursor | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 15 | 500 | 1. Logo becomes cursor | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 16 | 533 | 1. Logo becomes cursor | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 17 | 567 | 1. Logo becomes cursor | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 18 | 600 | 1. Logo becomes cursor | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 19 | 633 | 1. Logo becomes cursor | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 20 | 667 | 1. Logo becomes cursor | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 21 | 700 | 1. Logo becomes cursor | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 22 | 733 | 1. Logo becomes cursor | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 23 | 767 | 1. Logo becomes cursor | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 24 | 800 | 1. Logo becomes cursor | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 25 | 833 | 1. Logo becomes cursor | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 26 | 867 | 1. Logo becomes cursor | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 27 | 900 | 1. Logo becomes cursor | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 28 | 933 | 1. Logo becomes cursor | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 29 | 967 | 1. Logo becomes cursor | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 30 | 1000 | 1. Logo becomes cursor | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 31 | 1033 | 1. Logo becomes cursor | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 32 | 1067 | 1. Logo becomes cursor | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 33 | 1100 | 1. Logo becomes cursor | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 34 | 1133 | 1. Logo becomes cursor | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 35 | 1167 | 1. Logo becomes cursor | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 36 | 1200 | 1. Logo becomes cursor | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 37 | 1233 | 1. Logo becomes cursor | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 38 | 1267 | 1. Logo becomes cursor | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 39 | 1300 | 1. Logo becomes cursor | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 40 | 1333 | 1. Logo becomes cursor | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 41 | 1367 | 1. Logo becomes cursor | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 42 | 1400 | 1. Logo becomes cursor | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 43 | 1433 | 1. Logo becomes cursor | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 44 | 1467 | 1. Logo becomes cursor | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 45 | 1500 | 1. Logo becomes cursor | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 46 | 1533 | 1. Logo becomes cursor | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 47 | 1567 | 1. Logo becomes cursor | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 48 | 1600 | 1. Logo becomes cursor | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 49 | 1633 | 1. Logo becomes cursor | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 50 | 1667 | 1. Logo becomes cursor | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 51 | 1700 | 1. Logo becomes cursor | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 52 | 1733 | 1. Logo becomes cursor | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 53 | 1767 | 1. Logo becomes cursor | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 54 | 1800 | 1. Logo becomes cursor | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 55 | 1833 | 1. Logo becomes cursor | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 56 | 1867 | 1. Logo becomes cursor | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 57 | 1900 | 1. Logo becomes cursor | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 58 | 1933 | 1. Logo becomes cursor | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 59 | 1967 | 1. Logo becomes cursor | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 60 | 2000 | 1. Logo becomes cursor | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 61 | 2033 | 1. Logo becomes cursor | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 62 | 2067 | 1. Logo becomes cursor | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 63 | 2100 | 1. Logo becomes cursor | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 64 | 2133 | 1. Logo becomes cursor | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 65 | 2167 | 1. Logo becomes cursor | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 66 | 2200 | 1. Logo becomes cursor | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 67 | 2233 | 1. Logo becomes cursor | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 68 | 2267 | 1. Logo becomes cursor | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 69 | 2300 | 1. Logo becomes cursor | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 70 | 2333 | 1. Logo becomes cursor | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 71 | 2367 | 1. Logo becomes cursor | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 72 | 2400 | 1. Logo becomes cursor | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 73 | 2433 | 1. Logo becomes cursor | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 74 | 2467 | 1. Logo becomes cursor | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 75 | 2500 | 2. Checkout pain demo | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 76 | 2533 | 2. Checkout pain demo | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 77 | 2567 | 2. Checkout pain demo | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 78 | 2600 | 2. Checkout pain demo | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 79 | 2633 | 2. Checkout pain demo | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 80 | 2667 | 2. Checkout pain demo | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 81 | 2700 | 2. Checkout pain demo | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 82 | 2733 | 2. Checkout pain demo | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 83 | 2767 | 2. Checkout pain demo | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 84 | 2800 | 2. Checkout pain demo | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 85 | 2833 | 2. Checkout pain demo | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 86 | 2867 | 2. Checkout pain demo | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 87 | 2900 | 2. Checkout pain demo | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 88 | 2933 | 2. Checkout pain demo | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 89 | 2967 | 2. Checkout pain demo | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 90 | 3000 | 2. Checkout pain demo | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 91 | 3033 | 2. Checkout pain demo | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 92 | 3067 | 2. Checkout pain demo | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 93 | 3100 | 2. Checkout pain demo | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 94 | 3133 | 2. Checkout pain demo | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 95 | 3167 | 2. Checkout pain demo | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 96 | 3200 | 2. Checkout pain demo | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 97 | 3233 | 2. Checkout pain demo | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 98 | 3267 | 2. Checkout pain demo | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 99 | 3300 | 2. Checkout pain demo | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 100 | 3333 | 2. Checkout pain demo | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 101 | 3367 | 2. Checkout pain demo | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 102 | 3400 | 2. Checkout pain demo | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 103 | 3433 | 2. Checkout pain demo | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 104 | 3467 | 2. Checkout pain demo | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 105 | 3500 | 2. Checkout pain demo | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 106 | 3533 | 2. Checkout pain demo | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 107 | 3567 | 2. Checkout pain demo | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 108 | 3600 | 2. Checkout pain demo | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 109 | 3633 | 2. Checkout pain demo | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 110 | 3667 | 2. Checkout pain demo | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 111 | 3700 | 2. Checkout pain demo | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 112 | 3733 | 2. Checkout pain demo | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 113 | 3767 | 2. Checkout pain demo | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 114 | 3800 | 2. Checkout pain demo | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 115 | 3833 | 2. Checkout pain demo | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 116 | 3867 | 2. Checkout pain demo | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 117 | 3900 | 2. Checkout pain demo | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 118 | 3933 | 2. Checkout pain demo | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 119 | 3967 | 2. Checkout pain demo | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 120 | 4000 | 2. Checkout pain demo | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 121 | 4033 | 2. Checkout pain demo | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 122 | 4067 | 2. Checkout pain demo | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 123 | 4100 | 2. Checkout pain demo | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 124 | 4133 | 2. Checkout pain demo | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 125 | 4167 | 2. Checkout pain demo | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 126 | 4200 | 2. Checkout pain demo | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 127 | 4233 | 2. Checkout pain demo | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 128 | 4267 | 2. Checkout pain demo | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 129 | 4300 | 2. Checkout pain demo | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 130 | 4333 | 2. Checkout pain demo | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 131 | 4367 | 2. Checkout pain demo | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 132 | 4400 | 2. Checkout pain demo | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 133 | 4433 | 2. Checkout pain demo | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 134 | 4467 | 2. Checkout pain demo | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 135 | 4500 | 2. Checkout pain demo | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 136 | 4533 | 2. Checkout pain demo | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 137 | 4567 | 2. Checkout pain demo | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 138 | 4600 | 2. Checkout pain demo | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 139 | 4633 | 2. Checkout pain demo | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 140 | 4667 | 2. Checkout pain demo | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 141 | 4700 | 2. Checkout pain demo | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 142 | 4733 | 2. Checkout pain demo | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 143 | 4767 | 2. Checkout pain demo | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 144 | 4800 | 2. Checkout pain demo | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 145 | 4833 | 2. Checkout pain demo | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 146 | 4867 | 2. Checkout pain demo | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 147 | 4900 | 2. Checkout pain demo | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 148 | 4933 | 2. Checkout pain demo | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 149 | 4967 | 2. Checkout pain demo | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 150 | 5000 | 2. Checkout pain demo | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 151 | 5033 | 2. Checkout pain demo | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 152 | 5067 | 2. Checkout pain demo | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 153 | 5100 | 2. Checkout pain demo | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 154 | 5133 | 2. Checkout pain demo | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 155 | 5167 | 2. Checkout pain demo | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 156 | 5200 | 2. Checkout pain demo | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 157 | 5233 | 2. Checkout pain demo | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 158 | 5267 | 2. Checkout pain demo | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 159 | 5300 | 2. Checkout pain demo | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 160 | 5333 | 2. Checkout pain demo | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 161 | 5367 | 2. Checkout pain demo | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 162 | 5400 | 2. Checkout pain demo | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 163 | 5433 | 2. Checkout pain demo | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 164 | 5467 | 2. Checkout pain demo | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 165 | 5500 | 2. Checkout pain demo | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 166 | 5533 | 2. Checkout pain demo | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 167 | 5567 | 2. Checkout pain demo | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 168 | 5600 | 2. Checkout pain demo | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 169 | 5633 | 2. Checkout pain demo | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 170 | 5667 | 2. Checkout pain demo | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 171 | 5700 | 2. Checkout pain demo | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 172 | 5733 | 2. Checkout pain demo | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 173 | 5767 | 2. Checkout pain demo | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 174 | 5800 | 2. Checkout pain demo | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 175 | 5833 | 2. Checkout pain demo | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 176 | 5867 | 2. Checkout pain demo | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 177 | 5900 | 2. Checkout pain demo | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 178 | 5933 | 2. Checkout pain demo | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 179 | 5967 | 2. Checkout pain demo | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 180 | 6000 | 2. Checkout pain demo | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 181 | 6033 | 2. Checkout pain demo | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 182 | 6067 | 2. Checkout pain demo | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 183 | 6100 | 2. Checkout pain demo | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 184 | 6133 | 2. Checkout pain demo | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 185 | 6167 | 2. Checkout pain demo | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 186 | 6200 | 2. Checkout pain demo | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 187 | 6233 | 2. Checkout pain demo | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 188 | 6267 | 2. Checkout pain demo | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 189 | 6300 | 2. Checkout pain demo | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 190 | 6333 | 2. Checkout pain demo | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 191 | 6367 | 2. Checkout pain demo | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 192 | 6400 | 2. Checkout pain demo | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 193 | 6433 | 2. Checkout pain demo | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 194 | 6467 | 2. Checkout pain demo | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 195 | 6500 | 3. Pay capsule dive | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 196 | 6533 | 3. Pay capsule dive | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 197 | 6567 | 3. Pay capsule dive | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 198 | 6600 | 3. Pay capsule dive | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 199 | 6633 | 3. Pay capsule dive | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 200 | 6667 | 3. Pay capsule dive | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 201 | 6700 | 3. Pay capsule dive | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 202 | 6733 | 3. Pay capsule dive | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 203 | 6767 | 3. Pay capsule dive | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 204 | 6800 | 3. Pay capsule dive | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 205 | 6833 | 3. Pay capsule dive | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 206 | 6867 | 3. Pay capsule dive | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 207 | 6900 | 3. Pay capsule dive | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 208 | 6933 | 3. Pay capsule dive | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 209 | 6967 | 3. Pay capsule dive | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 210 | 7000 | 3. Pay capsule dive | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 211 | 7033 | 3. Pay capsule dive | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 212 | 7067 | 3. Pay capsule dive | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 213 | 7100 | 3. Pay capsule dive | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 214 | 7133 | 3. Pay capsule dive | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 215 | 7167 | 3. Pay capsule dive | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 216 | 7200 | 3. Pay capsule dive | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 217 | 7233 | 3. Pay capsule dive | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 218 | 7267 | 3. Pay capsule dive | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 219 | 7300 | 3. Pay capsule dive | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 220 | 7333 | 3. Pay capsule dive | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 221 | 7367 | 3. Pay capsule dive | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 222 | 7400 | 3. Pay capsule dive | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 223 | 7433 | 3. Pay capsule dive | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 224 | 7467 | 3. Pay capsule dive | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 225 | 7500 | 3. Pay capsule dive | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 226 | 7533 | 3. Pay capsule dive | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 227 | 7567 | 3. Pay capsule dive | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 228 | 7600 | 3. Pay capsule dive | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 229 | 7633 | 3. Pay capsule dive | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 230 | 7667 | 3. Pay capsule dive | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 231 | 7700 | 3. Pay capsule dive | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 232 | 7733 | 3. Pay capsule dive | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 233 | 7767 | 3. Pay capsule dive | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 234 | 7800 | 3. Pay capsule dive | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 235 | 7833 | 3. Pay capsule dive | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 236 | 7867 | 3. Pay capsule dive | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 237 | 7900 | 3. Pay capsule dive | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 238 | 7933 | 3. Pay capsule dive | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 239 | 7967 | 3. Pay capsule dive | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 240 | 8000 | 4. Declined failure | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 241 | 8033 | 4. Declined failure | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 242 | 8067 | 4. Declined failure | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 243 | 8100 | 4. Declined failure | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 244 | 8133 | 4. Declined failure | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 245 | 8167 | 4. Declined failure | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 246 | 8200 | 4. Declined failure | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 247 | 8233 | 4. Declined failure | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 248 | 8267 | 4. Declined failure | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 249 | 8300 | 4. Declined failure | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 250 | 8333 | 4. Declined failure | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 251 | 8367 | 4. Declined failure | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 252 | 8400 | 4. Declined failure | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 253 | 8433 | 4. Declined failure | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 254 | 8467 | 4. Declined failure | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 255 | 8500 | 4. Declined failure | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 256 | 8533 | 4. Declined failure | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 257 | 8567 | 4. Declined failure | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 258 | 8600 | 4. Declined failure | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 259 | 8633 | 4. Declined failure | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 260 | 8667 | 4. Declined failure | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 261 | 8700 | 4. Declined failure | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 262 | 8733 | 4. Declined failure | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 263 | 8767 | 4. Declined failure | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 264 | 8800 | 4. Declined failure | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 265 | 8833 | 4. Declined failure | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 266 | 8867 | 4. Declined failure | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 267 | 8900 | 4. Declined failure | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 268 | 8933 | 4. Declined failure | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 269 | 8967 | 4. Declined failure | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 270 | 9000 | 4. Declined failure | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 271 | 9033 | 4. Declined failure | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 272 | 9067 | 4. Declined failure | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 273 | 9100 | 4. Declined failure | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 274 | 9133 | 4. Declined failure | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 275 | 9167 | 4. Declined failure | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 276 | 9200 | 4. Declined failure | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 277 | 9233 | 4. Declined failure | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 278 | 9267 | 4. Declined failure | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 279 | 9300 | 4. Declined failure | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 280 | 9333 | 4. Declined failure | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 281 | 9367 | 4. Declined failure | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 282 | 9400 | 4. Declined failure | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 283 | 9433 | 4. Declined failure | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 284 | 9467 | 4. Declined failure | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 285 | 9500 | 5. Solution intro pill | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 286 | 9533 | 5. Solution intro pill | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 287 | 9567 | 5. Solution intro pill | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 288 | 9600 | 5. Solution intro pill | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 289 | 9633 | 5. Solution intro pill | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 290 | 9667 | 5. Solution intro pill | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 291 | 9700 | 5. Solution intro pill | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 292 | 9733 | 5. Solution intro pill | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 293 | 9767 | 5. Solution intro pill | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 294 | 9800 | 5. Solution intro pill | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 295 | 9833 | 5. Solution intro pill | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 296 | 9867 | 5. Solution intro pill | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 297 | 9900 | 5. Solution intro pill | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 298 | 9933 | 5. Solution intro pill | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 299 | 9967 | 5. Solution intro pill | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 300 | 10000 | 5. Solution intro pill | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 301 | 10033 | 5. Solution intro pill | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 302 | 10067 | 5. Solution intro pill | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 303 | 10100 | 5. Solution intro pill | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 304 | 10133 | 5. Solution intro pill | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 305 | 10167 | 5. Solution intro pill | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 306 | 10200 | 5. Solution intro pill | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 307 | 10233 | 5. Solution intro pill | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 308 | 10267 | 5. Solution intro pill | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 309 | 10300 | 5. Solution intro pill | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 310 | 10333 | 5. Solution intro pill | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 311 | 10367 | 5. Solution intro pill | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 312 | 10400 | 5. Solution intro pill | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 313 | 10433 | 5. Solution intro pill | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 314 | 10467 | 5. Solution intro pill | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 315 | 10500 | 5. Solution intro pill | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 316 | 10533 | 5. Solution intro pill | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 317 | 10567 | 5. Solution intro pill | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 318 | 10600 | 5. Solution intro pill | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 319 | 10633 | 5. Solution intro pill | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 320 | 10667 | 5. Solution intro pill | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 321 | 10700 | 5. Solution intro pill | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 322 | 10733 | 5. Solution intro pill | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 323 | 10767 | 5. Solution intro pill | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 324 | 10800 | 5. Solution intro pill | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 325 | 10833 | 5. Solution intro pill | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 326 | 10867 | 5. Solution intro pill | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 327 | 10900 | 5. Solution intro pill | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 328 | 10933 | 5. Solution intro pill | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 329 | 10967 | 5. Solution intro pill | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 330 | 11000 | 5. Solution intro pill | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 331 | 11033 | 5. Solution intro pill | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 332 | 11067 | 5. Solution intro pill | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 333 | 11100 | 5. Solution intro pill | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 334 | 11133 | 5. Solution intro pill | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 335 | 11167 | 5. Solution intro pill | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 336 | 11200 | 5. Solution intro pill | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 337 | 11233 | 5. Solution intro pill | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 338 | 11267 | 5. Solution intro pill | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 339 | 11300 | 5. Solution intro pill | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 340 | 11333 | 5. Solution intro pill | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 341 | 11367 | 5. Solution intro pill | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 342 | 11400 | 5. Solution intro pill | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 343 | 11433 | 5. Solution intro pill | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 344 | 11467 | 5. Solution intro pill | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 345 | 11500 | 5. Solution intro pill | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 346 | 11533 | 5. Solution intro pill | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 347 | 11567 | 5. Solution intro pill | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 348 | 11600 | 5. Solution intro pill | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 349 | 11633 | 5. Solution intro pill | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 350 | 11667 | 5. Solution intro pill | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 351 | 11700 | 5. Solution intro pill | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 352 | 11733 | 5. Solution intro pill | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 353 | 11767 | 5. Solution intro pill | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 354 | 11800 | 5. Solution intro pill | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 355 | 11833 | 5. Solution intro pill | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 356 | 11867 | 5. Solution intro pill | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 357 | 11900 | 5. Solution intro pill | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 358 | 11933 | 5. Solution intro pill | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 359 | 11967 | 5. Solution intro pill | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 360 | 12000 | 6. Smart payments headline | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 361 | 12033 | 6. Smart payments headline | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 362 | 12067 | 6. Smart payments headline | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 363 | 12100 | 6. Smart payments headline | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 364 | 12133 | 6. Smart payments headline | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 365 | 12167 | 6. Smart payments headline | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 366 | 12200 | 6. Smart payments headline | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 367 | 12233 | 6. Smart payments headline | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 368 | 12267 | 6. Smart payments headline | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 369 | 12300 | 6. Smart payments headline | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 370 | 12333 | 6. Smart payments headline | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 371 | 12367 | 6. Smart payments headline | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 372 | 12400 | 6. Smart payments headline | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 373 | 12433 | 6. Smart payments headline | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 374 | 12467 | 6. Smart payments headline | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 375 | 12500 | 6. Smart payments headline | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 376 | 12533 | 6. Smart payments headline | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 377 | 12567 | 6. Smart payments headline | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 378 | 12600 | 6. Smart payments headline | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 379 | 12633 | 6. Smart payments headline | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 380 | 12667 | 6. Smart payments headline | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 381 | 12700 | 6. Smart payments headline | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 382 | 12733 | 6. Smart payments headline | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 383 | 12767 | 6. Smart payments headline | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 384 | 12800 | 6. Smart payments headline | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 385 | 12833 | 6. Smart payments headline | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 386 | 12867 | 6. Smart payments headline | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 387 | 12900 | 6. Smart payments headline | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 388 | 12933 | 6. Smart payments headline | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 389 | 12967 | 6. Smart payments headline | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 390 | 13000 | 6. Smart payments headline | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 391 | 13033 | 6. Smart payments headline | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 392 | 13067 | 6. Smart payments headline | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 393 | 13100 | 6. Smart payments headline | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 394 | 13133 | 6. Smart payments headline | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 395 | 13167 | 6. Smart payments headline | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 396 | 13200 | 6. Smart payments headline | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 397 | 13233 | 6. Smart payments headline | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 398 | 13267 | 6. Smart payments headline | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 399 | 13300 | 6. Smart payments headline | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 400 | 13333 | 6. Smart payments headline | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 401 | 13367 | 6. Smart payments headline | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 402 | 13400 | 6. Smart payments headline | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 403 | 13433 | 6. Smart payments headline | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 404 | 13467 | 6. Smart payments headline | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 405 | 13500 | 6. Smart payments headline | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 406 | 13533 | 6. Smart payments headline | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 407 | 13567 | 6. Smart payments headline | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 408 | 13600 | 6. Smart payments headline | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 409 | 13633 | 6. Smart payments headline | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 410 | 13667 | 6. Smart payments headline | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 411 | 13700 | 6. Smart payments headline | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 412 | 13733 | 6. Smart payments headline | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 413 | 13767 | 6. Smart payments headline | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 414 | 13800 | 6. Smart payments headline | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 415 | 13833 | 6. Smart payments headline | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 416 | 13867 | 6. Smart payments headline | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 417 | 13900 | 6. Smart payments headline | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 418 | 13933 | 6. Smart payments headline | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 419 | 13967 | 6. Smart payments headline | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 420 | 14000 | 7. Routing fork diagram acts | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 421 | 14033 | 7. Routing fork diagram acts | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 422 | 14067 | 7. Routing fork diagram acts | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 423 | 14100 | 7. Routing fork diagram acts | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 424 | 14133 | 7. Routing fork diagram acts | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 425 | 14167 | 7. Routing fork diagram acts | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 426 | 14200 | 7. Routing fork diagram acts | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 427 | 14233 | 7. Routing fork diagram acts | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 428 | 14267 | 7. Routing fork diagram acts | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 429 | 14300 | 7. Routing fork diagram acts | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 430 | 14333 | 7. Routing fork diagram acts | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 431 | 14367 | 7. Routing fork diagram acts | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 432 | 14400 | 7. Routing fork diagram acts | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 433 | 14433 | 7. Routing fork diagram acts | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 434 | 14467 | 7. Routing fork diagram acts | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 435 | 14500 | 7. Routing fork diagram acts | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 436 | 14533 | 7. Routing fork diagram acts | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 437 | 14567 | 7. Routing fork diagram acts | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 438 | 14600 | 7. Routing fork diagram acts | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 439 | 14633 | 7. Routing fork diagram acts | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 440 | 14667 | 7. Routing fork diagram acts | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 441 | 14700 | 7. Routing fork diagram acts | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 442 | 14733 | 7. Routing fork diagram acts | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 443 | 14767 | 7. Routing fork diagram acts | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 444 | 14800 | 7. Routing fork diagram acts | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 445 | 14833 | 7. Routing fork diagram acts | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 446 | 14867 | 7. Routing fork diagram acts | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 447 | 14900 | 7. Routing fork diagram acts | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 448 | 14933 | 7. Routing fork diagram acts | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 449 | 14967 | 7. Routing fork diagram acts | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 450 | 15000 | 7. Routing fork diagram acts | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 451 | 15033 | 7. Routing fork diagram acts | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 452 | 15067 | 7. Routing fork diagram acts | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 453 | 15100 | 7. Routing fork diagram acts | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 454 | 15133 | 7. Routing fork diagram acts | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 455 | 15167 | 7. Routing fork diagram acts | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 456 | 15200 | 7. Routing fork diagram acts | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 457 | 15233 | 7. Routing fork diagram acts | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 458 | 15267 | 7. Routing fork diagram acts | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 459 | 15300 | 7. Routing fork diagram acts | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 460 | 15333 | 7. Routing fork diagram acts | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 461 | 15367 | 7. Routing fork diagram acts | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 462 | 15400 | 7. Routing fork diagram acts | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 463 | 15433 | 7. Routing fork diagram acts | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 464 | 15467 | 7. Routing fork diagram acts | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 465 | 15500 | 7. Routing fork diagram acts | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 466 | 15533 | 7. Routing fork diagram acts | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 467 | 15567 | 7. Routing fork diagram acts | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 468 | 15600 | 7. Routing fork diagram acts | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 469 | 15633 | 7. Routing fork diagram acts | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 470 | 15667 | 7. Routing fork diagram acts | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 471 | 15700 | 7. Routing fork diagram acts | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 472 | 15733 | 7. Routing fork diagram acts | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 473 | 15767 | 7. Routing fork diagram acts | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 474 | 15800 | 7. Routing fork diagram acts | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 475 | 15833 | 7. Routing fork diagram acts | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 476 | 15867 | 7. Routing fork diagram acts | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 477 | 15900 | 7. Routing fork diagram acts | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 478 | 15933 | 7. Routing fork diagram acts | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 479 | 15967 | 7. Routing fork diagram acts | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 480 | 16000 | 7. Routing fork diagram acts | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 481 | 16033 | 7. Routing fork diagram acts | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 482 | 16067 | 7. Routing fork diagram acts | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 483 | 16100 | 7. Routing fork diagram acts | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 484 | 16133 | 7. Routing fork diagram acts | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 485 | 16167 | 7. Routing fork diagram acts | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 486 | 16200 | 7. Routing fork diagram acts | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 487 | 16233 | 7. Routing fork diagram acts | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 488 | 16267 | 7. Routing fork diagram acts | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 489 | 16300 | 7. Routing fork diagram acts | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 490 | 16333 | 7. Routing fork diagram acts | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 491 | 16367 | 7. Routing fork diagram acts | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 492 | 16400 | 7. Routing fork diagram acts | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 493 | 16433 | 7. Routing fork diagram acts | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 494 | 16467 | 7. Routing fork diagram acts | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 495 | 16500 | 7. Routing fork diagram acts | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 496 | 16533 | 7. Routing fork diagram acts | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 497 | 16567 | 7. Routing fork diagram acts | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 498 | 16600 | 7. Routing fork diagram acts | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 499 | 16633 | 7. Routing fork diagram acts | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 500 | 16667 | 7. Routing fork diagram acts | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 501 | 16700 | 7. Routing fork diagram acts | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 502 | 16733 | 7. Routing fork diagram acts | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 503 | 16767 | 7. Routing fork diagram acts | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 504 | 16800 | 7. Routing fork diagram acts | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 505 | 16833 | 7. Routing fork diagram acts | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 506 | 16867 | 7. Routing fork diagram acts | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 507 | 16900 | 7. Routing fork diagram acts | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 508 | 16933 | 7. Routing fork diagram acts | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 509 | 16967 | 7. Routing fork diagram acts | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 510 | 17000 | 7. Routing fork diagram acts | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 511 | 17033 | 7. Routing fork diagram acts | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 512 | 17067 | 7. Routing fork diagram acts | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 513 | 17100 | 7. Routing fork diagram acts | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 514 | 17133 | 7. Routing fork diagram acts | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 515 | 17167 | 7. Routing fork diagram acts | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 516 | 17200 | 7. Routing fork diagram acts | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 517 | 17233 | 7. Routing fork diagram acts | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 518 | 17267 | 7. Routing fork diagram acts | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 519 | 17300 | 7. Routing fork diagram acts | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 520 | 17333 | 7. Routing fork diagram acts | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 521 | 17367 | 7. Routing fork diagram acts | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 522 | 17400 | 7. Routing fork diagram acts | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 523 | 17433 | 7. Routing fork diagram acts | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 524 | 17467 | 7. Routing fork diagram acts | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 525 | 17500 | 8. Financing question | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 526 | 17533 | 8. Financing question | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 527 | 17567 | 8. Financing question | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 528 | 17600 | 8. Financing question | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 529 | 17633 | 8. Financing question | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 530 | 17667 | 8. Financing question | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 531 | 17700 | 8. Financing question | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 532 | 17733 | 8. Financing question | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 533 | 17767 | 8. Financing question | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 534 | 17800 | 8. Financing question | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 535 | 17833 | 8. Financing question | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 536 | 17867 | 8. Financing question | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 537 | 17900 | 8. Financing question | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 538 | 17933 | 8. Financing question | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 539 | 17967 | 8. Financing question | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 540 | 18000 | 8. Financing question | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 541 | 18033 | 8. Financing question | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 542 | 18067 | 8. Financing question | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 543 | 18100 | 8. Financing question | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 544 | 18133 | 8. Financing question | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 545 | 18167 | 8. Financing question | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 546 | 18200 | 8. Financing question | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 547 | 18233 | 8. Financing question | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 548 | 18267 | 8. Financing question | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 549 | 18300 | 8. Financing question | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 550 | 18333 | 8. Financing question | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 551 | 18367 | 8. Financing question | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 552 | 18400 | 8. Financing question | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 553 | 18433 | 8. Financing question | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 554 | 18467 | 8. Financing question | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 555 | 18500 | 8. Financing question | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 556 | 18533 | 8. Financing question | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 557 | 18567 | 8. Financing question | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 558 | 18600 | 8. Financing question | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 559 | 18633 | 8. Financing question | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 560 | 18667 | 8. Financing question | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 561 | 18700 | 8. Financing question | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 562 | 18733 | 8. Financing question | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 563 | 18767 | 8. Financing question | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 564 | 18800 | 8. Financing question | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 565 | 18833 | 8. Financing question | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 566 | 18867 | 8. Financing question | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 567 | 18900 | 8. Financing question | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 568 | 18933 | 8. Financing question | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 569 | 18967 | 8. Financing question | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 570 | 19000 | 8. Financing question | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 571 | 19033 | 8. Financing question | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 572 | 19067 | 8. Financing question | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 573 | 19100 | 8. Financing question | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 574 | 19133 | 8. Financing question | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 575 | 19167 | 8. Financing question | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 576 | 19200 | 8. Financing question | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 577 | 19233 | 8. Financing question | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 578 | 19267 | 8. Financing question | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 579 | 19300 | 8. Financing question | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 580 | 19333 | 8. Financing question | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 581 | 19367 | 8. Financing question | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 582 | 19400 | 8. Financing question | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 583 | 19433 | 8. Financing question | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 584 | 19467 | 8. Financing question | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 585 | 19500 | 8. Financing question | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 586 | 19533 | 8. Financing question | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 587 | 19567 | 8. Financing question | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 588 | 19600 | 8. Financing question | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 589 | 19633 | 8. Financing question | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 590 | 19667 | 8. Financing question | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 591 | 19700 | 8. Financing question | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 592 | 19733 | 8. Financing question | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 593 | 19767 | 8. Financing question | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 594 | 19800 | 8. Financing question | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 595 | 19833 | 8. Financing question | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 596 | 19867 | 8. Financing question | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 597 | 19900 | 8. Financing question | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 598 | 19933 | 8. Financing question | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 599 | 19967 | 8. Financing question | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 600 | 20000 | 8. Financing question | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 601 | 20033 | 8. Financing question | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 602 | 20067 | 8. Financing question | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 603 | 20100 | 8. Financing question | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 604 | 20133 | 8. Financing question | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 605 | 20167 | 8. Financing question | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 606 | 20200 | 8. Financing question | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 607 | 20233 | 8. Financing question | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 608 | 20267 | 8. Financing question | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 609 | 20300 | 8. Financing question | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 610 | 20333 | 8. Financing question | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 611 | 20367 | 8. Financing question | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 612 | 20400 | 8. Financing question | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 613 | 20433 | 8. Financing question | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 614 | 20467 | 8. Financing question | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 615 | 20500 | 8. Financing question | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 616 | 20533 | 8. Financing question | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 617 | 20567 | 8. Financing question | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 618 | 20600 | 8. Financing question | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 619 | 20633 | 8. Financing question | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 620 | 20667 | 8. Financing question | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 621 | 20700 | 8. Financing question | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 622 | 20733 | 8. Financing question | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 623 | 20767 | 8. Financing question | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 624 | 20800 | 8. Financing question | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 625 | 20833 | 8. Financing question | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 626 | 20867 | 8. Financing question | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 627 | 20900 | 8. Financing question | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 628 | 20933 | 8. Financing question | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 629 | 20967 | 8. Financing question | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 630 | 21000 | 9. Financing demo | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 631 | 21033 | 9. Financing demo | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 632 | 21067 | 9. Financing demo | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 633 | 21100 | 9. Financing demo | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 634 | 21133 | 9. Financing demo | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 635 | 21167 | 9. Financing demo | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 636 | 21200 | 9. Financing demo | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 637 | 21233 | 9. Financing demo | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 638 | 21267 | 9. Financing demo | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 639 | 21300 | 9. Financing demo | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 640 | 21333 | 9. Financing demo | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 641 | 21367 | 9. Financing demo | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 642 | 21400 | 9. Financing demo | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 643 | 21433 | 9. Financing demo | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 644 | 21467 | 9. Financing demo | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 645 | 21500 | 9. Financing demo | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 646 | 21533 | 9. Financing demo | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 647 | 21567 | 9. Financing demo | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 648 | 21600 | 9. Financing demo | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 649 | 21633 | 9. Financing demo | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 650 | 21667 | 9. Financing demo | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 651 | 21700 | 9. Financing demo | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 652 | 21733 | 9. Financing demo | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 653 | 21767 | 9. Financing demo | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 654 | 21800 | 9. Financing demo | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 655 | 21833 | 9. Financing demo | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 656 | 21867 | 9. Financing demo | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 657 | 21900 | 9. Financing demo | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 658 | 21933 | 9. Financing demo | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 659 | 21967 | 9. Financing demo | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 660 | 22000 | 9. Financing demo | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 661 | 22033 | 9. Financing demo | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 662 | 22067 | 9. Financing demo | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 663 | 22100 | 9. Financing demo | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 664 | 22133 | 9. Financing demo | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 665 | 22167 | 9. Financing demo | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 666 | 22200 | 9. Financing demo | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 667 | 22233 | 9. Financing demo | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 668 | 22267 | 9. Financing demo | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 669 | 22300 | 9. Financing demo | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 670 | 22333 | 9. Financing demo | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 671 | 22367 | 9. Financing demo | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 672 | 22400 | 9. Financing demo | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 673 | 22433 | 9. Financing demo | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 674 | 22467 | 9. Financing demo | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 675 | 22500 | 9. Financing demo | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 676 | 22533 | 9. Financing demo | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 677 | 22567 | 9. Financing demo | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 678 | 22600 | 9. Financing demo | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 679 | 22633 | 9. Financing demo | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 680 | 22667 | 9. Financing demo | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 681 | 22700 | 9. Financing demo | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 682 | 22733 | 9. Financing demo | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 683 | 22767 | 9. Financing demo | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 684 | 22800 | 9. Financing demo | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 685 | 22833 | 9. Financing demo | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 686 | 22867 | 9. Financing demo | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 687 | 22900 | 9. Financing demo | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 688 | 22933 | 9. Financing demo | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 689 | 22967 | 9. Financing demo | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 690 | 23000 | 9. Financing demo | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 691 | 23033 | 9. Financing demo | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 692 | 23067 | 9. Financing demo | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 693 | 23100 | 9. Financing demo | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 694 | 23133 | 9. Financing demo | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 695 | 23167 | 9. Financing demo | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 696 | 23200 | 9. Financing demo | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 697 | 23233 | 9. Financing demo | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 698 | 23267 | 9. Financing demo | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 699 | 23300 | 9. Financing demo | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 700 | 23333 | 9. Financing demo | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 701 | 23367 | 9. Financing demo | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 702 | 23400 | 9. Financing demo | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 703 | 23433 | 9. Financing demo | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 704 | 23467 | 9. Financing demo | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 705 | 23500 | 9. Financing demo | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 706 | 23533 | 9. Financing demo | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 707 | 23567 | 9. Financing demo | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 708 | 23600 | 9. Financing demo | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 709 | 23633 | 9. Financing demo | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 710 | 23667 | 9. Financing demo | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 711 | 23700 | 9. Financing demo | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 712 | 23733 | 9. Financing demo | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 713 | 23767 | 9. Financing demo | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 714 | 23800 | 9. Financing demo | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 715 | 23833 | 9. Financing demo | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 716 | 23867 | 9. Financing demo | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 717 | 23900 | 9. Financing demo | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 718 | 23933 | 9. Financing demo | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 719 | 23967 | 9. Financing demo | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 720 | 24000 | 9. Financing demo | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 721 | 24033 | 9. Financing demo | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 722 | 24067 | 9. Financing demo | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 723 | 24100 | 9. Financing demo | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 724 | 24133 | 9. Financing demo | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 725 | 24167 | 9. Financing demo | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 726 | 24200 | 9. Financing demo | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 727 | 24233 | 9. Financing demo | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 728 | 24267 | 9. Financing demo | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 729 | 24300 | 9. Financing demo | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 730 | 24333 | 9. Financing demo | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 731 | 24367 | 9. Financing demo | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 732 | 24400 | 9. Financing demo | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 733 | 24433 | 9. Financing demo | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 734 | 24467 | 9. Financing demo | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 735 | 24500 | 9. Financing demo | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 736 | 24533 | 9. Financing demo | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 737 | 24567 | 9. Financing demo | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 738 | 24600 | 9. Financing demo | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 739 | 24633 | 9. Financing demo | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 740 | 24667 | 9. Financing demo | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 741 | 24700 | 9. Financing demo | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 742 | 24733 | 9. Financing demo | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 743 | 24767 | 9. Financing demo | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 744 | 24800 | 9. Financing demo | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 745 | 24833 | 9. Financing demo | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 746 | 24867 | 9. Financing demo | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 747 | 24900 | 9. Financing demo | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 748 | 24933 | 9. Financing demo | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 749 | 24967 | 9. Financing demo | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 750 | 25000 | 9. Financing demo | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 751 | 25033 | 9. Financing demo | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 752 | 25067 | 9. Financing demo | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 753 | 25100 | 9. Financing demo | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 754 | 25133 | 9. Financing demo | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 755 | 25167 | 9. Financing demo | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 756 | 25200 | 9. Financing demo | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 757 | 25233 | 9. Financing demo | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 758 | 25267 | 9. Financing demo | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 759 | 25300 | 9. Financing demo | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 760 | 25333 | 9. Financing demo | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 761 | 25367 | 9. Financing demo | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 762 | 25400 | 9. Financing demo | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 763 | 25433 | 9. Financing demo | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 764 | 25467 | 9. Financing demo | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 765 | 25500 | 9. Financing demo | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 766 | 25533 | 9. Financing demo | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 767 | 25567 | 9. Financing demo | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 768 | 25600 | 9. Financing demo | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 769 | 25633 | 9. Financing demo | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 770 | 25667 | 9. Financing demo | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 771 | 25700 | 9. Financing demo | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 772 | 25733 | 9. Financing demo | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 773 | 25767 | 9. Financing demo | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 774 | 25800 | 9. Financing demo | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 775 | 25833 | 9. Financing demo | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 776 | 25867 | 9. Financing demo | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 777 | 25900 | 9. Financing demo | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 778 | 25933 | 9. Financing demo | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 779 | 25967 | 9. Financing demo | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 780 | 26000 | 10. Subscription pain + counter crash | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 781 | 26033 | 10. Subscription pain + counter crash | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 782 | 26067 | 10. Subscription pain + counter crash | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 783 | 26100 | 10. Subscription pain + counter crash | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 784 | 26133 | 10. Subscription pain + counter crash | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 785 | 26167 | 10. Subscription pain + counter crash | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 786 | 26200 | 10. Subscription pain + counter crash | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 787 | 26233 | 10. Subscription pain + counter crash | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 788 | 26267 | 10. Subscription pain + counter crash | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 789 | 26300 | 10. Subscription pain + counter crash | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 790 | 26333 | 10. Subscription pain + counter crash | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 791 | 26367 | 10. Subscription pain + counter crash | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 792 | 26400 | 10. Subscription pain + counter crash | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 793 | 26433 | 10. Subscription pain + counter crash | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 794 | 26467 | 10. Subscription pain + counter crash | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 795 | 26500 | 10. Subscription pain + counter crash | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 796 | 26533 | 10. Subscription pain + counter crash | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 797 | 26567 | 10. Subscription pain + counter crash | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 798 | 26600 | 10. Subscription pain + counter crash | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 799 | 26633 | 10. Subscription pain + counter crash | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 800 | 26667 | 10. Subscription pain + counter crash | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 801 | 26700 | 10. Subscription pain + counter crash | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 802 | 26733 | 10. Subscription pain + counter crash | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 803 | 26767 | 10. Subscription pain + counter crash | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 804 | 26800 | 10. Subscription pain + counter crash | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 805 | 26833 | 10. Subscription pain + counter crash | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 806 | 26867 | 10. Subscription pain + counter crash | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 807 | 26900 | 10. Subscription pain + counter crash | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 808 | 26933 | 10. Subscription pain + counter crash | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 809 | 26967 | 10. Subscription pain + counter crash | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 810 | 27000 | 10. Subscription pain + counter crash | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 811 | 27033 | 10. Subscription pain + counter crash | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 812 | 27067 | 10. Subscription pain + counter crash | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 813 | 27100 | 10. Subscription pain + counter crash | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 814 | 27133 | 10. Subscription pain + counter crash | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 815 | 27167 | 10. Subscription pain + counter crash | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 816 | 27200 | 10. Subscription pain + counter crash | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 817 | 27233 | 10. Subscription pain + counter crash | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 818 | 27267 | 10. Subscription pain + counter crash | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 819 | 27300 | 10. Subscription pain + counter crash | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 820 | 27333 | 10. Subscription pain + counter crash | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 821 | 27367 | 10. Subscription pain + counter crash | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 822 | 27400 | 10. Subscription pain + counter crash | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 823 | 27433 | 10. Subscription pain + counter crash | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 824 | 27467 | 10. Subscription pain + counter crash | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 825 | 27500 | 10. Subscription pain + counter crash | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 826 | 27533 | 10. Subscription pain + counter crash | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 827 | 27567 | 10. Subscription pain + counter crash | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 828 | 27600 | 10. Subscription pain + counter crash | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 829 | 27633 | 10. Subscription pain + counter crash | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 830 | 27667 | 10. Subscription pain + counter crash | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 831 | 27700 | 10. Subscription pain + counter crash | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 832 | 27733 | 10. Subscription pain + counter crash | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 833 | 27767 | 10. Subscription pain + counter crash | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 834 | 27800 | 10. Subscription pain + counter crash | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 835 | 27833 | 10. Subscription pain + counter crash | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 836 | 27867 | 10. Subscription pain + counter crash | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 837 | 27900 | 10. Subscription pain + counter crash | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 838 | 27933 | 10. Subscription pain + counter crash | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 839 | 27967 | 10. Subscription pain + counter crash | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 840 | 28000 | 10. Subscription pain + counter crash | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 841 | 28033 | 10. Subscription pain + counter crash | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 842 | 28067 | 10. Subscription pain + counter crash | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 843 | 28100 | 10. Subscription pain + counter crash | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 844 | 28133 | 10. Subscription pain + counter crash | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 845 | 28167 | 10. Subscription pain + counter crash | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 846 | 28200 | 10. Subscription pain + counter crash | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 847 | 28233 | 10. Subscription pain + counter crash | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 848 | 28267 | 10. Subscription pain + counter crash | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 849 | 28300 | 10. Subscription pain + counter crash | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 850 | 28333 | 10. Subscription pain + counter crash | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 851 | 28367 | 10. Subscription pain + counter crash | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 852 | 28400 | 10. Subscription pain + counter crash | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 853 | 28433 | 10. Subscription pain + counter crash | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 854 | 28467 | 10. Subscription pain + counter crash | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 855 | 28500 | 10. Subscription pain + counter crash | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 856 | 28533 | 10. Subscription pain + counter crash | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 857 | 28567 | 10. Subscription pain + counter crash | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 858 | 28600 | 10. Subscription pain + counter crash | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 859 | 28633 | 10. Subscription pain + counter crash | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 860 | 28667 | 10. Subscription pain + counter crash | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 861 | 28700 | 10. Subscription pain + counter crash | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 862 | 28733 | 10. Subscription pain + counter crash | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 863 | 28767 | 10. Subscription pain + counter crash | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 864 | 28800 | 10. Subscription pain + counter crash | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 865 | 28833 | 10. Subscription pain + counter crash | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 866 | 28867 | 10. Subscription pain + counter crash | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 867 | 28900 | 10. Subscription pain + counter crash | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 868 | 28933 | 10. Subscription pain + counter crash | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 869 | 28967 | 10. Subscription pain + counter crash | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 870 | 29000 | 10. Subscription pain + counter crash | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 871 | 29033 | 10. Subscription pain + counter crash | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 872 | 29067 | 10. Subscription pain + counter crash | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 873 | 29100 | 10. Subscription pain + counter crash | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 874 | 29133 | 10. Subscription pain + counter crash | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 875 | 29167 | 10. Subscription pain + counter crash | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 876 | 29200 | 10. Subscription pain + counter crash | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 877 | 29233 | 10. Subscription pain + counter crash | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 878 | 29267 | 10. Subscription pain + counter crash | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 879 | 29300 | 10. Subscription pain + counter crash | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 880 | 29333 | 10. Subscription pain + counter crash | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 881 | 29367 | 10. Subscription pain + counter crash | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 882 | 29400 | 10. Subscription pain + counter crash | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 883 | 29433 | 10. Subscription pain + counter crash | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 884 | 29467 | 10. Subscription pain + counter crash | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 885 | 29500 | 10. Subscription pain + counter crash | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 886 | 29533 | 10. Subscription pain + counter crash | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 887 | 29567 | 10. Subscription pain + counter crash | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 888 | 29600 | 10. Subscription pain + counter crash | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 889 | 29633 | 10. Subscription pain + counter crash | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 890 | 29667 | 10. Subscription pain + counter crash | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 891 | 29700 | 10. Subscription pain + counter crash | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 892 | 29733 | 10. Subscription pain + counter crash | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 893 | 29767 | 10. Subscription pain + counter crash | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 894 | 29800 | 10. Subscription pain + counter crash | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 895 | 29833 | 10. Subscription pain + counter crash | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 896 | 29867 | 10. Subscription pain + counter crash | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 897 | 29900 | 10. Subscription pain + counter crash | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 898 | 29933 | 10. Subscription pain + counter crash | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 899 | 29967 | 10. Subscription pain + counter crash | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 900 | 30000 | 11. Reviver demo | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 901 | 30033 | 11. Reviver demo | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 902 | 30067 | 11. Reviver demo | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 903 | 30100 | 11. Reviver demo | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 904 | 30133 | 11. Reviver demo | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 905 | 30167 | 11. Reviver demo | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 906 | 30200 | 11. Reviver demo | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 907 | 30233 | 11. Reviver demo | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 908 | 30267 | 11. Reviver demo | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 909 | 30300 | 11. Reviver demo | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 910 | 30333 | 11. Reviver demo | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 911 | 30367 | 11. Reviver demo | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 912 | 30400 | 11. Reviver demo | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 913 | 30433 | 11. Reviver demo | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 914 | 30467 | 11. Reviver demo | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 915 | 30500 | 11. Reviver demo | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 916 | 30533 | 11. Reviver demo | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 917 | 30567 | 11. Reviver demo | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 918 | 30600 | 11. Reviver demo | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 919 | 30633 | 11. Reviver demo | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 920 | 30667 | 11. Reviver demo | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 921 | 30700 | 11. Reviver demo | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 922 | 30733 | 11. Reviver demo | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 923 | 30767 | 11. Reviver demo | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 924 | 30800 | 11. Reviver demo | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 925 | 30833 | 11. Reviver demo | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 926 | 30867 | 11. Reviver demo | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 927 | 30900 | 11. Reviver demo | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 928 | 30933 | 11. Reviver demo | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 929 | 30967 | 11. Reviver demo | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 930 | 31000 | 11. Reviver demo | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 931 | 31033 | 11. Reviver demo | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 932 | 31067 | 11. Reviver demo | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 933 | 31100 | 11. Reviver demo | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 934 | 31133 | 11. Reviver demo | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 935 | 31167 | 11. Reviver demo | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 936 | 31200 | 11. Reviver demo | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 937 | 31233 | 11. Reviver demo | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 938 | 31267 | 11. Reviver demo | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 939 | 31300 | 11. Reviver demo | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 940 | 31333 | 11. Reviver demo | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 941 | 31367 | 11. Reviver demo | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 942 | 31400 | 11. Reviver demo | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 943 | 31433 | 11. Reviver demo | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 944 | 31467 | 11. Reviver demo | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 945 | 31500 | 11. Reviver demo | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 946 | 31533 | 11. Reviver demo | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 947 | 31567 | 11. Reviver demo | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 948 | 31600 | 11. Reviver demo | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 949 | 31633 | 11. Reviver demo | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 950 | 31667 | 11. Reviver demo | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 951 | 31700 | 11. Reviver demo | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 952 | 31733 | 11. Reviver demo | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 953 | 31767 | 11. Reviver demo | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 954 | 31800 | 11. Reviver demo | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 955 | 31833 | 11. Reviver demo | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 956 | 31867 | 11. Reviver demo | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 957 | 31900 | 11. Reviver demo | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 958 | 31933 | 11. Reviver demo | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 959 | 31967 | 11. Reviver demo | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 960 | 32000 | 11. Reviver demo | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 961 | 32033 | 11. Reviver demo | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 962 | 32067 | 11. Reviver demo | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 963 | 32100 | 11. Reviver demo | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 964 | 32133 | 11. Reviver demo | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 965 | 32167 | 11. Reviver demo | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 966 | 32200 | 11. Reviver demo | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 967 | 32233 | 11. Reviver demo | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 968 | 32267 | 11. Reviver demo | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 969 | 32300 | 11. Reviver demo | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 970 | 32333 | 11. Reviver demo | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 971 | 32367 | 11. Reviver demo | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 972 | 32400 | 11. Reviver demo | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 973 | 32433 | 11. Reviver demo | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 974 | 32467 | 11. Reviver demo | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 975 | 32500 | 11. Reviver demo | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 976 | 32533 | 11. Reviver demo | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 977 | 32567 | 11. Reviver demo | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 978 | 32600 | 11. Reviver demo | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 979 | 32633 | 11. Reviver demo | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 980 | 32667 | 11. Reviver demo | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 981 | 32700 | 11. Reviver demo | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 982 | 32733 | 11. Reviver demo | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 983 | 32767 | 11. Reviver demo | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 984 | 32800 | 11. Reviver demo | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 985 | 32833 | 11. Reviver demo | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 986 | 32867 | 11. Reviver demo | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 987 | 32900 | 11. Reviver demo | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 988 | 32933 | 11. Reviver demo | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 989 | 32967 | 11. Reviver demo | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 990 | 33000 | 11. Reviver demo | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 991 | 33033 | 11. Reviver demo | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 992 | 33067 | 11. Reviver demo | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 993 | 33100 | 11. Reviver demo | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 994 | 33133 | 11. Reviver demo | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 995 | 33167 | 11. Reviver demo | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 996 | 33200 | 11. Reviver demo | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 997 | 33233 | 11. Reviver demo | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 998 | 33267 | 11. Reviver demo | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 999 | 33300 | 11. Reviver demo | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1000 | 33333 | 11. Reviver demo | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1001 | 33367 | 11. Reviver demo | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1002 | 33400 | 11. Reviver demo | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1003 | 33433 | 11. Reviver demo | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1004 | 33467 | 11. Reviver demo | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1005 | 33500 | 11. Reviver demo | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1006 | 33533 | 11. Reviver demo | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1007 | 33567 | 11. Reviver demo | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1008 | 33600 | 11. Reviver demo | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1009 | 33633 | 11. Reviver demo | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1010 | 33667 | 11. Reviver demo | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1011 | 33700 | 11. Reviver demo | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1012 | 33733 | 11. Reviver demo | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1013 | 33767 | 11. Reviver demo | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1014 | 33800 | 11. Reviver demo | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1015 | 33833 | 11. Reviver demo | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1016 | 33867 | 11. Reviver demo | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1017 | 33900 | 11. Reviver demo | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1018 | 33933 | 11. Reviver demo | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1019 | 33967 | 11. Reviver demo | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1020 | 34000 | 11. Reviver demo | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1021 | 34033 | 11. Reviver demo | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1022 | 34067 | 11. Reviver demo | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1023 | 34100 | 11. Reviver demo | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1024 | 34133 | 11. Reviver demo | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1025 | 34167 | 11. Reviver demo | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1026 | 34200 | 11. Reviver demo | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1027 | 34233 | 11. Reviver demo | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1028 | 34267 | 11. Reviver demo | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1029 | 34300 | 11. Reviver demo | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1030 | 34333 | 11. Reviver demo | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1031 | 34367 | 11. Reviver demo | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1032 | 34400 | 11. Reviver demo | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1033 | 34433 | 11. Reviver demo | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1034 | 34467 | 11. Reviver demo | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1035 | 34500 | 11. Reviver demo | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1036 | 34533 | 11. Reviver demo | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1037 | 34567 | 11. Reviver demo | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1038 | 34600 | 11. Reviver demo | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1039 | 34633 | 11. Reviver demo | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1040 | 34667 | 11. Reviver demo | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1041 | 34700 | 11. Reviver demo | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1042 | 34733 | 11. Reviver demo | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1043 | 34767 | 11. Reviver demo | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1044 | 34800 | 11. Reviver demo | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1045 | 34833 | 11. Reviver demo | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1046 | 34867 | 11. Reviver demo | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1047 | 34900 | 11. Reviver demo | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1048 | 34933 | 11. Reviver demo | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1049 | 34967 | 11. Reviver demo | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1050 | 35000 | 11. Reviver demo | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1051 | 35033 | 11. Reviver demo | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1052 | 35067 | 11. Reviver demo | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1053 | 35100 | 11. Reviver demo | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1054 | 35133 | 11. Reviver demo | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1055 | 35167 | 11. Reviver demo | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1056 | 35200 | 11. Reviver demo | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1057 | 35233 | 11. Reviver demo | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1058 | 35267 | 11. Reviver demo | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1059 | 35300 | 11. Reviver demo | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1060 | 35333 | 11. Reviver demo | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1061 | 35367 | 11. Reviver demo | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1062 | 35400 | 11. Reviver demo | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1063 | 35433 | 11. Reviver demo | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1064 | 35467 | 11. Reviver demo | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1065 | 35500 | 11. Reviver demo | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1066 | 35533 | 11. Reviver demo | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1067 | 35567 | 11. Reviver demo | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1068 | 35600 | 11. Reviver demo | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1069 | 35633 | 11. Reviver demo | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1070 | 35667 | 11. Reviver demo | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1071 | 35700 | 11. Reviver demo | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1072 | 35733 | 11. Reviver demo | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1073 | 35767 | 11. Reviver demo | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1074 | 35800 | 11. Reviver demo | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1075 | 35833 | 11. Reviver demo | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1076 | 35867 | 11. Reviver demo | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1077 | 35900 | 11. Reviver demo | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1078 | 35933 | 11. Reviver demo | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1079 | 35967 | 11. Reviver demo | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1080 | 36000 | 12. Recovered + counter recovery | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1081 | 36033 | 12. Recovered + counter recovery | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1082 | 36067 | 12. Recovered + counter recovery | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1083 | 36100 | 12. Recovered + counter recovery | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1084 | 36133 | 12. Recovered + counter recovery | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1085 | 36167 | 12. Recovered + counter recovery | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1086 | 36200 | 12. Recovered + counter recovery | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1087 | 36233 | 12. Recovered + counter recovery | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1088 | 36267 | 12. Recovered + counter recovery | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1089 | 36300 | 12. Recovered + counter recovery | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1090 | 36333 | 12. Recovered + counter recovery | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1091 | 36367 | 12. Recovered + counter recovery | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1092 | 36400 | 12. Recovered + counter recovery | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1093 | 36433 | 12. Recovered + counter recovery | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1094 | 36467 | 12. Recovered + counter recovery | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1095 | 36500 | 12. Recovered + counter recovery | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1096 | 36533 | 12. Recovered + counter recovery | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1097 | 36567 | 12. Recovered + counter recovery | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1098 | 36600 | 12. Recovered + counter recovery | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1099 | 36633 | 12. Recovered + counter recovery | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1100 | 36667 | 12. Recovered + counter recovery | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1101 | 36700 | 12. Recovered + counter recovery | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1102 | 36733 | 12. Recovered + counter recovery | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1103 | 36767 | 12. Recovered + counter recovery | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1104 | 36800 | 12. Recovered + counter recovery | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1105 | 36833 | 12. Recovered + counter recovery | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1106 | 36867 | 12. Recovered + counter recovery | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1107 | 36900 | 12. Recovered + counter recovery | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1108 | 36933 | 12. Recovered + counter recovery | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1109 | 36967 | 12. Recovered + counter recovery | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1110 | 37000 | 12. Recovered + counter recovery | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1111 | 37033 | 12. Recovered + counter recovery | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1112 | 37067 | 12. Recovered + counter recovery | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1113 | 37100 | 12. Recovered + counter recovery | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1114 | 37133 | 12. Recovered + counter recovery | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1115 | 37167 | 12. Recovered + counter recovery | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1116 | 37200 | 12. Recovered + counter recovery | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1117 | 37233 | 12. Recovered + counter recovery | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1118 | 37267 | 12. Recovered + counter recovery | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1119 | 37300 | 12. Recovered + counter recovery | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1120 | 37333 | 12. Recovered + counter recovery | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1121 | 37367 | 12. Recovered + counter recovery | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1122 | 37400 | 12. Recovered + counter recovery | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1123 | 37433 | 12. Recovered + counter recovery | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1124 | 37467 | 12. Recovered + counter recovery | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1125 | 37500 | 12. Recovered + counter recovery | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1126 | 37533 | 12. Recovered + counter recovery | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1127 | 37567 | 12. Recovered + counter recovery | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1128 | 37600 | 12. Recovered + counter recovery | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1129 | 37633 | 12. Recovered + counter recovery | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1130 | 37667 | 12. Recovered + counter recovery | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1131 | 37700 | 12. Recovered + counter recovery | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1132 | 37733 | 12. Recovered + counter recovery | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1133 | 37767 | 12. Recovered + counter recovery | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1134 | 37800 | 12. Recovered + counter recovery | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1135 | 37833 | 12. Recovered + counter recovery | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1136 | 37867 | 12. Recovered + counter recovery | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1137 | 37900 | 12. Recovered + counter recovery | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1138 | 37933 | 12. Recovered + counter recovery | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1139 | 37967 | 12. Recovered + counter recovery | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1140 | 38000 | 12. Recovered + counter recovery | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1141 | 38033 | 12. Recovered + counter recovery | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1142 | 38067 | 12. Recovered + counter recovery | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1143 | 38100 | 12. Recovered + counter recovery | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1144 | 38133 | 12. Recovered + counter recovery | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1145 | 38167 | 12. Recovered + counter recovery | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1146 | 38200 | 12. Recovered + counter recovery | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1147 | 38233 | 12. Recovered + counter recovery | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1148 | 38267 | 12. Recovered + counter recovery | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1149 | 38300 | 12. Recovered + counter recovery | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1150 | 38333 | 12. Recovered + counter recovery | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1151 | 38367 | 12. Recovered + counter recovery | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1152 | 38400 | 12. Recovered + counter recovery | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1153 | 38433 | 12. Recovered + counter recovery | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1154 | 38467 | 12. Recovered + counter recovery | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1155 | 38500 | 12. Recovered + counter recovery | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1156 | 38533 | 12. Recovered + counter recovery | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1157 | 38567 | 12. Recovered + counter recovery | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1158 | 38600 | 12. Recovered + counter recovery | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1159 | 38633 | 12. Recovered + counter recovery | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1160 | 38667 | 12. Recovered + counter recovery | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1161 | 38700 | 12. Recovered + counter recovery | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1162 | 38733 | 12. Recovered + counter recovery | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1163 | 38767 | 12. Recovered + counter recovery | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1164 | 38800 | 12. Recovered + counter recovery | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1165 | 38833 | 12. Recovered + counter recovery | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1166 | 38867 | 12. Recovered + counter recovery | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1167 | 38900 | 12. Recovered + counter recovery | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1168 | 38933 | 12. Recovered + counter recovery | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1169 | 38967 | 12. Recovered + counter recovery | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1170 | 39000 | 12. Recovered + counter recovery | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1171 | 39033 | 12. Recovered + counter recovery | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1172 | 39067 | 12. Recovered + counter recovery | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1173 | 39100 | 12. Recovered + counter recovery | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1174 | 39133 | 12. Recovered + counter recovery | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1175 | 39167 | 12. Recovered + counter recovery | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1176 | 39200 | 12. Recovered + counter recovery | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1177 | 39233 | 12. Recovered + counter recovery | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1178 | 39267 | 12. Recovered + counter recovery | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1179 | 39300 | 12. Recovered + counter recovery | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1180 | 39333 | 12. Recovered + counter recovery | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1181 | 39367 | 12. Recovered + counter recovery | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1182 | 39400 | 12. Recovered + counter recovery | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1183 | 39433 | 12. Recovered + counter recovery | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1184 | 39467 | 12. Recovered + counter recovery | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1185 | 39500 | 12. Recovered + counter recovery | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1186 | 39533 | 12. Recovered + counter recovery | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1187 | 39567 | 12. Recovered + counter recovery | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1188 | 39600 | 12. Recovered + counter recovery | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1189 | 39633 | 12. Recovered + counter recovery | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1190 | 39667 | 12. Recovered + counter recovery | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1191 | 39700 | 12. Recovered + counter recovery | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1192 | 39733 | 12. Recovered + counter recovery | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1193 | 39767 | 12. Recovered + counter recovery | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1194 | 39800 | 12. Recovered + counter recovery | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1195 | 39833 | 12. Recovered + counter recovery | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1196 | 39867 | 12. Recovered + counter recovery | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1197 | 39900 | 12. Recovered + counter recovery | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1198 | 39933 | 12. Recovered + counter recovery | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1199 | 39967 | 12. Recovered + counter recovery | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1200 | 40000 | 12. Recovered + counter recovery | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1201 | 40033 | 12. Recovered + counter recovery | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1202 | 40067 | 12. Recovered + counter recovery | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1203 | 40100 | 12. Recovered + counter recovery | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1204 | 40133 | 12. Recovered + counter recovery | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1205 | 40167 | 12. Recovered + counter recovery | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1206 | 40200 | 12. Recovered + counter recovery | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1207 | 40233 | 12. Recovered + counter recovery | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1208 | 40267 | 12. Recovered + counter recovery | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1209 | 40300 | 12. Recovered + counter recovery | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1210 | 40333 | 12. Recovered + counter recovery | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1211 | 40367 | 12. Recovered + counter recovery | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1212 | 40400 | 12. Recovered + counter recovery | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1213 | 40433 | 12. Recovered + counter recovery | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1214 | 40467 | 12. Recovered + counter recovery | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1215 | 40500 | 12. Recovered + counter recovery | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1216 | 40533 | 12. Recovered + counter recovery | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1217 | 40567 | 12. Recovered + counter recovery | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1218 | 40600 | 12. Recovered + counter recovery | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1219 | 40633 | 12. Recovered + counter recovery | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1220 | 40667 | 12. Recovered + counter recovery | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1221 | 40700 | 12. Recovered + counter recovery | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1222 | 40733 | 12. Recovered + counter recovery | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1223 | 40767 | 12. Recovered + counter recovery | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1224 | 40800 | 12. Recovered + counter recovery | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1225 | 40833 | 12. Recovered + counter recovery | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1226 | 40867 | 12. Recovered + counter recovery | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1227 | 40900 | 12. Recovered + counter recovery | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1228 | 40933 | 12. Recovered + counter recovery | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1229 | 40967 | 12. Recovered + counter recovery | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1230 | 41000 | 12. Recovered + counter recovery | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1231 | 41033 | 12. Recovered + counter recovery | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1232 | 41067 | 12. Recovered + counter recovery | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1233 | 41100 | 12. Recovered + counter recovery | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1234 | 41133 | 12. Recovered + counter recovery | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1235 | 41167 | 12. Recovered + counter recovery | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1236 | 41200 | 12. Recovered + counter recovery | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1237 | 41233 | 12. Recovered + counter recovery | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1238 | 41267 | 12. Recovered + counter recovery | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1239 | 41300 | 12. Recovered + counter recovery | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1240 | 41333 | 12. Recovered + counter recovery | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1241 | 41367 | 12. Recovered + counter recovery | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1242 | 41400 | 12. Recovered + counter recovery | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1243 | 41433 | 12. Recovered + counter recovery | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1244 | 41467 | 12. Recovered + counter recovery | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1245 | 41500 | 12. Recovered + counter recovery | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1246 | 41533 | 12. Recovered + counter recovery | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1247 | 41567 | 12. Recovered + counter recovery | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1248 | 41600 | 12. Recovered + counter recovery | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1249 | 41633 | 12. Recovered + counter recovery | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1250 | 41667 | 12. Recovered + counter recovery | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1251 | 41700 | 12. Recovered + counter recovery | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1252 | 41733 | 12. Recovered + counter recovery | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1253 | 41767 | 12. Recovered + counter recovery | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1254 | 41800 | 12. Recovered + counter recovery | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1255 | 41833 | 12. Recovered + counter recovery | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1256 | 41867 | 12. Recovered + counter recovery | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1257 | 41900 | 12. Recovered + counter recovery | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1258 | 41933 | 12. Recovered + counter recovery | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1259 | 41967 | 12. Recovered + counter recovery | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1260 | 42000 | 13. CTA line shape wipe | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1261 | 42033 | 13. CTA line shape wipe | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1262 | 42067 | 13. CTA line shape wipe | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1263 | 42100 | 13. CTA line shape wipe | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1264 | 42133 | 13. CTA line shape wipe | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1265 | 42167 | 13. CTA line shape wipe | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1266 | 42200 | 13. CTA line shape wipe | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1267 | 42233 | 13. CTA line shape wipe | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1268 | 42267 | 13. CTA line shape wipe | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1269 | 42300 | 13. CTA line shape wipe | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1270 | 42333 | 13. CTA line shape wipe | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1271 | 42367 | 13. CTA line shape wipe | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1272 | 42400 | 13. CTA line shape wipe | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1273 | 42433 | 13. CTA line shape wipe | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1274 | 42467 | 13. CTA line shape wipe | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1275 | 42500 | 13. CTA line shape wipe | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1276 | 42533 | 13. CTA line shape wipe | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1277 | 42567 | 13. CTA line shape wipe | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1278 | 42600 | 13. CTA line shape wipe | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1279 | 42633 | 13. CTA line shape wipe | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1280 | 42667 | 13. CTA line shape wipe | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1281 | 42700 | 13. CTA line shape wipe | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1282 | 42733 | 13. CTA line shape wipe | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1283 | 42767 | 13. CTA line shape wipe | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1284 | 42800 | 13. CTA line shape wipe | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1285 | 42833 | 13. CTA line shape wipe | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1286 | 42867 | 13. CTA line shape wipe | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1287 | 42900 | 13. CTA line shape wipe | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1288 | 42933 | 13. CTA line shape wipe | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1289 | 42967 | 13. CTA line shape wipe | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1290 | 43000 | 13. CTA line shape wipe | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1291 | 43033 | 13. CTA line shape wipe | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1292 | 43067 | 13. CTA line shape wipe | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1293 | 43100 | 13. CTA line shape wipe | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1294 | 43133 | 13. CTA line shape wipe | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1295 | 43167 | 13. CTA line shape wipe | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1296 | 43200 | 13. CTA line shape wipe | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1297 | 43233 | 13. CTA line shape wipe | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1298 | 43267 | 13. CTA line shape wipe | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1299 | 43300 | 13. CTA line shape wipe | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1300 | 43333 | 13. CTA line shape wipe | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1301 | 43367 | 13. CTA line shape wipe | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1302 | 43400 | 13. CTA line shape wipe | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1303 | 43433 | 13. CTA line shape wipe | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1304 | 43467 | 13. CTA line shape wipe | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1305 | 43500 | 13. CTA line shape wipe | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1306 | 43533 | 13. CTA line shape wipe | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1307 | 43567 | 13. CTA line shape wipe | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1308 | 43600 | 13. CTA line shape wipe | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1309 | 43633 | 13. CTA line shape wipe | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1310 | 43667 | 13. CTA line shape wipe | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1311 | 43700 | 13. CTA line shape wipe | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1312 | 43733 | 13. CTA line shape wipe | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1313 | 43767 | 13. CTA line shape wipe | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1314 | 43800 | 13. CTA line shape wipe | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1315 | 43833 | 13. CTA line shape wipe | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1316 | 43867 | 13. CTA line shape wipe | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1317 | 43900 | 13. CTA line shape wipe | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1318 | 43933 | 13. CTA line shape wipe | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1319 | 43967 | 13. CTA line shape wipe | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1320 | 44000 | 13. CTA line shape wipe | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1321 | 44033 | 13. CTA line shape wipe | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1322 | 44067 | 13. CTA line shape wipe | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1323 | 44100 | 13. CTA line shape wipe | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1324 | 44133 | 13. CTA line shape wipe | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1325 | 44167 | 13. CTA line shape wipe | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1326 | 44200 | 13. CTA line shape wipe | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1327 | 44233 | 13. CTA line shape wipe | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1328 | 44267 | 13. CTA line shape wipe | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1329 | 44300 | 13. CTA line shape wipe | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1330 | 44333 | 13. CTA line shape wipe | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1331 | 44367 | 13. CTA line shape wipe | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1332 | 44400 | 13. CTA line shape wipe | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1333 | 44433 | 13. CTA line shape wipe | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1334 | 44467 | 13. CTA line shape wipe | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1335 | 44500 | 13. CTA line shape wipe | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1336 | 44533 | 13. CTA line shape wipe | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1337 | 44567 | 13. CTA line shape wipe | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1338 | 44600 | 13. CTA line shape wipe | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1339 | 44633 | 13. CTA line shape wipe | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1340 | 44667 | 13. CTA line shape wipe | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1341 | 44700 | 13. CTA line shape wipe | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1342 | 44733 | 13. CTA line shape wipe | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1343 | 44767 | 13. CTA line shape wipe | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1344 | 44800 | 13. CTA line shape wipe | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1345 | 44833 | 13. CTA line shape wipe | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1346 | 44867 | 13. CTA line shape wipe | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1347 | 44900 | 13. CTA line shape wipe | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1348 | 44933 | 13. CTA line shape wipe | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1349 | 44967 | 13. CTA line shape wipe | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1350 | 45000 | 13. CTA line shape wipe | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1351 | 45033 | 13. CTA line shape wipe | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1352 | 45067 | 13. CTA line shape wipe | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1353 | 45100 | 13. CTA line shape wipe | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1354 | 45133 | 13. CTA line shape wipe | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1355 | 45167 | 13. CTA line shape wipe | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1356 | 45200 | 13. CTA line shape wipe | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1357 | 45233 | 13. CTA line shape wipe | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1358 | 45267 | 13. CTA line shape wipe | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1359 | 45300 | 13. CTA line shape wipe | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1360 | 45333 | 13. CTA line shape wipe | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1361 | 45367 | 13. CTA line shape wipe | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1362 | 45400 | 13. CTA line shape wipe | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1363 | 45433 | 13. CTA line shape wipe | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1364 | 45467 | 13. CTA line shape wipe | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1365 | 45500 | 13. CTA line shape wipe | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1366 | 45533 | 13. CTA line shape wipe | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1367 | 45567 | 13. CTA line shape wipe | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1368 | 45600 | 13. CTA line shape wipe | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1369 | 45633 | 13. CTA line shape wipe | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1370 | 45667 | 13. CTA line shape wipe | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1371 | 45700 | 13. CTA line shape wipe | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1372 | 45733 | 13. CTA line shape wipe | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1373 | 45767 | 13. CTA line shape wipe | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1374 | 45800 | 13. CTA line shape wipe | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1375 | 45833 | 13. CTA line shape wipe | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1376 | 45867 | 13. CTA line shape wipe | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1377 | 45900 | 13. CTA line shape wipe | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1378 | 45933 | 13. CTA line shape wipe | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1379 | 45967 | 13. CTA line shape wipe | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1380 | 46000 | 14. Lockup | entrance | 0% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1381 | 46033 | 14. Lockup | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1382 | 46067 | 14. Lockup | entrance | 1% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1383 | 46100 | 14. Lockup | entrance | 2% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1384 | 46133 | 14. Lockup | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1385 | 46167 | 14. Lockup | entrance | 3% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1386 | 46200 | 14. Lockup | entrance | 4% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1387 | 46233 | 14. Lockup | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1388 | 46267 | 14. Lockup | entrance | 5% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1389 | 46300 | 14. Lockup | entrance | 6% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1390 | 46333 | 14. Lockup | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1391 | 46367 | 14. Lockup | entrance | 7% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1392 | 46400 | 14. Lockup | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1393 | 46433 | 14. Lockup | entrance | 8% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1394 | 46467 | 14. Lockup | entrance | 9% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1395 | 46500 | 14. Lockup | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1396 | 46533 | 14. Lockup | entrance | 10% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1397 | 46567 | 14. Lockup | entrance | 11% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1398 | 46600 | 14. Lockup | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1399 | 46633 | 14. Lockup | entrance | 12% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1400 | 46667 | 14. Lockup | entrance | 13% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1401 | 46700 | 14. Lockup | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1402 | 46733 | 14. Lockup | entrance | 14% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1403 | 46767 | 14. Lockup | entrance | 15% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1404 | 46800 | 14. Lockup | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1405 | 46833 | 14. Lockup | entrance | 16% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1406 | 46867 | 14. Lockup | entrance | 17% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1407 | 46900 | 14. Lockup | entrance | 18% | spike (ease-out) | blue 3D cursor for the whole film; logo morphs into cursor |
| 1408 | 46933 | 14. Lockup | develop/hold | 18% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1409 | 46967 | 14. Lockup | develop/hold | 19% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1410 | 47000 | 14. Lockup | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1411 | 47033 | 14. Lockup | develop/hold | 20% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1412 | 47067 | 14. Lockup | develop/hold | 21% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1413 | 47100 | 14. Lockup | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1414 | 47133 | 14. Lockup | develop/hold | 22% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1415 | 47167 | 14. Lockup | develop/hold | 23% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1416 | 47200 | 14. Lockup | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1417 | 47233 | 14. Lockup | develop/hold | 24% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1418 | 47267 | 14. Lockup | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1419 | 47300 | 14. Lockup | develop/hold | 25% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1420 | 47333 | 14. Lockup | develop/hold | 26% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1421 | 47367 | 14. Lockup | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1422 | 47400 | 14. Lockup | develop/hold | 27% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1423 | 47433 | 14. Lockup | develop/hold | 28% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1424 | 47467 | 14. Lockup | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1425 | 47500 | 14. Lockup | develop/hold | 29% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1426 | 47533 | 14. Lockup | develop/hold | 30% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1427 | 47567 | 14. Lockup | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1428 | 47600 | 14. Lockup | develop/hold | 31% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1429 | 47633 | 14. Lockup | develop/hold | 32% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1430 | 47667 | 14. Lockup | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1431 | 47700 | 14. Lockup | develop/hold | 33% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1432 | 47733 | 14. Lockup | develop/hold | 34% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1433 | 47767 | 14. Lockup | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1434 | 47800 | 14. Lockup | develop/hold | 35% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1435 | 47833 | 14. Lockup | develop/hold | 36% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1436 | 47867 | 14. Lockup | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1437 | 47900 | 14. Lockup | develop/hold | 37% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1438 | 47933 | 14. Lockup | develop/hold | 38% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1439 | 47967 | 14. Lockup | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1440 | 48000 | 14. Lockup | develop/hold | 39% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1441 | 48033 | 14. Lockup | develop/hold | 40% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1442 | 48067 | 14. Lockup | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1443 | 48100 | 14. Lockup | develop/hold | 41% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1444 | 48133 | 14. Lockup | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1445 | 48167 | 14. Lockup | develop/hold | 42% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1446 | 48200 | 14. Lockup | develop/hold | 43% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1447 | 48233 | 14. Lockup | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1448 | 48267 | 14. Lockup | develop/hold | 44% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1449 | 48300 | 14. Lockup | develop/hold | 45% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1450 | 48333 | 14. Lockup | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1451 | 48367 | 14. Lockup | develop/hold | 46% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1452 | 48400 | 14. Lockup | develop/hold | 47% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1453 | 48433 | 14. Lockup | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1454 | 48467 | 14. Lockup | develop/hold | 48% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1455 | 48500 | 14. Lockup | develop/hold | 49% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1456 | 48533 | 14. Lockup | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1457 | 48567 | 14. Lockup | develop/hold | 50% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1458 | 48600 | 14. Lockup | develop/hold | 51% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1459 | 48633 | 14. Lockup | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1460 | 48667 | 14. Lockup | develop/hold | 52% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1461 | 48700 | 14. Lockup | develop/hold | 53% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1462 | 48733 | 14. Lockup | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1463 | 48767 | 14. Lockup | develop/hold | 54% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1464 | 48800 | 14. Lockup | develop/hold | 55% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1465 | 48833 | 14. Lockup | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1466 | 48867 | 14. Lockup | develop/hold | 56% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1467 | 48900 | 14. Lockup | develop/hold | 57% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1468 | 48933 | 14. Lockup | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1469 | 48967 | 14. Lockup | develop/hold | 58% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1470 | 49000 | 14. Lockup | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1471 | 49033 | 14. Lockup | develop/hold | 59% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1472 | 49067 | 14. Lockup | develop/hold | 60% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1473 | 49100 | 14. Lockup | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1474 | 49133 | 14. Lockup | develop/hold | 61% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1475 | 49167 | 14. Lockup | develop/hold | 62% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1476 | 49200 | 14. Lockup | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1477 | 49233 | 14. Lockup | develop/hold | 63% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1478 | 49267 | 14. Lockup | develop/hold | 64% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1479 | 49300 | 14. Lockup | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1480 | 49333 | 14. Lockup | develop/hold | 65% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1481 | 49367 | 14. Lockup | develop/hold | 66% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1482 | 49400 | 14. Lockup | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1483 | 49433 | 14. Lockup | develop/hold | 67% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1484 | 49467 | 14. Lockup | develop/hold | 68% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1485 | 49500 | 14. Lockup | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1486 | 49533 | 14. Lockup | develop/hold | 69% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1487 | 49567 | 14. Lockup | develop/hold | 70% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1488 | 49600 | 14. Lockup | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1489 | 49633 | 14. Lockup | develop/hold | 71% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1490 | 49667 | 14. Lockup | develop/hold | 72% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1491 | 49700 | 14. Lockup | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1492 | 49733 | 14. Lockup | develop/hold | 73% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1493 | 49767 | 14. Lockup | develop/hold | 74% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1494 | 49800 | 14. Lockup | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1495 | 49833 | 14. Lockup | develop/hold | 75% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1496 | 49867 | 14. Lockup | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1497 | 49900 | 14. Lockup | develop/hold | 76% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1498 | 49933 | 14. Lockup | develop/hold | 77% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1499 | 49967 | 14. Lockup | develop/hold | 78% | drift/hold | blue 3D cursor for the whole film; logo morphs into cursor |
| 1500 | 50000 | 14. Lockup | payoff/settle | 78% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1501 | 50033 | 14. Lockup | payoff/settle | 79% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1502 | 50067 | 14. Lockup | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1503 | 50100 | 14. Lockup | payoff/settle | 80% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1504 | 50133 | 14. Lockup | payoff/settle | 81% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1505 | 50167 | 14. Lockup | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1506 | 50200 | 14. Lockup | payoff/settle | 82% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1507 | 50233 | 14. Lockup | payoff/settle | 83% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1508 | 50267 | 14. Lockup | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1509 | 50300 | 14. Lockup | payoff/settle | 84% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1510 | 50333 | 14. Lockup | payoff/settle | 85% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1511 | 50367 | 14. Lockup | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1512 | 50400 | 14. Lockup | payoff/settle | 86% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1513 | 50433 | 14. Lockup | payoff/settle | 87% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1514 | 50467 | 14. Lockup | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1515 | 50500 | 14. Lockup | payoff/settle | 88% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1516 | 50533 | 14. Lockup | payoff/settle | 89% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1517 | 50567 | 14. Lockup | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1518 | 50600 | 14. Lockup | payoff/settle | 90% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1519 | 50633 | 14. Lockup | payoff/settle | 91% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1520 | 50667 | 14. Lockup | payoff/settle | 92% | settle | blue 3D cursor for the whole film; logo morphs into cursor |
| 1521 | 50700 | 14. Lockup | exit/overlap | 92% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1522 | 50733 | 14. Lockup | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1523 | 50767 | 14. Lockup | exit/overlap | 93% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1524 | 50800 | 14. Lockup | exit/overlap | 94% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1525 | 50833 | 14. Lockup | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1526 | 50867 | 14. Lockup | exit/overlap | 95% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1527 | 50900 | 14. Lockup | exit/overlap | 96% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1528 | 50933 | 14. Lockup | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1529 | 50967 | 14. Lockup | exit/overlap | 97% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1530 | 51000 | 14. Lockup | exit/overlap | 98% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1531 | 51033 | 14. Lockup | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1532 | 51067 | 14. Lockup | exit/overlap | 99% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |
| 1533 | 51100 | 14. Lockup | exit/overlap | 100% | exit fast + overlap | blue 3D cursor for the whole film; logo morphs into cursor |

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

