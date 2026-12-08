# Camera language — deep reference

*Part of `docs/deep/`. Companion to `docs/08-camera-depth-overlays.md`.*

## Calm camera, energetic objects

The camera is the adult in the room. Objects pop, morph and collapse; the camera
pushes, pulls, pans and orbits slowly (power2/3.inOut), dives to a click target,
pulls back to reveal the system. Whip (~270 ms, blur peak mid-move) is punctuation,
used like an exclamation mark: once or twice, never as default transport.

Micro-drift during holds (scale 1→1.01–1.02 over the hold, or 4–10 px pan) keeps the
frame alive without adding information. Dead still is reserved for the one-word
confidence hold and final lockup, where stillness is the statement.

## Moves and their meanings

**Push-in** = attention, intimacy, 'look closer'. **Pull-back** = context, system,
'see the whole'. **Pan** = reading, journey, following. **Orbit** = dimensionality,
premium object worship. **Dive** (push + scale-through) = entering the product world.
**Tracking** = accompanying the protagonist. **Whip** = shock, chapter break, comedy.
**Static + object motion** = confidence; the product performs, camera trusts it.

## UI planes in 3D

Perspective ~1200 px. Planes enter rotationY −15..−35°, rotationX 8–18°, correct to
front during push; cards lift toward camera stagger 100–200 ms; exit past camera with
blur. Readability rule: text-bearing planes correct to ≤6° before their text must be
read. Tilt is entrance theatre, not reading position.

## Depth layers and parallax

Background glow/rings/ghost type (0.85×) → UI (1×) → callouts/cursor (1.05×) →
foreground icons (1.15×). Parallax factors are relative travel during camera moves.
Blurred background UI gives depth without full 3D; foreground blur frames the hero.

## Focal length feeling (2D equivalent)

In CSS/GSAP terms, perspective value is the lens: 600–900 px = wide-angle drama
(strong distortion, edges stretch), 1000–1400 px = normal premium, 1600–2400 px =
telephoto calm (flat, graphic). Choose per film, not per scene, or depth language
changes accent mid-sentence.

## Perspective / lens table

| CSS perspective | Equivalent FOV | Feeling | Note |
| --- | --- | --- | --- |
| 500 px | 125° horizontal @1920 wide | wide drama | 2.00× distortion index |
| 700 px | 108° horizontal @1920 wide | wide drama | 1.43× distortion index |
| 900 px | 94° horizontal @1920 wide | normal premium | 1.11× distortion index |
| 1200 px | 77° horizontal @1920 wide | normal premium | 0.83× distortion index |
| 1600 px | 62° horizontal @1920 wide | telephoto calm | 0.62× distortion index |
| 2000 px | 51° horizontal @1920 wide | telephoto calm | 0.50× distortion index |
| 2800 px | 38° horizontal @1920 wide | telephoto calm | 0.36× distortion index |

## Rotation readability

| rotationY | Apparent width | Text rule |
| --- | --- | --- |
| 0° | 100% apparent width | readable |
| 5° | 100% apparent width | readable |
| 10° | 98% apparent width | titles only |
| 15° | 97% apparent width | titles only |
| 20° | 94% apparent width | texture/shape only |
| 25° | 91% apparent width | texture/shape only |
| 30° | 87% apparent width | texture/shape only |
| 35° | 82% apparent width | texture/shape only |
| 40° | 77% apparent width | texture/shape only |
| 45° | 71% apparent width | texture/shape only |

## Move catalogue with ms specs

| Move | Duration | Easing | Distance/scale | Meaning |
| --- | --- | --- | --- | --- |
| Slow push | 1600–3200 ms | power2.inOut | scale 1→1.08–1.18 | Attention |
| Pull-back reveal | 1400–2600 ms | power3.inOut | scale 1.15→1 / planes assemble | System/context |
| Pan (sentence) | ~1600 ms | power2.inOut | 300–700 px | Reading/journey |
| Orbit | 2000–4000 ms | sine.inOut | rotationY ±12–24° | Dimensionality |
| Dive to click | 700–1200 ms | power3.inOut | scale →1.6 on target | Enter detail |
| Scale-through | 600–1000 ms | expo.inOut | scale 1→8–14 + blur | World change |
| Whip | ~270 ms | power3.inOut + blur | full frame travel | Punctuation |
| Micro-drift | hold length | sine.inOut | scale +1–2% | Alive hold |
| Tracking protagonist | beat length | power2.inOut | match object, lag 80–120 ms | Accompany |

## Parallax travel calculator

