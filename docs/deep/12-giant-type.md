# Deep dive — Giant cropped type

*Also called: fly-past type, chapter word, shout register. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

A single word or short phrase set so large it crops off the frame edges, panning/flying past camera over 1.7–3.6 s, or popping in under 100 ms and holding. Type becomes architecture: the viewer is inside the word, and the word is a chapter, a claim, or a punchline.

## Narrative job

Giant type is rhythm and confidence. It punctuates chapters, resets attention after dense UI, and says 'we are sure enough to say one word'. Alternated with small centred type (whisper), it creates the size oscillation that makes a film feel composed rather than uniform.

## Use it when

- Chapter beats between demo sections.
- One-word confidence holds ('Done.' 'Paid.' 'Sorted.').
- Hook: giant pain word cropped, camera pans across it into the scene.

## Avoid it when

- Words longer than ~10 characters; cropping must still allow instant recognition.
- Giant type as default size; if everything shouts, nothing does.
- Essential information only in cropped letters that may be cut in other aspect ratios — recompose per format.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confidence; slow fade = apology. |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur on fastest section only. |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. Never shrink politely to centre. |
| **Total (typical)** |  | **4250 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Font size | 18–40% of frame height cap-height | 28% | At 1080p, ~300 px cap height. Cropping 10–30% of word width is the look; cropping 60% is a puzzle. |
| Pan duration | 1700–3600 ms | 2400 ms | Pan speed must let word be read in first 40% of travel; rest is sensation. |
| Pop-in | <100 ms, scale 1.03–1.06→1 | 80 ms | Instant presence. Pair with 80–200 ms colour flash or tick for punctuation. |
| Hold (static) | 1300–1700 ms one word | 1500 ms | Longer than claim lines: one word, full weight, silence around it. |
| Tracking | −2% to −4% | −3% | Tight tracking at giant sizes; default tracking looks gappy when cropped. |
| Weight | 600–800 | 700 | Giant thin type can work for luxury; giant regular reads as unstyled. Choose deliberately. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |

## GSAP implementation

