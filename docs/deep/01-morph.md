# Deep dive — Morph / shared-element transition

*Also called: shared element, continuity morph, object metamorphosis. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

One visible object continuously becomes another object — a pill becomes a ring, the ring becomes a check, the check becomes a logo dot — without a cut, a fade, or a moment where the frame is empty. The viewer's eye never has to re-find the subject, so causality is felt rather than explained: this thing turned into that thing because the product acted on it.

## Narrative job

Morph is the grammar of transformation, which is the entire SaaS promise. Use it wherever the story says 'the product changes X into Y': messy file into clean record, request into approval, chaos dot into status indicator into logo. It replaces the cut, carries the protagonist across scenes, and lets a 30-second film feel like one continuous shot instead of a slideshow.

## Use it when

- A claim is about transformation (clean, convert, approve, resolve, summarise).
- Two scenes share a conceptual object (file, pill, dot, card, cursor, sparkle).
- You need to change world (dark→light, type→UI) without losing the viewer.
- The logo should feel earned: the protagonist parks as part of the mark.

## Avoid it when

- The two objects share no shape, colour, or meaning — a forced morph reads as a magic trick, not a mechanism.
- Legibility-critical UI text would distort mid-morph; morph the container, swap the text at peak blur/scale.
- Every transition morphs: morphing becomes wallpaper and stops meaning 'transformation'. Reserve it for narrative turns.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but powerful at small sizes. |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not look broken. |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel, slowest at both ends — endpoints must be readable, the middle can be abstract. |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear expects a soft tick on. |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before anything else moves. |
| **Total (typical)** |  | **1480 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Total morph duration | 300–1000 ms typical; chains to ~2300 ms | 650 ms | Below 300 ms reads as a cut with blur; above 1000 ms needs internal stages (pill→ring→check) or attention leaks. |
| Shape-change window | 40–70% of duration, centred | 55% | Endpoints readable, middle abstract. Use a separate tween offset from the position tween. |
| Corner-radius travel | 0 → min(w,h)/2 for pill/circle targets | full | Radius is the cheapest shape morph; animate borderRadius with width/height, never scale a rounded rect non-uniformly (corners distort). |
| Colour travel | source accent → target semantic | mid-travel | Colour should arrive slightly before shape settles: the eye registers 'success green' before it parses 'check'. |
| Blur at midpoint | 0–8 px | 4 px on fast/long morphs | Masks text swaps and geometry pops. Blur the morphing object only; blurring the whole frame reads as a transition effect, not object continuity. |
| Overshoot | 0–4% scale | 2–3% small, 0% dashboards | back.out(1.3–1.7) for pills/pins/ticks only. A dashboard that bounces is a toy. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `back.out(1.4)` | 0% | 38% | 67% | 86% | 99% | 105% | 107% | 106% | 104% | 101% | 100% | 7.1% | 14% | 33% | 4.40× |
| `back.out(1.7)` | -0% | 41% | 71% | 91% | 103% | 109% | 110% | 108% | 105% | 101% | 100% | 10.0% | 13% | 30% | 4.70× |

## GSAP implementation