| Camera travel | BG 0.7× | BG 0.85× | UI 1× | Callout 1.05× | FG 1.15× | FG 1.3× |
| --- | --- | --- | --- | --- | --- | --- |
| 60 px camera | 42 px | 51 px | 60 px | 63 px | 69 px | 78 px |
| 120 px camera | 84 px | 102 px | 120 px | 126 px | 138 px | 156 px |
| 240 px camera | 168 px | 204 px | 240 px | 252 px | 276 px | 312 px |
| 420 px camera | 294 px | 357 px | 420 px | 441 px | 483 px | 546 px |
| 700 px camera | 490 px | 595 px | 700 px | 735 px | 805 px | 910 px |

## Push-in scale and legibility

| Scale | 30 px text becomes | Visible stage area | Move class |
| --- | --- | --- | --- |
| scale 1.04 | 31 px body equiv | 1846×1038 visible stage | micro-drift |
| scale 1.08 | 32 px body equiv | 1778×1000 visible stage | push |
| scale 1.12 | 34 px body equiv | 1714×964 visible stage | push |
| scale 1.18 | 35 px body equiv | 1627×915 visible stage | push |
| scale 1.3 | 39 px body equiv | 1477×831 visible stage | push |
| scale 1.5 | 45 px body equiv | 1280×720 visible stage | dive |
| scale 2.0 | 60 px body equiv | 960×540 visible stage | dive |
| scale 3.0 | 90 px body equiv | 640×360 visible stage | scale-through |

## Camera timing frames

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 270 ms | 6.5 (6) | 6.8 (7) | 8.1 (8) | 16.2 (16) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1200 ms | 28.8 (29) | 30.0 (30) | 36.0 (36) | 72.0 (72) |
| 1600 ms | 38.4 (38) | 40.0 (40) | 48.0 (48) | 96.0 (96) |
| 2400 ms | 57.6 (58) | 60.0 (60) | 72.0 (72) | 144.0 (144) |
| 3200 ms | 76.8 (77) | 80.0 (80) | 96.0 (96) | 192.0 (192) |
| 4000 ms | 96.0 (96) | 100.0 (100) | 120.0 (120) | 240.0 (240) |

## Mistakes

| Mistake | Why | Fix |
| --- | --- | --- |
| Camera + objects both frantic | No hierarchy, nausea | Calm camera, energetic objects |
| Whip as transport | Punctuation everywhere = shouting | Whip 1–2× per film; morph/overlap elsewhere |
| Text read at 25° tilt | Distorted, unreadable | Correct to ≤6° before reading |
| Perspective changes per scene | Depth language inconsistent | One lens per film |
| Dead-still holds everywhere | Frame feels frozen/broken | Micro-drift except confidence/lockup stillness |
| Orbit + spin + pan combined | Motion sickness | One axis per move; horizon level |


## Appendix — Camera sequence plans by runtime and context

### Hook→demo in a 6 s film

Static chaos → push to protagonist → dive to UI → dock. Camera budget ≈2.1 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 405 ms | power2.inOut | 12 frames @30fps |
| Push-in | 810 ms | power2.inOut | 24 frames @30fps |
| Dive/travel | 405 ms | power2.inOut | 12 frames @30fps |
| Dock + hold | 495 ms | sine.inOut | 15 frames @30fps |
| Pull-back reveal | 720 ms | power2.inOut | 22 frames @30fps |
| Micro-drift hold | 630 ms | sine.inOut | 19 frames @30fps |

### Hook→demo in a 15 s film

Static chaos → push to protagonist → dive to UI → dock. Camera budget ≈5.2 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 562 ms | power2.inOut | 17 frames @30fps |
| Push-in | 1125 ms | power2.inOut | 34 frames @30fps |
| Dive/travel | 562 ms | power2.inOut | 17 frames @30fps |
| Dock + hold | 688 ms | sine.inOut | 21 frames @30fps |
| Pull-back reveal | 1000 ms | power2.inOut | 30 frames @30fps |
| Micro-drift hold | 875 ms | sine.inOut | 26 frames @30fps |

### Hook→demo in a 24 s film

Static chaos → push to protagonist → dive to UI → dock. Camera budget ≈8.4 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 900 ms | power2.inOut | 27 frames @30fps |
| Push-in | 1800 ms | power2.inOut | 54 frames @30fps |
| Dive/travel | 900 ms | power2.inOut | 27 frames @30fps |
| Dock + hold | 1100 ms | sine.inOut | 33 frames @30fps |
| Pull-back reveal | 1600 ms | power2.inOut | 48 frames @30fps |
| Micro-drift hold | 1400 ms | sine.inOut | 42 frames @30fps |