```js
// Giant cropped word: pop in, pan past, exit through scale.
// Word width > frame width; overflow hidden on stage.
function giantType(tl, word, at, mode = "pan") {
  if (mode === "pan") {
    tl.fromTo(word, { xPercent: 55, scale: 1.02 },
      { xPercent: -155, scale: 1.08, duration: 2.4,
        ease: "power2.inOut" }, at);
  } else { // one-word confidence hold
    tl.fromTo(word, { scale: 1.05, filter: "blur(8px)", opacity: 0 },
      { scale: 1, filter: "blur(0px)", opacity: 1,
        duration: 0.09, ease: "expo.out" }, at)
      .to(word, { scale: 1.015, duration: 1.5,
                  ease: "sine.inOut" }, at + 0.09)   // micro-drift
      .to(word, { scale: 1.6, filter: "blur(12px)", opacity: 0,
                  duration: 0.35, ease: "power2.in" }, at + 1.65);
  }
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Chapter fly-past | Giant word pans as chapter title; UI assembles in its wake. | See scenario library (Appendix B) for category fits |
| One-word hold | Static giant word, silence, then small settled line beneath (shout → whisper). | See scenario library (Appendix B) for category fits |
| Ghost type background | Giant word at 6–10% opacity drifting behind UI: texture, not message. | See scenario library (Appendix B) for category fits |
| Type as mask | Video/UI visible inside letterforms; word fills with product world. | See scenario library (Appendix B) for category fits |
| Vertical stack giant | Letters stacked cropped in 9:16; pan downward. Recomposed, not cropped. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Word unreadable cropped | Too much cropped / pan too fast; sensation without message. | Read in first 40% of pan; crop ≤30% width. |
| Giant everywhere | Constant shout; rhythm dead. | Oscillate giant ↔ small ↔ pill caption. |
| Polite shrink exit | Word shrinks to centre like a logo sting; confidence leaks. | Scale past camera, blur-drift, or world-flip cut. |
| Default tracking | Gappy letters at giant size. | −2 to −4% tracking, check letter pairs. |
| Format crop disaster | 16:9 giant word centre-cropped in 9:16 = two letters. | Recompose per format; vertical stack variant. |

## Fictional worked examples

- **Nimbus (fictional):** 'DONE.' giant cropped pan 2.4 s after demo; then small 'Done, beautifully.' centred. Shout, whisper, lockup.
- **Ledgerly (fictional):** 'PAID' pops in 80 ms full-frame green-tinted, holds 1500 ms in silence after approval thread. Payoff word.
- **Fernway (fictional):** Chapter words 'HIRE' 'ONBOARD' 'GROW' fly past between sections, each pan revealing next UI in its wake.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 2400 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Giant cropped type as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 0.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 0.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 1.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 0.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 0.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 1.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 0.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 0.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 1.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 0.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 0.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 1.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 0.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 0.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 1.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 1.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.90 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.96 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 2.31 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3.10 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 3.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.90 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.93 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.63 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.04 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 1.89 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 0.90 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 0.94 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 1.92 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.49 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.38 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 2.25 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 2.31 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 3.66 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 4.45 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 4.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 2.25 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 2.28 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 2.98 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3.39 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 3.24 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 2.25 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 2.29 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 3.27 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3.84 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 3.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.60 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.66 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.01 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.80 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.60 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.63 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.33 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 4.74 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 4.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.60 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.64 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.62 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.19 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.08 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.50 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.56 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.91 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 6.70 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 6.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.50 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.53 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.23 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.64 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.49 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.50 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.54 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.52 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 6.09 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 9.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 9.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 10.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 11.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 11.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 9.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 9.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 9.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 10.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 9.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 9.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 9.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 10.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 10.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 10.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 1.50 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 1.56 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 2.91 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3.70 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 3.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 1.50 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 1.53 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 2.23 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 2.64 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.49 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 1.50 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 1.54 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 2.52 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3.09 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 2.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.75 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.81 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.16 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.95 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.75 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.78 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.48 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 4.89 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 4.74 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.75 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.79 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.77 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.34 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 6.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 6.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 7.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 8.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 8.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 6.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 6.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 6.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 7.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 6.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 6.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 6.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 7.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 7.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 7.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 7.50 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 7.56 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 8.91 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 9.70 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 9.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 7.50 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 7.53 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 8.23 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 8.64 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 8.49 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 7.50 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 7.54 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 8.52 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 9.09 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 8.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 15.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 15.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 16.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 17.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 17.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 15.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 15.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 15.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 16.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 15.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 15.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 15.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 16.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 16.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 16.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 2.70 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 2.76 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.11 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 4.90 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 4.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 2.70 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 2.73 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 3.43 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3.84 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 3.69 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 2.70 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 2.74 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 3.72 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 4.29 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 4.18 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 6.75 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 6.81 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 8.16 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 8.95 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 8.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 6.75 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 6.78 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 7.48 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 7.89 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 7.74 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 6.75 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 6.79 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 7.77 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 8.34 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 8.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 10.80 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 10.86 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 12.21 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 13.00 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 12.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 10.80 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 10.83 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 11.53 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 11.94 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 11.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 10.80 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 10.84 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 11.82 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 12.39 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 12.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.50 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.56 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 14.91 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 15.70 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 15.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.50 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.53 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 14.23 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 14.64 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 14.49 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.50 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.54 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 14.52 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 15.09 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 14.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 27.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 27.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 28.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 29.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 29.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 27.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 27.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 27.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 28.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 27.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 27.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 27.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 28.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 28.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 28.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.32 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.38 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.73 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 6.52 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 6.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.32 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.35 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.05 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.46 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.32 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.36 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.34 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.91 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.80 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 10.80 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 10.86 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 12.21 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 13.00 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 12.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 10.80 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 10.83 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 11.53 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 11.94 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 11.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 10.80 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 10.84 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 11.82 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 12.39 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 12.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 17.28 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 17.34 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 18.69 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 19.48 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 19.43 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 17.28 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 17.31 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 18.01 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 18.42 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 18.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 17.28 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 17.32 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 18.30 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 18.87 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 18.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 21.60 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 21.66 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 23.01 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 23.80 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 23.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 21.60 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 21.63 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 22.33 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 22.74 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 22.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 21.60 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 21.64 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 22.62 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 23.19 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 23.08 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 43.20 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 43.26 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 44.61 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 45.40 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 45.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 43.20 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 43.23 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 43.93 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 44.34 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 44.19 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 43.20 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 43.24 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 44.22 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 44.79 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 44.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.80 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.86 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 6.21 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 7.00 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 6.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.80 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.83 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.53 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.94 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 4.80 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 4.84 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 5.82 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 6.39 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 6.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 12.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 12.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 13.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 14.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 14.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 12.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 12.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 12.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 13.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 12.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 12.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 12.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 13.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 13.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 13.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 19.20 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 19.26 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 20.61 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 21.40 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 21.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 19.20 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 19.23 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 19.93 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 20.34 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 20.19 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 19.20 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 19.24 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 20.22 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 20.79 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 20.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 24.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 24.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 25.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 26.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 26.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 24.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 24.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 24.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 25.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 24.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 24.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 24.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 25.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 25.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 25.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 48.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 48.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 49.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 50.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 50.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 48.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 48.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 48.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 49.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 48.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 48.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 48.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 49.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 49.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 49.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.30 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.36 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.71 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 5.50 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 5.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.30 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.33 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.03 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 4.44 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 4.29 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 3.30 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 3.34 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 4.32 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 4.89 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 4.78 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 8.25 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 8.31 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 9.66 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 10.45 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 10.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 8.25 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 8.28 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 8.98 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 9.39 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 9.24 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 8.25 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 8.29 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 9.27 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 9.84 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 9.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.20 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.26 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 14.61 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 15.40 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 15.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.20 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.23 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 13.93 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 14.34 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 14.19 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.20 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.24 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 14.22 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 14.79 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 14.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 16.50 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 16.56 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 17.91 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 18.70 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 18.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 16.50 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 16.53 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 17.23 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 17.64 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 17.49 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 16.50 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 16.54 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 17.52 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 18.09 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 17.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 33.00 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 33.06 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 34.41 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 35.20 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 35.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 33.00 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 33.03 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 33.73 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 34.14 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 33.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 33.00 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 33.04 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 34.02 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 34.59 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 34.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈2.40 s (40.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 5.52 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 5.58 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 6.93 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 7.72 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 7.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈1.73 s (28.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 5.52 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 5.55 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 6.25 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 6.66 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 6.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈2.04 s (34.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 5.52 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 5.56 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 6.54 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 7.11 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 7.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈2.40 s (16.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.80 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.86 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 15.21 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 16.00 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 15.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈1.73 s (11.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.80 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.83 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 14.53 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 14.94 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 14.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈2.04 s (13.6% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 13.80 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 13.84 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 14.82 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 15.39 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 15.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈2.40 s (10.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 22.08 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 22.14 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 23.49 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 24.28 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 24.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈1.73 s (7.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 22.08 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 22.11 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 22.81 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 23.22 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 23.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈2.04 s (8.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 22.08 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 22.12 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 23.10 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 23.67 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 23.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈2.40 s (8.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 27.60 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 27.66 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 29.01 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 29.80 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 29.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈1.73 s (5.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 27.60 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 27.63 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 28.33 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 28.74 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 28.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈2.04 s (6.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 27.60 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 27.64 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 28.62 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 29.19 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 29.08 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈2.40 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 55.20 s | 56 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 55.26 s | 1355 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 56.61 s | 791 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 57.40 s | 198 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 57.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈1.73 s (2.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 55.20 s | 29 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 55.23 s | 703 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 55.93 s | 410 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 56.34 s | 102 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 56.19 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Giant cropped type as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈2.04 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Pop / enter | 55.20 s | 41 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop = confide |
| Fly-past pan | 55.24 s | 979 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. Motion blur |
| Or: hold | 56.22 s | 571 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 56.79 s | 143 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at world flip. N |
| Next beat overlap | 56.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Giant cropped type

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Giant cropped type

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Giant cropped type

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Giant cropped type

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Giant cropped type

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Giant cropped type

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Giant cropped type

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Giant cropped type

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Giant cropped type

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Giant cropped type

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Giant cropped type

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Giant cropped type

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Giant cropped type

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Giant cropped type

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Giant cropped type

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Giant cropped type

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Giant cropped type

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Giant cropped type

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Giant cropped type

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Giant cropped type

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Giant cropped type

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Giant cropped type

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Giant cropped type

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Giant cropped type

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Giant cropped type

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Giant cropped type

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Giant cropped type

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Giant cropped type

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Giant cropped type

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Giant cropped type

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Giant cropped type

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Giant cropped type

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Giant cropped type

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Giant cropped type

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Giant cropped type

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Giant cropped type

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Giant cropped type

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Giant cropped type

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Giant cropped type

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Giant cropped type

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Giant cropped type

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Giant cropped type

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Giant cropped type

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Giant cropped type

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Giant cropped type

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Giant cropped type

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Giant cropped type

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Giant cropped type

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Giant cropped type

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Giant cropped type

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Giant cropped type

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Giant cropped type

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Giant cropped type

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Giant cropped type

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Giant cropped type

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Giant cropped type

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Giant cropped type

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Giant cropped type

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Giant cropped type

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Giant cropped type

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Giant cropped type

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Giant cropped type

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Giant cropped type

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Giant cropped type

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Giant cropped type

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Giant cropped type

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Giant cropped type

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Giant cropped type

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Giant cropped type

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Giant cropped type

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Giant cropped type

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Giant cropped type

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | 100 ms | Word appears scale 1.04→1 with blur clear, or already cropped mid-pan on frame one. Under 100 ms pop |
| Fly-past pan | 100 ms | 2400 ms | Camera pans across word (xPercent 60→−160) power2.inOut, or word tracks past with slight scale-up. M |
| Or: hold | 2500 ms | 1400 ms | Static giant word, micro-drift 1%, background life. One-word beats hold 1300–1700 ms. |
| Exit | 3900 ms | 350 ms | Word scales past camera (through the counter of a letter if lucky), blur-drifts, or hard-cuts at wor |
| Hold / read | 4250 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power2.inOut` t→90% | `power3.inOut` t→90% | `expo.out` t→90% | `power2.in` t→90% |
| --- | --- | --- | --- | --- |
| 80 ms | 57 ms | 53 ms | 27 ms | 77 ms |
| 350 ms | 248 ms | 233 ms | 116 ms | 338 ms |
| 900 ms | 637 ms | 599 ms | 299 ms | 869 ms |
| 1500 ms | 1062 ms | 999 ms | 499 ms | 1448 ms |
| 2400 ms | 1699 ms | 1598 ms | 798 ms | 2317 ms |
| 3600 ms | 2549 ms | 2398 ms | 1197 ms | 3476 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `power3.inOut` | none | none | 3.99× | 50% | 67% | general use |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power2.inOut` (peak-velocity factor 3.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 80 ms | 350 ms | 900 ms | 1500 ms | 2400 ms | 3600 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 300 px | 3,750 / 11,239 | 857 / 2,569 | 333 / 999 | 200 / 599 | 125 / 375 | 83 / 250 |
| 700 px | 8,750 / 26,224 | 2,000 / 5,994 | 778 / 2,331 | 467 / 1,399 | 292 / 874 | 194 / 583 |
| 1200 px | 15,000 / 44,955 | 3,429 / 10,275 | 1,333 / 3,996 | 800 / 2,398 | 500 / 1,499 | 333 / 999 |
| 1800 px | 22,500 / 67,433 | 5,143 / 15,413 | 2,000 / 5,994 | 1,200 / 3,596 | 750 / 2,248 | 500 / 1,499 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 60 ms stagger | 120 ms stagger |
| --- | --- | --- |
| 2 | 60 ms | 120 ms |
| 3 | 120 ms | 240 ms |
| 4 | 180 ms | 360 ms |
| 5 | 240 ms | 480 ms |
| 6 | 300 ms | 600 ms |
| 7 | 360 ms | 720 ms |
| 8 | 420 ms | 840 ms |
| 9 | 480 ms | 960 ms |
| 10 | 540 ms | 1080 ms |
| 11 | 600 ms | 1200 ms |
| 12 | 660 ms | 1320 ms |
| 13 | 720 ms | 1440 ms |
| 14 | 780 ms | 1560 ms |
| 15 | 840 ms | 1680 ms |
| 16 | 900 ms | 1800 ms |
| 17 | 960 ms | 1920 ms |
| 18 | 1020 ms | 2040 ms |
| 19 | 1080 ms | 2160 ms |
| 20 | 1140 ms | 2280 ms |
| 21 | 1200 ms | 2400 ms |
| 22 | 1260 ms | 2520 ms |
| 23 | 1320 ms | 2640 ms |
| 24 | 1380 ms | 2760 ms |
| 25 | 1440 ms | 2880 ms |
| 26 | 1500 ms | 3000 ms |
| 27 | 1560 ms | 3120 ms |
| 28 | 1620 ms | 3240 ms |
| 29 | 1680 ms | 3360 ms |
| 30 | 1740 ms | 3480 ms |
| 31 | 1800 ms | 3600 ms |
| 32 | 1860 ms | 3720 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 80 ms | 1.9 (2) | 2.0 (2) | 2.4 (2) | 4.8 (5) |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 350 ms | 8.4 (8) | 8.8 (9) | 10.5 (10) | 21.0 (21) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2400 ms | 57.6 (58) | 60.0 (60) | 72.0 (72) | 144.0 (144) |
| 3600 ms | 86.4 (86) | 90.0 (90) | 108.0 (108) | 216.0 (216) |

### C6. Format scaling

Reference Giant cropped type: 2400 ms / 900 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 2400 ms | 900 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 1730 ms | 1062 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 2040 ms | 972 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 1920 ms | 1008 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 2760 ms | 846 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 2400 ms Giant cropped type beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 2400 ms | 40.0% of film | dominant beat — justify it | 2 such beats would fill the film |
| 10 s | 2400 ms | 24.0% of film | dominant beat — justify it | 4 such beats would fill the film |
| 15 s | 2400 ms | 16.0% of film | major beat | 6 such beats would fill the film |
| 24 s | 2400 ms | 10.0% of film | supporting beat | 10 such beats would fill the film |
| 30 s | 2400 ms | 8.0% of film | supporting beat | 12 such beats would fill the film |
| 45 s | 2400 ms | 5.3% of film | supporting beat | 19 such beats would fill the film |
| 60 s | 2400 ms | 4.0% of film | punctuation only | 25 such beats would fill the film |
| 90 s | 2400 ms | 2.7% of film | punctuation only | 38 such beats would fill the film |

### C8. Easing progress samples

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |

### C9. Element count, blur and frame-cost budget

Filter blur and large-area compositing dominate frame cost in browser-based renders (HyperFrames/GSAP). Cost index is a relative planning heuristic (elements × blur radius × area factor), not a benchmark: keep simultaneous blurred area low, prefer transform/opacity, and pre-render static glow. At 60 fps the frame budget is 16.7 ms; at 24 fps 41.7 ms — the same scene can be safe at 24 and drop frames at 60.

| Simultaneous elements | Blur radius | Relative cost index | Budget | Guidance |
| --- | --- | --- | --- | --- |
| 1 | 0 px | 1 | safe | transform+opacity only |
| 1 | 4 px | 3 | safe | limit blurred area; will-change sparingly |
| 1 | 8 px | 5 | safe | limit blurred area; will-change sparingly |
| 1 | 12 px | 8 | safe | limit blurred area; will-change sparingly |
| 1 | 20 px | 12 | safe | limit blurred area; will-change sparingly |
| 3 | 0 px | 3 | safe | transform+opacity only |
| 3 | 4 px | 10 | safe | limit blurred area; will-change sparingly |
| 3 | 8 px | 16 | safe | limit blurred area; will-change sparingly |
| 3 | 12 px | 23 | safe | limit blurred area; will-change sparingly |
| 3 | 20 px | 36 | watch | limit blurred area; will-change sparingly |
| 5 | 0 px | 5 | safe | transform+opacity only |
| 5 | 4 px | 16 | safe | limit blurred area; will-change sparingly |
| 5 | 8 px | 27 | watch | limit blurred area; will-change sparingly |
| 5 | 12 px | 38 | watch | limit blurred area; will-change sparingly |
| 5 | 20 px | 60 | pre-render / reduce | limit blurred area; will-change sparingly |
| 9 | 0 px | 9 | safe | transform+opacity only |
| 9 | 4 px | 29 | watch | limit blurred area; will-change sparingly |
| 9 | 8 px | 49 | watch | limit blurred area; will-change sparingly |
| 9 | 12 px | 68 | pre-render / reduce | limit blurred area; will-change sparingly |
| 9 | 20 px | 108 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 0 px | 15 | safe | transform+opacity only |
| 15 | 4 px | 48 | watch | limit blurred area; will-change sparingly |
| 15 | 8 px | 81 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 12 px | 114 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 20 px | 180 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 0 px | 24 | safe | transform+opacity only |
| 24 | 4 px | 77 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 8 px | 130 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 12 px | 182 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 20 px | 288 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 0 px | 40 | watch | transform+opacity only |
| 40 | 4 px | 128 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 8 px | 216 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 12 px | 304 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 20 px | 480 | pre-render / reduce | limit blurred area; will-change sparingly |

## Appendix D — QC, accessibility, sound sync and failure diagnostics

### D1. Frame-by-frame QC checklist

| # | Check | Review at | Method |
| --- | --- | --- | --- |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 3 | One accent colour; semantic colour only at true state change. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 3 | One accent colour; semantic colour only at true state change. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 3 | One accent colour; semantic colour only at true state change. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |

### D2. Accessibility and reduced-motion equivalents

| Need | Equivalent design | Principle |
| --- | --- | --- |
| Vestibular / reduced motion | Replace travel with crossfade + scale ≤1.03; keep state change and hold identical | Meaning preserved, motion removed |
| Muted autoplay | Type carries claim; proof is a UI state, not a voiceover line | Story readable silent |
| Captions (VO films) | Caption line never overlaps technique's focal area; kinetic type and captions do not duplicate | One reading task at a time |
| Colour-vision deficiency | Semantic states also differ by icon/label/position, never colour alone | Tick + label, not just green |
| Photosensitivity | No flash >3 per second; bloom/wash punctuation ≤400 ms and ≤1 per beat | Stay within broadcast flash guidance |
| Low vision | Focal text ≥28 px at 1080p equivalent; contrast ≥4.5:1 for essential text | Check at delivery size |
| Cognitive load | One idea per beat; hold scales with word count (~180 ms/word) | Reading time protected |

### D3. Sound-sync map

| Phase | Cue offset | Cue | Level guidance |
| --- | --- | --- | --- |
| Pop / enter | 0 ms | none or room tone | — |
| Fly-past pan | 100 ms | soft whoosh, peak-aligned | −18 to −12 dBFS peak, short decay |
| Or: hold | 2500 ms | silence (hold is sound design) | — |
| Exit | 3900 ms | none or room tone | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Giant word feels like a title card | Static, centred, polite fade | Crop it, pan it, or pop-and-hold with silence. |
| Pan induces nausea | Speed + scale + blur combined | Reduce scale change; blur only mid-pan. |
| Word reads as logo | Same treatment as lockup | Different weight/colour/crop from lockup; lockup stays quiet. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `11-selection-box.md` · Next: `13-counters-and-charts.md` · Index: `README.md`
