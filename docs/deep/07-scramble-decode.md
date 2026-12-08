# Deep dive — Scramble / decode

*Also called: text scramble, glitch decode, hacker type. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

Characters cycle through random glyphs and resolve left-to-right into the real word, 50–70 ms per character. Text appears to be decrypted, computed, or tuned in — language arriving from noise, which is chaos→order at character scale.

## Narrative job

Scramble brands a film as technical/precise and dramatises 'raw data becomes meaning': search results resolving, AI output forming, codes/labels locking in. Used as a system (every label scrambles) it is an identity; used once it is punctuation.

## Use it when

- Technical/security/AI brand grammar, consistently applied.
- Data→meaning beats: query resolves, record identified, status computed.
- Chapter labels, coordinates, timestamps, blueprint annotations.

## Avoid it when

- Emotional/human copy — scrambling 'We care' reads as a robot pretending.
- Long sentences: scramble is for words/labels (≤24 chars per line ideally).
- Brands whose grammar is warm/organic; scramble fights the identity.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so layout never reflows. |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle accent→ink. |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| **Total (typical)** |  | **1670 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Resolve rate | 50–70 ms/char | 60 ms/char | Total = chars × rate. 12 chars ≈ 720 ms. Above 80 ms/char feels like loading; below 40 ms is a flicker. |
| Glyph set | 8–16 chars, brand-flavoured | !<>-_\/[]{}=+*^?# | Glyphs should share the typeface's weight; random emoji/letters read as spam. Digits for data, symbols for code. |
| Cycle interval | 30–50 ms | 40 ms | Faster cycling = higher energy/noise; slower = deliberate computation. |
| Layout stability | fixed slots / monospace | mandatory | Reflowing text during scramble is the #1 amateur tell. Reserve final width. |
| Colour | noise grey/accent → ink | accent tail | Unresolved tail in accent, locked chars ink: reading order is visible. |
| Simultaneous scrambles | ≤3 lines, staggered 150 ms | 1–2 | Everything scrambling at once = slot machine. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `none` | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | — | 50% | 90% | 1.00× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |

## GSAP implementation