### Hook→demo in a 30 s film

Static chaos → push to protagonist → dive to UI → dock. Camera budget ≈10.5 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1125 ms | power2.inOut | 34 frames @30fps |
| Push-in | 2250 ms | power2.inOut | 68 frames @30fps |
| Dive/travel | 1125 ms | power2.inOut | 34 frames @30fps |
| Dock + hold | 1375 ms | sine.inOut | 41 frames @30fps |
| Pull-back reveal | 2000 ms | power2.inOut | 60 frames @30fps |
| Micro-drift hold | 1750 ms | sine.inOut | 52 frames @30fps |

### Hook→demo in a 60 s film

Static chaos → push to protagonist → dive to UI → dock. Camera budget ≈21.0 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1440 ms | power2.inOut | 43 frames @30fps |
| Push-in | 2880 ms | power2.inOut | 86 frames @30fps |
| Dive/travel | 1440 ms | power2.inOut | 43 frames @30fps |
| Dock + hold | 1760 ms | sine.inOut | 53 frames @30fps |
| Pull-back reveal | 2560 ms | power2.inOut | 77 frames @30fps |
| Micro-drift hold | 2240 ms | sine.inOut | 67 frames @30fps |

### Demo→proof in a 6 s film

Track cursor → dive to click target → pull-back reveal result. Camera budget ≈2.1 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 405 ms | power2.inOut | 12 frames @30fps |
| Push-in | 810 ms | power2.inOut | 24 frames @30fps |
| Dive/travel | 405 ms | power2.inOut | 12 frames @30fps |
| Dock + hold | 495 ms | sine.inOut | 15 frames @30fps |
| Pull-back reveal | 720 ms | power2.inOut | 22 frames @30fps |
| Micro-drift hold | 630 ms | sine.inOut | 19 frames @30fps |

### Demo→proof in a 15 s film

Track cursor → dive to click target → pull-back reveal result. Camera budget ≈5.2 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 562 ms | power2.inOut | 17 frames @30fps |
| Push-in | 1125 ms | power2.inOut | 34 frames @30fps |
| Dive/travel | 562 ms | power2.inOut | 17 frames @30fps |
| Dock + hold | 688 ms | sine.inOut | 21 frames @30fps |
| Pull-back reveal | 1000 ms | power2.inOut | 30 frames @30fps |
| Micro-drift hold | 875 ms | sine.inOut | 26 frames @30fps |

### Demo→proof in a 24 s film

Track cursor → dive to click target → pull-back reveal result. Camera budget ≈8.4 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 900 ms | power2.inOut | 27 frames @30fps |
| Push-in | 1800 ms | power2.inOut | 54 frames @30fps |
| Dive/travel | 900 ms | power2.inOut | 27 frames @30fps |
| Dock + hold | 1100 ms | sine.inOut | 33 frames @30fps |
| Pull-back reveal | 1600 ms | power2.inOut | 48 frames @30fps |
| Micro-drift hold | 1400 ms | sine.inOut | 42 frames @30fps |

### Demo→proof in a 30 s film

Track cursor → dive to click target → pull-back reveal result. Camera budget ≈10.5 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1125 ms | power2.inOut | 34 frames @30fps |
| Push-in | 2250 ms | power2.inOut | 68 frames @30fps |
| Dive/travel | 1125 ms | power2.inOut | 34 frames @30fps |
| Dock + hold | 1375 ms | sine.inOut | 41 frames @30fps |
| Pull-back reveal | 2000 ms | power2.inOut | 60 frames @30fps |
| Micro-drift hold | 1750 ms | sine.inOut | 52 frames @30fps |

### Demo→proof in a 60 s film

Track cursor → dive to click target → pull-back reveal result. Camera budget ≈21.0 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1440 ms | power2.inOut | 43 frames @30fps |
| Push-in | 2880 ms | power2.inOut | 86 frames @30fps |
| Dive/travel | 1440 ms | power2.inOut | 43 frames @30fps |
| Dock + hold | 1760 ms | sine.inOut | 53 frames @30fps |
| Pull-back reveal | 2560 ms | power2.inOut | 77 frames @30fps |
| Micro-drift hold | 2240 ms | sine.inOut | 67 frames @30fps |

### Chapter break in a 6 s film