```js
// Pill -> ring -> check -> logo dot. One element, four meanings.
// Container morphs; inner glyph swaps at peak abstraction.
function morphChain(tl, el, glyph, at) {
  tl.to(el, { width: 72, height: 72, borderRadius: 36,
              backgroundColor: "var(--accent)",
              duration: 0.45, ease: "power3.inOut" }, at)
    .to(el, { rotation: 90, scale: 0.92, filter: "blur(3px)",
              duration: 0.22, ease: "power2.in" }, at + 0.30)
    .add(() => { glyph.textContent = "✓"; glyph.style.opacity = 1; }, at + 0.52)
    .to(el, { rotation: 0, scale: 1.03, filter: "blur(0px)",
              backgroundColor: "var(--success)",
              duration: 0.34, ease: "back.out(1.6)" }, at + 0.52)
    .to(el, { scale: 1, duration: 0.18, ease: "power2.out" }, at + 0.86);
  // Meaning lock: nothing else moves for >=600ms after this.
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Container morph, content swap | Shape travels; text/icon swaps at midpoint blur. The workhorse for pill→card→panel. | See scenario library (Appendix B) for category fits |
| Glyph morph (SVG path) | Path interpolation between two icons with matched point counts (or a morph plugin). Best for logo→tool, sparkle→check. Keep paths simple; complex paths melt. | See scenario library (Appendix B) for category fits |
| Scale-through morph | Object scales past camera (scale 1→14, blur up) and the next scene is revealed inside/behind it. A morph that is also a camera move. | See scenario library (Appendix B) for category fits |
| Colour-only morph | Same shape, colour travels accent→semantic. The subtlest morph; use when layout must not move (status dot grey→green). | See scenario library (Appendix B) for category fits |
| Reverse morph (undo) | Run the chain backwards to show undo/revert. Viewers instantly understand reversibility — a real product truth only if the product truly supports it. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Morphing two unrelated objects | No shared shape/colour/meaning, so the eye sees a trick, not a mechanism. | Introduce a shared trait first: same accent, same radius, same protagonist dot inside both. |
| Text distorting mid-morph | Non-uniform scale stretches glyphs; looks like a funhouse mirror. | Morph the container; fade/swap text at peak blur; or counter-scale the text layer. |
| Endpoints not held | Object arrives and immediately leaves; new meaning never registers. | 600–1400 ms meaning-lock hold after every narrative morph. |
| Everything morphs | Continuity everywhere = emphasis nowhere; film feels like soup. | Morph at narrative turns; use overlap/whip/cut elsewhere. |
| Linear easing | Constant speed = mechanical, no weight, no landing. | power3.inOut for travel, back.out small overshoot for landing. |
| Radius not animated | Rect scaled into a pill keeps square-ish corners; reads as a stretch, not a reshape. | Animate width, height and borderRadius as separate properties. |
| Morph slower than the claim | Viewer finishes reading the headline and waits for the object. | Start morph 100–400 ms before the headline finishes arriving; overlap beats. |

## Fictional worked examples

- **Nimbus (fictional task app):** Notification pill collapses into a blue dot; dot stretches into a checkbox; tick draws; dot later parks as the logo's i-dot. One object, whole film.
- **Ledgerly (fictional invoicing):** Invoice card shrinks into a pill labelled 'Sent', pill becomes a ring (processing), ring resolves into a green check 'Paid'. The morph chain is the product workflow.
- **Fernway (fictional onboarding):** A seed-shaped progress dot grows a stem that becomes the route line on a map; the line ends at a pin. Morph carries metaphor into UI without a cut.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 650 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Morph / shared-element transition as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 0.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 0.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.90 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.95 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 1.03 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 1.22 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 1.29 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 1.30 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.90 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.93 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 0.97 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 1.06 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 1.10 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 0.99 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 0.90 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 0.94 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 1.00 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 1.13 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 1.18 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 1.12 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 2.25 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 2.30 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 2.38 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 2.57 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 2.64 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 2.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 2.25 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 2.28 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 2.32 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 2.41 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 2.45 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 2.34 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 2.25 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 2.29 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 2.35 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 2.48 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 2.53 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 2.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.60 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.65 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.73 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.92 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.99 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.60 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.63 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.67 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.76 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.80 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.69 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.60 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.64 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.70 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.83 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.88 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.50 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.55 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.63 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.82 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.89 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.50 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.53 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.57 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.66 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.70 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.50 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.54 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.60 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.73 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.78 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 9.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 9.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 9.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 9.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 9.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 9.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 9.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 9.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 9.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 9.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 9.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 9.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 9.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 9.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 9.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 9.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 9.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 9.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 1.50 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 1.55 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 1.63 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 1.82 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 1.89 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 1.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 1.50 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 1.53 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 1.57 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 1.66 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 1.70 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 1.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 1.50 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 1.54 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 1.60 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 1.73 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 1.78 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 1.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.75 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.80 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.88 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.07 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.14 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.75 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.78 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.82 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.91 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.95 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.84 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.75 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.79 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.85 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.98 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.03 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 6.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 6.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 6.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 6.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 6.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 6.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 6.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 6.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 6.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 6.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 6.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 6.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 6.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 6.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 6.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 6.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 6.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 6.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 7.50 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 7.55 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 7.63 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 7.82 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 7.89 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 7.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 7.50 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 7.53 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 7.57 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 7.66 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 7.70 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 7.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 7.50 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 7.54 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 7.60 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 7.73 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 7.78 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 7.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 15.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 15.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 15.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 15.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 15.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 15.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 15.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 15.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 15.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 15.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 15.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 15.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 15.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 15.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 15.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 15.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 15.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 15.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 2.70 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 2.75 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 2.83 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.02 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.09 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.10 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 2.70 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 2.73 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 2.77 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 2.86 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 2.90 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 2.79 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 2.70 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 2.74 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 2.80 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 2.93 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 2.98 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 2.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 6.75 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 6.80 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 6.88 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 7.07 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 7.14 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 7.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 6.75 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 6.78 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 6.82 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 6.91 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 6.95 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 6.84 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 6.75 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 6.79 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 6.85 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 6.98 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 7.03 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 6.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 10.80 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 10.85 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 10.93 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 11.12 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 11.19 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 11.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 10.80 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 10.83 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 10.87 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 10.96 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 11.00 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 10.89 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 10.80 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 10.84 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 10.90 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 11.03 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 11.08 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 11.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.50 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.55 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.63 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 13.82 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 13.89 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 13.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.50 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.53 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.57 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 13.66 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 13.70 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 13.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.50 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.54 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.60 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 13.73 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 13.78 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 13.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 27.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 27.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 27.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 27.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 27.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 27.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 27.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 27.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 27.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 27.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 27.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 27.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 27.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 27.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 27.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 27.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 27.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 27.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.32 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.37 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.45 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.64 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.71 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.32 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.35 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.39 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.48 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.52 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.32 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.36 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.42 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.55 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 4.60 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.54 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 10.80 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 10.85 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 10.93 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 11.12 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 11.19 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 11.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 10.80 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 10.83 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 10.87 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 10.96 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 11.00 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 10.89 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 10.80 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 10.84 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 10.90 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 11.03 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 11.08 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 11.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 17.28 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 17.33 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 17.41 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 17.60 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 17.67 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 17.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 17.28 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 17.31 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 17.35 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 17.44 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 17.48 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 17.37 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 17.28 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 17.32 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 17.38 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 17.51 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 17.56 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 17.50 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 21.60 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 21.65 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 21.73 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 21.92 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 21.99 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 22.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 21.60 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 21.63 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 21.67 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 21.76 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 21.80 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 21.69 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 21.60 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 21.64 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 21.70 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 21.83 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 21.88 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 21.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 43.20 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 43.25 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 43.33 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 43.52 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 43.59 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 43.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 43.20 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 43.23 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 43.27 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 43.36 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 43.40 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 43.29 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 43.20 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 43.24 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 43.30 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 43.43 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 43.48 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 43.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.80 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.85 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.93 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 5.12 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 5.19 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 5.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.80 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.83 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.87 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 4.96 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 5.00 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 4.89 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 4.80 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 4.84 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 4.90 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 5.03 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 5.08 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 5.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 12.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 12.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 12.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 12.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 12.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 12.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 12.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 12.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 12.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 12.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 12.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 12.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 12.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 12.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 12.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 12.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 12.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 12.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 19.20 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 19.25 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 19.33 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 19.52 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 19.59 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 19.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 19.20 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 19.23 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 19.27 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 19.36 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 19.40 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 19.29 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 19.20 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 19.24 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 19.30 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 19.43 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 19.48 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 19.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 24.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 24.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 24.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 24.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 24.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 24.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 24.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 24.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 24.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 24.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 24.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 24.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 24.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 24.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 24.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 24.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 24.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 24.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 48.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 48.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 48.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 48.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 48.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 48.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 48.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 48.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 48.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 48.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 48.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 48.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 48.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 48.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 48.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 48.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 48.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 48.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.30 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.35 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.43 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.62 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.69 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.30 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.33 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.37 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.46 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.50 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.39 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 3.30 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 3.34 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 3.40 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 3.53 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 3.58 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 3.52 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 8.25 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 8.30 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 8.38 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 8.57 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 8.64 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 8.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 8.25 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 8.28 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 8.32 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 8.41 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 8.45 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 8.34 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 8.25 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 8.29 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 8.35 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 8.48 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 8.53 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 8.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.20 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.25 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.33 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 13.52 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 13.59 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 13.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.20 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.23 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.27 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 13.36 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 13.40 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 13.29 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.20 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.24 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.30 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 13.43 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 13.48 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 13.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 16.50 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 16.55 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 16.63 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 16.82 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 16.89 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 16.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 16.50 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 16.53 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 16.57 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 16.66 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 16.70 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 16.59 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 16.50 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 16.54 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 16.60 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 16.73 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 16.78 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 16.72 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 33.00 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 33.05 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 33.13 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 33.32 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 33.39 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 33.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 33.00 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 33.03 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 33.07 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 33.16 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 33.20 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 33.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 33.00 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 33.04 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 33.10 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 33.23 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 33.28 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 33.22 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.65 s (10.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 5.52 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 5.57 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 5.65 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 5.84 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 5.91 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 5.92 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.47 s (7.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 5.52 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 5.55 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 5.59 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 5.68 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 5.72 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 5.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈0.55 s (9.2% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 5.52 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 5.56 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 5.62 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 5.75 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 5.80 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 5.74 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈0.65 s (4.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.80 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.85 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.93 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 14.12 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 14.19 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 14.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.47 s (3.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.80 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.83 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.87 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 13.96 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 14.00 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 13.89 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈0.55 s (3.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 13.80 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 13.84 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 13.90 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 14.03 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 14.08 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 14.02 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈0.65 s (2.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 22.08 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 22.13 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 22.21 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 22.40 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 22.47 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 22.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.47 s (1.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 22.08 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 22.11 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 22.15 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 22.24 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 22.28 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 22.17 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈0.55 s (2.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 22.08 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 22.12 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 22.18 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 22.31 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 22.36 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 22.30 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈0.65 s (2.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 27.60 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 27.65 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 27.73 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 27.92 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 27.99 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 28.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.47 s (1.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 27.60 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 27.63 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 27.67 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 27.76 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 27.80 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 27.69 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈0.55 s (1.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 27.60 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 27.64 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 27.70 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 27.83 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 27.88 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 27.82 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈0.65 s (1.1% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 55.20 s | 53 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 55.25 s | 79 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 55.33 s | 184 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 55.52 s | 70 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 55.59 s | 264 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 55.60 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.47 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 55.20 s | 27 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 55.23 s | 41 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 55.27 s | 96 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 55.36 s | 36 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 55.40 s | 137 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 55.29 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Morph / shared-element transition as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈0.55 s (0.9% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Anticipation / gather | 55.20 s | 38 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Optional but  |
| Departure | 55.24 s | 57 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout does not  |
| Travel + reshape | 55.30 s | 133 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at mid-travel |
| Overshoot / settle | 55.43 s | 51 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing' the ear ex |
| Meaning lock | 55.48 s | 190 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning before any |
| Next beat overlap | 55.42 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Morph / shared-element transition

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Morph / shared-element transition

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Morph / shared-element transition

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Morph / shared-element transition

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Morph / shared-element transition

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Morph / shared-element transition

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Morph / shared-element transition

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Morph / shared-element transition

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Morph / shared-element transition

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Morph / shared-element transition

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Morph / shared-element transition

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Morph / shared-element transition

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Morph / shared-element transition

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Morph / shared-element transition

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Morph / shared-element transition

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Morph / shared-element transition

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Morph / shared-element transition

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Morph / shared-element transition

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Morph / shared-element transition

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Morph / shared-element transition

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Morph / shared-element transition

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Morph / shared-element transition

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Morph / shared-element transition

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Morph / shared-element transition

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Morph / shared-element transition

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Morph / shared-element transition

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Morph / shared-element transition

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Morph / shared-element transition

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Morph / shared-element transition

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Morph / shared-element transition

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Morph / shared-element transition

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Morph / shared-element transition

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Morph / shared-element transition

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Morph / shared-element transition

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Morph / shared-element transition

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Morph / shared-element transition

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Morph / shared-element transition

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Morph / shared-element transition

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Morph / shared-element transition

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Morph / shared-element transition

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Morph / shared-element transition

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Morph / shared-element transition

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Morph / shared-element transition

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Morph / shared-element transition

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Morph / shared-element transition

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Morph / shared-element transition

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Morph / shared-element transition

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Morph / shared-element transition

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Morph / shared-element transition

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Morph / shared-element transition

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Morph / shared-element transition

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Morph / shared-element transition

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Morph / shared-element transition

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Morph / shared-element transition

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Morph / shared-element transition

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Morph / shared-element transition

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Morph / shared-element transition

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Morph / shared-element transition

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Morph / shared-element transition

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Morph / shared-element transition

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Morph / shared-element transition

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Morph / shared-element transition

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Morph / shared-element transition

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Morph / shared-element transition

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Morph / shared-element transition

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Morph / shared-element transition

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Morph / shared-element transition

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Morph / shared-element transition

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Morph / shared-element transition

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Morph / shared-element transition

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Morph / shared-element transition

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Morph / shared-element transition

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Anticipation / gather | 0 ms | 120 ms | Source object subtly compresses or brightens (scale 0.96–0.98, glow +10%). Signals 'watch this'. Opt |
| Departure | 120 ms | 180 ms | Object leaves its layout slot; siblings reflow or dim. The slot should close behind it so the layout |
| Travel + reshape | 300 ms | 420 ms | Position, size, corner radius, colour and rotation interpolate together. Shape change is fastest at  |
| Overshoot / settle | 720 ms | 160 ms | Scale overshoots 2–4% (small objects only) or radius overshoots then relaxes. This is the 'landing'  |
| Meaning lock | 880 ms | 600 ms | Hold. New object is read in its new role; a label, check, or status colour confirms the new meaning  |
| Hold / read | 1480 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `expo.out` t→90% | `power3.out` t→90% | `power3.inOut` t→90% | `power2.inOut` t→90% | `back.out(1.4)` t→90% | `back.out(1.7)` t→90% |
| --- | --- | --- | --- | --- | --- | --- |
| 200 ms | 66 ms | 88 ms | 133 ms | 142 ms | 65 ms | 59 ms |
| 300 ms | 100 ms | 131 ms | 200 ms | 212 ms | 98 ms | 89 ms |
| 450 ms | 150 ms | 197 ms | 300 ms | 319 ms | 146 ms | 133 ms |
| 650 ms | 216 ms | 285 ms | 433 ms | 460 ms | 212 ms | 192 ms |
| 800 ms | 266 ms | 350 ms | 533 ms | 566 ms | 260 ms | 237 ms |
| 1000 ms | 332 ms | 438 ms | 666 ms | 708 ms | 326 ms | 296 ms |
| 1400 ms | 466 ms | 613 ms | 932 ms | 991 ms | 456 ms | 414 ms |
| 1800 ms | 598 ms | 788 ms | 1199 ms | 1274 ms | 586 ms | 533 ms |
| 2300 ms | 765 ms | 1007 ms | 1532 ms | 1628 ms | 749 ms | 681 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `power3.inOut` | none | none | 3.99× | 50% | 67% | general use |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `back.out(1.4)` | 7.06% | none | 4.40× | 14% | 33% | small elements only |
| `back.out(1.7)` | 9.98% | none | 4.70× | 13% | 30% | small elements only |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `expo.out` (peak-velocity factor 6.92× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 200 ms | 300 ms | 450 ms | 650 ms | 800 ms | 1000 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 80 px | 400 / 2,768 | 267 / 1,845 | 178 / 1,230 | 123 / 852 | 100 / 692 | 80 / 554 |
| 160 px | 800 / 5,536 | 533 / 3,690 | 356 / 2,460 | 246 / 1,703 | 200 / 1,384 | 160 / 1,107 |
| 320 px | 1,600 / 11,071 | 1,067 / 7,381 | 711 / 4,921 | 492 / 3,407 | 400 / 2,768 | 320 / 2,214 |
| 560 px | 2,800 / 19,375 | 1,867 / 12,916 | 1,244 / 8,611 | 862 / 5,961 | 700 / 4,844 | 560 / 3,875 |
| 900 px | 4,500 / 31,138 | 3,000 / 20,758 | 2,000 / 13,839 | 1,385 / 9,581 | 1,125 / 7,784 | 900 / 6,228 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 40 ms stagger | 80 ms stagger | 120 ms stagger | 200 ms stagger |
| --- | --- | --- | --- | --- |
| 2 | 40 ms | 80 ms | 120 ms | 200 ms |
| 3 | 80 ms | 160 ms | 240 ms | 400 ms |
| 4 | 120 ms | 240 ms | 360 ms | 600 ms |
| 5 | 160 ms | 320 ms | 480 ms | 800 ms |
| 6 | 200 ms | 400 ms | 600 ms | 1000 ms |
| 7 | 240 ms | 480 ms | 720 ms | 1200 ms |
| 8 | 280 ms | 560 ms | 840 ms | 1400 ms |
| 9 | 320 ms | 640 ms | 960 ms | 1600 ms |
| 10 | 360 ms | 720 ms | 1080 ms | 1800 ms |
| 11 | 400 ms | 800 ms | 1200 ms | 2000 ms |
| 12 | 440 ms | 880 ms | 1320 ms | 2200 ms |
| 13 | 480 ms | 960 ms | 1440 ms | 2400 ms |
| 14 | 520 ms | 1040 ms | 1560 ms | 2600 ms |
| 15 | 560 ms | 1120 ms | 1680 ms | 2800 ms |
| 16 | 600 ms | 1200 ms | 1800 ms | 3000 ms |
| 17 | 640 ms | 1280 ms | 1920 ms | 3200 ms |
| 18 | 680 ms | 1360 ms | 2040 ms | 3400 ms |
| 19 | 720 ms | 1440 ms | 2160 ms | 3600 ms |
| 20 | 760 ms | 1520 ms | 2280 ms | 3800 ms |
| 21 | 800 ms | 1600 ms | 2400 ms | 4000 ms |
| 22 | 840 ms | 1680 ms | 2520 ms | 4200 ms |
| 23 | 880 ms | 1760 ms | 2640 ms | 4400 ms |
| 24 | 920 ms | 1840 ms | 2760 ms | 4600 ms |
| 25 | 960 ms | 1920 ms | 2880 ms | 4800 ms |
| 26 | 1000 ms | 2000 ms | 3000 ms | 5000 ms |
| 27 | 1040 ms | 2080 ms | 3120 ms | 5200 ms |
| 28 | 1080 ms | 2160 ms | 3240 ms | 5400 ms |
| 29 | 1120 ms | 2240 ms | 3360 ms | 5600 ms |
| 30 | 1160 ms | 2320 ms | 3480 ms | 5800 ms |
| 31 | 1200 ms | 2400 ms | 3600 ms | 6000 ms |
| 32 | 1240 ms | 2480 ms | 3720 ms | 6200 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 120 ms | 2.9 (3) | 3.0 (3) | 3.6 (4) | 7.2 (7) |
| 160 ms | 3.8 (4) | 4.0 (4) | 4.8 (5) | 9.6 (10) |
| 180 ms | 4.3 (4) | 4.5 (4) | 5.4 (5) | 10.8 (11) |
| 200 ms | 4.8 (5) | 5.0 (5) | 6.0 (6) | 12.0 (12) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 300 ms | 7.2 (7) | 7.5 (8) | 9.0 (9) | 18.0 (18) |
| 420 ms | 10.1 (10) | 10.5 (10) | 12.6 (13) | 25.2 (25) |
| 450 ms | 10.8 (11) | 11.2 (11) | 13.5 (14) | 27.0 (27) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 650 ms | 15.6 (16) | 16.2 (16) | 19.5 (20) | 39.0 (39) |
| 800 ms | 19.2 (19) | 20.0 (20) | 24.0 (24) | 48.0 (48) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 1800 ms | 43.2 (43) | 45.0 (45) | 54.0 (54) | 108.0 (108) |
| 2300 ms | 55.2 (55) | 57.5 (58) | 69.0 (69) | 138.0 (138) |

### C6. Format scaling

Reference Morph / shared-element transition: 650 ms / 320 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 650 ms | 320 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 470 ms | 378 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 550 ms | 346 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 520 ms | 358 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 750 ms | 301 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 650 ms Morph / shared-element transition beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 650 ms | 10.8% of film | supporting beat | 9 such beats would fill the film |
| 10 s | 650 ms | 6.5% of film | supporting beat | 15 such beats would fill the film |
| 15 s | 650 ms | 4.3% of film | punctuation only | 23 such beats would fill the film |
| 24 s | 650 ms | 2.7% of film | punctuation only | 37 such beats would fill the film |
| 30 s | 650 ms | 2.2% of film | punctuation only | 46 such beats would fill the film |
| 45 s | 650 ms | 1.4% of film | punctuation only | 69 such beats would fill the film |
| 60 s | 650 ms | 1.1% of film | punctuation only | 92 such beats would fill the film |
| 90 s | 650 ms | 0.7% of film | punctuation only | 138 such beats would fill the film |

### C8. Easing progress samples

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `back.out(1.4)` | 0% | 38% | 67% | 86% | 99% | 105% | 107% | 106% | 104% | 101% | 100% | 7.1% | 14% | 33% | 4.40× |
| `back.out(1.7)` | -0% | 41% | 71% | 91% | 103% | 109% | 110% | 108% | 105% | 101% | 100% | 10.0% | 13% | 30% | 4.70× |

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
| Anticipation / gather | 0 ms | none or room tone | — |
| Departure | 120 ms | none or room tone | — |
| Travel + reshape | 300 ms | soft whoosh, peak-aligned | −18 to −12 dBFS peak, short decay |
| Overshoot / settle | 720 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Meaning lock | 880 ms | precise click / tick | −18 to −12 dBFS peak, short decay |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Morph looks like a melt | Path point counts differ / shape window too wide | Simplify paths; narrow shape window to centred 55%. |
| Viewer misses the transformation | Too fast or competing motion | Slow to ≥450 ms; dim siblings during travel. |
| Landing feels dead | No overshoot, no colour arrival, no hold | 2–3% overshoot + semantic colour + 600 ms lock. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `README.md` · Next: `02-kinetic-type.md` · Index: `README.md`