```js
// Scramble decode: resolve L->R, fixed layout, accent tail.
// Element must be monospace or width-reserved to avoid reflow.
function scramble(tl, el, text, at, msPerChar = 60) {
  const glyphs = "!<>-_\\/[]{}=+*^?#";
  const state = { p: 0 };
  tl.to(state, { p: 1, ease: "none",
    duration: (text.length * msPerChar) / 1000 + 0.3,
    onUpdate() {
      const done = Math.floor(state.p * text.length);
      el.textContent = text.split("").map((c, i) =>
        c === " " ? " " :
        i < done ? c :
        glyphs[Math.floor(Math.random() * glyphs.length)]).join("");
    },
    onComplete: () => { el.textContent = text; } }, at);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Full-system scramble | Every label/headline decodes; set design is blueprint/selection-box. Identity-level commitment. | See scenario library (Appendix B) for category fits |
| Data resolve | Numbers/codes scramble into a verified value; counter then takes over. | See scenario library (Appendix B) for category fits |
| Reverse scramble (redact) | Resolved text scrambles back to noise: privacy/redaction story. Powerful for security products. | See scenario library (Appendix B) for category fits |
| Scramble swap | Word A scrambles into word B same length; transformation at character level. | See scenario library (Appendix B) for category fits |
| Partial scramble | Only keyword scrambles; rest of line kinetic-types normally. Restraint version. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Layout reflow | Proportional font + changing glyphs = jittering line. | Monospace/fixed slots; reserve final width. |
| Scramble on warm copy | Tone clash; robot voice. | Reserve for technical/data language. |
| Too slow | Loading-screen energy; viewer waits instead of watching. | 50–70 ms/char; cap line length. |
| Random letters as glyphs | Reads as typo storm, not computation. | Symbol/digit glyph set matched to brand. |
| No hold after decode | Resolved word exits before reading. | ≥800 ms hold; lock flash punctuation. |

## Fictional worked examples

- **Atelier (fictional design tool):** All labels decode inside selection boxes; headline 'Precision, by default.' resolves char by char as cursor drags guides.
- **Vaultline (fictional security):** Customer record scrambles to redacted blocks, then only authorised fields decode back. Privacy shown, not claimed.
- **Nimbus (fictional, restraint version):** Only the word 'sorted' scrambles in; rest of film stays warm kinetic type. One technical punctuation mark.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 720 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Scramble / decode as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 0.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 0.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 0.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.90 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.95 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.21 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.28 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.90 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.93 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.06 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.09 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 0.90 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 0.94 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.12 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.17 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 2.25 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 2.30 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 2.56 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 2.63 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 2.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 2.25 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 2.28 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 2.41 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 2.44 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 2.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 2.25 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 2.29 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 2.47 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 2.52 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 2.52 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.60 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.65 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.91 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.98 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.60 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.63 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.76 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.79 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.60 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.64 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.82 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.87 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.50 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.55 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.81 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.88 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.50 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.53 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.66 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.69 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.50 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.54 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.72 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.77 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 9.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 9.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 9.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 9.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 9.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 9.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 9.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 9.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 9.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 9.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 9.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 9.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 9.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 9.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 9.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 1.50 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 1.55 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.81 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.88 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 1.50 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 1.53 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.66 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.69 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 1.50 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 1.54 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 1.72 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 1.77 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 1.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.75 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.80 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.06 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.13 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.75 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.78 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.91 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.94 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.75 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.79 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.97 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.02 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 6.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 6.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 6.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 6.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 6.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 6.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 6.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 6.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 6.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 6.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 6.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 6.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 6.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 6.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 6.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 7.50 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 7.55 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 7.81 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 7.88 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 7.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 7.50 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 7.53 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 7.66 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 7.69 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 7.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 7.50 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 7.54 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 7.72 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 7.77 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 7.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 15.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 15.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 15.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 15.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 15.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 15.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 15.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 15.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 15.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 15.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 15.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 15.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 15.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 15.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 15.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 2.70 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 2.75 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.01 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.08 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 2.70 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 2.73 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 2.86 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 2.89 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 2.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 2.70 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 2.74 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 2.92 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 2.97 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 2.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 6.75 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 6.80 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 7.06 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 7.13 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 7.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 6.75 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 6.78 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 6.91 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 6.94 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 6.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 6.75 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 6.79 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 6.97 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 7.02 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 7.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 10.80 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 10.85 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 11.11 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 11.18 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 11.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 10.80 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 10.83 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 10.96 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 10.99 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 10.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 10.80 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 10.84 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 11.02 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 11.07 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 11.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.50 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.55 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 13.81 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 13.88 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 13.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.50 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.53 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 13.66 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 13.69 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 13.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.50 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.54 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 13.72 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 13.77 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 13.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 27.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 27.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 27.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 27.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 27.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 27.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 27.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 27.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 27.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 27.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 27.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 27.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 27.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 27.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 27.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.32 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.37 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.63 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.70 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.32 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.35 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.48 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.51 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.44 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.32 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.36 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.54 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.59 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 10.80 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 10.85 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 11.11 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 11.18 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 11.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 10.80 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 10.83 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 10.96 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 10.99 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 10.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 10.80 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 10.84 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 11.02 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 11.07 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 11.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 17.28 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 17.33 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 17.59 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 17.66 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 17.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 17.28 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 17.31 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 17.44 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 17.47 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 17.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 17.28 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 17.32 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 17.50 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 17.55 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 17.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 21.60 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 21.65 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 21.91 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 21.98 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 22.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 21.60 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 21.63 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 21.76 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 21.79 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 21.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 21.60 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 21.64 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 21.82 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 21.87 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 21.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 43.20 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 43.25 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 43.51 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 43.58 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 43.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 43.20 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 43.23 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 43.36 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 43.39 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 43.32 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 43.20 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 43.24 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 43.42 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 43.47 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 43.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.80 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.85 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 5.11 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 5.18 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 5.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.80 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.83 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 4.96 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 4.99 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 4.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 4.80 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 4.84 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 5.02 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 5.07 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 5.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 12.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 12.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 12.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 12.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 12.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 12.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 12.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 12.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 12.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 12.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 12.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 12.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 12.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 12.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 12.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 19.20 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 19.25 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 19.51 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 19.58 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 19.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 19.20 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 19.23 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 19.36 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 19.39 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 19.32 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 19.20 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 19.24 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 19.42 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 19.47 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 19.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 24.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 24.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 24.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 24.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 24.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 24.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 24.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 24.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 24.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 24.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 24.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 24.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 24.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 24.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 24.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 48.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 48.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 48.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 48.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 48.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 48.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 48.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 48.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 48.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 48.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 48.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 48.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 48.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 48.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 48.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.30 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.35 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.61 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.68 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.30 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.33 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.46 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.49 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 3.30 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 3.34 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 3.52 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 3.57 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 3.57 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 8.25 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 8.30 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 8.56 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 8.63 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 8.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 8.25 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 8.28 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 8.41 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 8.44 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 8.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 8.25 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 8.29 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 8.47 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 8.52 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 8.52 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.20 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.25 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 13.51 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 13.58 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 13.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.20 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.23 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 13.36 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 13.39 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 13.32 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.20 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.24 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 13.42 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 13.47 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 13.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 16.50 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 16.55 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 16.81 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 16.88 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 16.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 16.50 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 16.53 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 16.66 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 16.69 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 16.62 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 16.50 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 16.54 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 16.72 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 16.77 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 16.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 33.00 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 33.05 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 33.31 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 33.38 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 33.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 33.00 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 33.03 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 33.16 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 33.19 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 33.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 33.00 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 33.04 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 33.22 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 33.27 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 33.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.72 s (12.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 5.52 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 5.57 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 5.83 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 5.90 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 5.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.52 s (8.6% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 5.52 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 5.55 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 5.68 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 5.71 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 5.64 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈0.61 s (10.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 5.52 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 5.56 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 5.74 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 5.79 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 5.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈0.72 s (4.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.80 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.85 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 14.11 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 14.18 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 14.27 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.52 s (3.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.80 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.83 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 13.96 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 13.99 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 13.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈0.61 s (4.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 13.80 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 13.84 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 14.02 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 14.07 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 14.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈0.72 s (3.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 22.08 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 22.13 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 22.39 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 22.46 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 22.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.52 s (2.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 22.08 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 22.11 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 22.24 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 22.27 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 22.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈0.61 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 22.08 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 22.12 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 22.30 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 22.35 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 22.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈0.72 s (2.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 27.60 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 27.65 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 27.91 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 27.98 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 28.07 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.52 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 27.60 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 27.63 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 27.76 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 27.79 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 27.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈0.61 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 27.60 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 27.64 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 27.82 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 27.87 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 27.87 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈0.72 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 55.20 s | 52 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 55.25 s | 259 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 55.51 s | 65 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 55.58 s | 345 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 55.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.52 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 55.20 s | 27 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 55.23 s | 134 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 55.36 s | 34 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 55.39 s | 179 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 55.32 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Scramble / decode as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈0.61 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Noise onset | 55.20 s | 37 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width slots so la |
| Resolve sweep | 55.24 s | 187 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked chars settle |
| Lock flash | 55.42 s | 47 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 55.47 s | 249 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Next beat overlap | 55.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Scramble / decode

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Scramble / decode

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Scramble / decode

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Scramble / decode

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Scramble / decode

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Scramble / decode

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Scramble / decode

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Scramble / decode

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Scramble / decode

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Scramble / decode

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Scramble / decode

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Scramble / decode

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Scramble / decode

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Scramble / decode

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Scramble / decode

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Scramble / decode

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Scramble / decode

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Scramble / decode

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Scramble / decode

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Scramble / decode

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Scramble / decode

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Scramble / decode

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Scramble / decode

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Scramble / decode

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Scramble / decode

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Scramble / decode

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Scramble / decode

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Scramble / decode

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Scramble / decode

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Scramble / decode

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Scramble / decode

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Scramble / decode

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Scramble / decode

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Scramble / decode

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Scramble / decode

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Scramble / decode

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Scramble / decode

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Scramble / decode

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Scramble / decode

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Scramble / decode

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Scramble / decode

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Scramble / decode

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Scramble / decode

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Scramble / decode

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Scramble / decode

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Scramble / decode

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Scramble / decode

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Scramble / decode

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Scramble / decode

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Scramble / decode

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Scramble / decode

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Scramble / decode

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Scramble / decode

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Scramble / decode

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Scramble / decode

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Scramble / decode

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Scramble / decode

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Scramble / decode

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Scramble / decode

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Scramble / decode

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Scramble / decode

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Scramble / decode

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Noise onset | 0 ms | 120 ms | Full string appears as glyphs (!<>-_\/[]{}=+*^?#) at final layout width — monospace or fixed-width s |
| Resolve sweep | 120 ms | 600 ms | Characters lock left-to-right 50–70 ms/char; unresolved tail keeps cycling every 30–50 ms. Locked ch |
| Lock flash | 720 ms | 150 ms | Completed word may flash accent or underline-draw 150–250 ms: 'decoded' punctuation. |
| Hold | 870 ms | 800 ms | Resolved text read normally. Scramble without hold wastes the decode. |
| Hold / read | 1670 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `none` t→90% | `power2.out` t→90% | `power3.out` t→90% |
| --- | --- | --- | --- |
| 200 ms | 180 ms | 107 ms | 88 ms |
| 400 ms | 360 ms | 214 ms | 175 ms |
| 720 ms | 648 ms | 386 ms | 315 ms |
| 1000 ms | 900 ms | 536 ms | 438 ms |
| 1500 ms | 1350 ms | 804 ms | 657 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `none` | none | none | 1.00× | 50% | 90% | general use |
| `power2.out` | none | none | 3.00× | 21% | 54% | general use |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `none` (peak-velocity factor 1.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 200 ms | 400 ms | 720 ms | 1000 ms | 1500 ms |
| --- | --- | --- | --- | --- | --- |
| 0 px | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 24 px | 120 / 120 | 60 / 60 | 33 / 33 | 24 / 24 | 16 / 16 |
| 60 px | 300 / 300 | 150 / 150 | 83 / 83 | 60 / 60 | 40 / 40 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 60 ms stagger | 120 ms stagger | 150 ms stagger | 250 ms stagger |
| --- | --- | --- | --- | --- |
| 2 | 60 ms | 120 ms | 150 ms | 250 ms |
| 3 | 120 ms | 240 ms | 300 ms | 500 ms |
| 4 | 180 ms | 360 ms | 450 ms | 750 ms |
| 5 | 240 ms | 480 ms | 600 ms | 1000 ms |
| 6 | 300 ms | 600 ms | 750 ms | 1250 ms |
| 7 | 360 ms | 720 ms | 900 ms | 1500 ms |
| 8 | 420 ms | 840 ms | 1050 ms | 1750 ms |
| 9 | 480 ms | 960 ms | 1200 ms | 2000 ms |
| 10 | 540 ms | 1080 ms | 1350 ms | 2250 ms |
| 11 | 600 ms | 1200 ms | 1500 ms | 2500 ms |
| 12 | 660 ms | 1320 ms | 1650 ms | 2750 ms |
| 13 | 720 ms | 1440 ms | 1800 ms | 3000 ms |
| 14 | 780 ms | 1560 ms | 1950 ms | 3250 ms |
| 15 | 840 ms | 1680 ms | 2100 ms | 3500 ms |
| 16 | 900 ms | 1800 ms | 2250 ms | 3750 ms |
| 17 | 960 ms | 1920 ms | 2400 ms | 4000 ms |
| 18 | 1020 ms | 2040 ms | 2550 ms | 4250 ms |
| 19 | 1080 ms | 2160 ms | 2700 ms | 4500 ms |
| 20 | 1140 ms | 2280 ms | 2850 ms | 4750 ms |
| 21 | 1200 ms | 2400 ms | 3000 ms | 5000 ms |
| 22 | 1260 ms | 2520 ms | 3150 ms | 5250 ms |
| 23 | 1320 ms | 2640 ms | 3300 ms | 5500 ms |
| 24 | 1380 ms | 2760 ms | 3450 ms | 5750 ms |
| 25 | 1440 ms | 2880 ms | 3600 ms | 6000 ms |
| 26 | 1500 ms | 3000 ms | 3750 ms | 6250 ms |
| 27 | 1560 ms | 3120 ms | 3900 ms | 6500 ms |
| 28 | 1620 ms | 3240 ms | 4050 ms | 6750 ms |
| 29 | 1680 ms | 3360 ms | 4200 ms | 7000 ms |
| 30 | 1740 ms | 3480 ms | 4350 ms | 7250 ms |
| 31 | 1800 ms | 3600 ms | 4500 ms | 7500 ms |
| 32 | 1860 ms | 3720 ms | 4650 ms | 7750 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 120 ms | 2.9 (3) | 3.0 (3) | 3.6 (4) | 7.2 (7) |
| 150 ms | 3.6 (4) | 3.8 (4) | 4.5 (4) | 9.0 (9) |
| 200 ms | 4.8 (5) | 5.0 (5) | 6.0 (6) | 12.0 (12) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 400 ms | 9.6 (10) | 10.0 (10) | 12.0 (12) | 24.0 (24) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 720 ms | 17.3 (17) | 18.0 (18) | 21.6 (22) | 43.2 (43) |
| 800 ms | 19.2 (19) | 20.0 (20) | 24.0 (24) | 48.0 (48) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |

### C6. Format scaling

Reference Scramble / decode: 720 ms / 24 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 720 ms | 24 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 520 ms | 28 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 610 ms | 26 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 580 ms | 27 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 830 ms | 23 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 720 ms Scramble / decode beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 720 ms | 12.0% of film | supporting beat | 8 such beats would fill the film |
| 10 s | 720 ms | 7.2% of film | supporting beat | 14 such beats would fill the film |
| 15 s | 720 ms | 4.8% of film | punctuation only | 21 such beats would fill the film |
| 24 s | 720 ms | 3.0% of film | punctuation only | 33 such beats would fill the film |
| 30 s | 720 ms | 2.4% of film | punctuation only | 42 such beats would fill the film |
| 45 s | 720 ms | 1.6% of film | punctuation only | 62 such beats would fill the film |
| 60 s | 720 ms | 1.2% of film | punctuation only | 83 such beats would fill the film |
| 90 s | 720 ms | 0.8% of film | punctuation only | 125 such beats would fill the film |

### C8. Easing progress samples

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `none` | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | — | 50% | 90% | 1.00× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |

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
| Noise onset | 0 ms | none or room tone | — |
| Resolve sweep | 120 ms | none or room tone | — |
| Lock flash | 720 ms | precise click / tick | −18 to −12 dBFS peak, short decay |
| Hold | 870 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Scramble looks like glitch art | Glyphs too varied, RGB split added | One colour, symbol set, no chromatic aberration unless brand. |
| Decode feels endless | Line too long / rate too slow | Shorten line; 60 ms/char; stagger lines. |
| Final char never locks visually | No lock punctuation | Accent flash / underline draw on completion. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `06-orbit-ring.md` · Next: `08-status-thread.md` · Index: `README.md`