Whip or giant-type pan → settle static → push into next UI. Camera budget ≈2.1 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 405 ms | power2.inOut | 12 frames @30fps |
| Push-in | 810 ms | power2.inOut | 24 frames @30fps |
| Dive/travel | 405 ms | power2.inOut | 12 frames @30fps |
| Dock + hold | 495 ms | sine.inOut | 15 frames @30fps |
| Pull-back reveal | 720 ms | power2.inOut | 22 frames @30fps |
| Micro-drift hold | 630 ms | sine.inOut | 19 frames @30fps |

### Chapter break in a 15 s film

Whip or giant-type pan → settle static → push into next UI. Camera budget ≈5.2 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 562 ms | power2.inOut | 17 frames @30fps |
| Push-in | 1125 ms | power2.inOut | 34 frames @30fps |
| Dive/travel | 562 ms | power2.inOut | 17 frames @30fps |
| Dock + hold | 688 ms | sine.inOut | 21 frames @30fps |
| Pull-back reveal | 1000 ms | power2.inOut | 30 frames @30fps |
| Micro-drift hold | 875 ms | sine.inOut | 26 frames @30fps |

### Chapter break in a 24 s film

Whip or giant-type pan → settle static → push into next UI. Camera budget ≈8.4 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 900 ms | power2.inOut | 27 frames @30fps |
| Push-in | 1800 ms | power2.inOut | 54 frames @30fps |
| Dive/travel | 900 ms | power2.inOut | 27 frames @30fps |
| Dock + hold | 1100 ms | sine.inOut | 33 frames @30fps |
| Pull-back reveal | 1600 ms | power2.inOut | 48 frames @30fps |
| Micro-drift hold | 1400 ms | sine.inOut | 42 frames @30fps |

### Chapter break in a 30 s film

Whip or giant-type pan → settle static → push into next UI. Camera budget ≈10.5 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1125 ms | power2.inOut | 34 frames @30fps |
| Push-in | 2250 ms | power2.inOut | 68 frames @30fps |
| Dive/travel | 1125 ms | power2.inOut | 34 frames @30fps |
| Dock + hold | 1375 ms | sine.inOut | 41 frames @30fps |
| Pull-back reveal | 2000 ms | power2.inOut | 60 frames @30fps |
| Micro-drift hold | 1750 ms | sine.inOut | 52 frames @30fps |

### Chapter break in a 60 s film

Whip or giant-type pan → settle static → push into next UI. Camera budget ≈21.0 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1440 ms | power2.inOut | 43 frames @30fps |
| Push-in | 2880 ms | power2.inOut | 86 frames @30fps |
| Dive/travel | 1440 ms | power2.inOut | 43 frames @30fps |
| Dock + hold | 1760 ms | sine.inOut | 53 frames @30fps |
| Pull-back reveal | 2560 ms | power2.inOut | 77 frames @30fps |
| Micro-drift hold | 2240 ms | sine.inOut | 67 frames @30fps |

### Payoff in a 6 s film

Pull-back system reveal → slow push to payoff number → still hold. Camera budget ≈2.1 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 405 ms | power2.inOut | 12 frames @30fps |
| Push-in | 810 ms | power2.inOut | 24 frames @30fps |
| Dive/travel | 405 ms | power2.inOut | 12 frames @30fps |
| Dock + hold | 495 ms | sine.inOut | 15 frames @30fps |
| Pull-back reveal | 720 ms | power2.inOut | 22 frames @30fps |
| Micro-drift hold | 630 ms | sine.inOut | 19 frames @30fps |

### Payoff in a 15 s film

Pull-back system reveal → slow push to payoff number → still hold. Camera budget ≈5.2 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 562 ms | power2.inOut | 17 frames @30fps |
| Push-in | 1125 ms | power2.inOut | 34 frames @30fps |
| Dive/travel | 562 ms | power2.inOut | 17 frames @30fps |
| Dock + hold | 688 ms | sine.inOut | 21 frames @30fps |
| Pull-back reveal | 1000 ms | power2.inOut | 30 frames @30fps |
| Micro-drift hold | 875 ms | sine.inOut | 26 frames @30fps |

### Payoff in a 24 s film

Pull-back system reveal → slow push to payoff number → still hold. Camera budget ≈8.4 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 900 ms | power2.inOut | 27 frames @30fps |
| Push-in | 1800 ms | power2.inOut | 54 frames @30fps |
| Dive/travel | 900 ms | power2.inOut | 27 frames @30fps |
| Dock + hold | 1100 ms | sine.inOut | 33 frames @30fps |
| Pull-back reveal | 1600 ms | power2.inOut | 48 frames @30fps |
| Micro-drift hold | 1400 ms | sine.inOut | 42 frames @30fps |

### Payoff in a 30 s film

Pull-back system reveal → slow push to payoff number → still hold. Camera budget ≈10.5 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1125 ms | power2.inOut | 34 frames @30fps |
| Push-in | 2250 ms | power2.inOut | 68 frames @30fps |
| Dive/travel | 1125 ms | power2.inOut | 34 frames @30fps |
| Dock + hold | 1375 ms | sine.inOut | 41 frames @30fps |
| Pull-back reveal | 2000 ms | power2.inOut | 60 frames @30fps |
| Micro-drift hold | 1750 ms | sine.inOut | 52 frames @30fps |

### Payoff in a 60 s film

Pull-back system reveal → slow push to payoff number → still hold. Camera budget ≈21.0 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1440 ms | power2.inOut | 43 frames @30fps |
| Push-in | 2880 ms | power2.inOut | 86 frames @30fps |
| Dive/travel | 1440 ms | power2.inOut | 43 frames @30fps |
| Dock + hold | 1760 ms | sine.inOut | 53 frames @30fps |
| Pull-back reveal | 2560 ms | power2.inOut | 77 frames @30fps |
| Micro-drift hold | 2240 ms | sine.inOut | 67 frames @30fps |

### Lockup in a 6 s film

Protagonist parks → micro-drift → dead still logo hold. Camera budget ≈2.1 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 405 ms | power2.inOut | 12 frames @30fps |
| Push-in | 810 ms | power2.inOut | 24 frames @30fps |
| Dive/travel | 405 ms | power2.inOut | 12 frames @30fps |
| Dock + hold | 495 ms | sine.inOut | 15 frames @30fps |
| Pull-back reveal | 720 ms | power2.inOut | 22 frames @30fps |
| Micro-drift hold | 630 ms | sine.inOut | 19 frames @30fps |

### Lockup in a 15 s film

Protagonist parks → micro-drift → dead still logo hold. Camera budget ≈5.2 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 562 ms | power2.inOut | 17 frames @30fps |
| Push-in | 1125 ms | power2.inOut | 34 frames @30fps |
| Dive/travel | 562 ms | power2.inOut | 17 frames @30fps |
| Dock + hold | 688 ms | sine.inOut | 21 frames @30fps |
| Pull-back reveal | 1000 ms | power2.inOut | 30 frames @30fps |
| Micro-drift hold | 875 ms | sine.inOut | 26 frames @30fps |

### Lockup in a 24 s film

Protagonist parks → micro-drift → dead still logo hold. Camera budget ≈8.4 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 900 ms | power2.inOut | 27 frames @30fps |
| Push-in | 1800 ms | power2.inOut | 54 frames @30fps |
| Dive/travel | 900 ms | power2.inOut | 27 frames @30fps |
| Dock + hold | 1100 ms | sine.inOut | 33 frames @30fps |
| Pull-back reveal | 1600 ms | power2.inOut | 48 frames @30fps |
| Micro-drift hold | 1400 ms | sine.inOut | 42 frames @30fps |

### Lockup in a 30 s film

Protagonist parks → micro-drift → dead still logo hold. Camera budget ≈10.5 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1125 ms | power2.inOut | 34 frames @30fps |
| Push-in | 2250 ms | power2.inOut | 68 frames @30fps |
| Dive/travel | 1125 ms | power2.inOut | 34 frames @30fps |
| Dock + hold | 1375 ms | sine.inOut | 41 frames @30fps |
| Pull-back reveal | 2000 ms | power2.inOut | 60 frames @30fps |
| Micro-drift hold | 1750 ms | sine.inOut | 52 frames @30fps |

### Lockup in a 60 s film

Protagonist parks → micro-drift → dead still logo hold. Camera budget ≈21.0 s of moving camera, remainder static/drift — calm camera, energetic objects.

| Move | Scaled duration | Easing | Frames |
| --- | --- | --- | --- |
| Establish static | 1440 ms | power2.inOut | 43 frames @30fps |
| Push-in | 2880 ms | power2.inOut | 86 frames @30fps |
| Dive/travel | 1440 ms | power2.inOut | 43 frames @30fps |
| Dock + hold | 1760 ms | sine.inOut | 53 frames @30fps |
| Pull-back reveal | 2560 ms | power2.inOut | 77 frames @30fps |
| Micro-drift hold | 2240 ms | sine.inOut | 67 frames @30fps |
