# HyperFrames + GSAP API notes (practical)

A working reference for building deterministic HTML/CSS/GSAP compositions and
rendering them to video. Version-check flags against your installed CLI;
concepts and GSAP APIs here are stable across GSAP 3.x.

## Mental model

HyperFrames renders a web page frame by frame: it seeks a master timeline to
time `t`, screenshots, advances by `1/fps`, repeats. Consequences:

- **Everything must be a pure function of timeline time.** No `Date.now()`,
  no unseeded `Math.random()`, no CSS animations running on wall-clock time,
  no `requestAnimationFrame` loops that depend on real elapsed time.
- **Seeking must be exact.** Scrubbing backwards must reproduce the same frame
  as playing forwards. GSAP timelines do this if you avoid side effects in
  callbacks (`onUpdate` writing state that later tweens read).
- **The page is the film.** Layout is CSS; motion is GSAP; text rendering is
  the browser's. Load fonts before first frame or text will pop mid-render.

## Timeline construction

```js
gsap.registerPlugin(MotionPathPlugin); // register every plugin you use
const tl = gsap.timeline({ defaults: { ease: "power3.out" }, paused: true });

// Position parameter: absolute seconds, "+=0.2", "<" (with previous),
// ">" (after previous), labels.
tl.addLabel("chaos", 0)
  .from(".artefact", { y: 40, autoAlpha: 0, stagger: 0.06, duration: 0.6 }, "chaos")
  .to({}, { duration: 0.9 })                       // hold = empty time
  .addLabel("claim")
  .from(".word", { y: 24, filter: "blur(8px)", autoAlpha: 0,
                   stagger: 0.18, duration: 0.55 }, "claim")
  .to(".word", { y: -16, autoAlpha: 0, duration: 0.18, ease: "power2.in" }, "+=1.1");
```

| API | Use | Notes |
|---|---|---|
| `gsap.timeline({defaults})` | One master timeline per composition | Set default ease once; overrides are deliberate |
| `tl.from / to / fromTo` | Entrances / exits / exact states | `fromTo` for anything seeked often; avoids recorded-start surprises |
| `tl.set(target, vars, pos)` | Instant state at a time | Deterministic; prefer over callbacks |
| `tl.addLabel(name, pos)` | Beat names | Labels = beat sheet; SFX map and QC frames key off labels |
| `tl.call(fn, params, pos)` | Side effects | Avoid in render path; breaks pure seeking |
| `stagger: {each, from, grid, axis}` | Word/card cascades | `from:"center"` for grids, reading order for type |
| `autoAlpha` | opacity + visibility | Prevents invisible elements intercepting/compositing |
| `immediateRender` | from/fromTo start state | Set `false` on later from-tweens of same property to avoid conflicts |
| `overwrite: "auto"` | Kill competing tweens | Use when beats overlap intentionally |
| `tl.timeScale(x)` | Global tempo | Prefer retiming beats; timeScale hides spec drift |
| `gsap.utils.*` | mapRange, clamp, interpolate, snap, toArray | Deterministic helpers; `random` needs a seed strategy (below) |

## SplitText and free alternatives

SplitText (Club plugin) splits into chars/words/lines with layout awareness.
If unavailable, split manually — for kinetic headlines, word spans are enough:

```js
function splitWords(el){
  const words = el.textContent.trim().split(/\s+/);
  el.innerHTML = words.map(w =>
    `<span class="word" style="display:inline-block">${w}</span>`).join(" ");
  return el.querySelectorAll(".word");
}
// Keyword accent: mark before splitting, or wrap the keyword span manually in HTML.
```

| Need | SplitText | Manual alternative |
|---|---|---|
| Word stagger | `type:"words"` | splitWords above |
| Char stagger | `type:"chars"` | split into char spans; watch kerning/ligatures |
| Line masks | `type:"lines"` + overflow hidden wrappers | Pre-break lines in HTML; each line in a mask div |
| Re-split on resize | Built-in handling | Fixed-size stage: never resizes during render |

Fixed stage size is the key simplification: compositions render at one
resolution, so manual splitting never needs reflow handling.

## MotionPath

```js
gsap.registerPlugin(MotionPathPlugin);
tl.to("#cursor", {
  motionPath: { path: "#cursorPath", align: "#cursorPath",
                alignOrigin: [0.5, 0.5], autoRotate: false },
  duration: 0.9, ease: "power2.inOut"
}, "task");
// Or coordinate arrays:
tl.to("#dot", { motionPath: { path: [{x:0,y:0},{x:300,y:-80},{x:640,y:0}],
  curviness: 1.5 }, duration: 1.0 }, "task");
```

Cursor rules: curved paths (never straight lines for long travel), ease
in-out for travel, a 60-120ms press (scale 0.92) on click, state change
within 150ms of the press. `MotionPathPlugin.getPositionOnPath` /
`convertCoordinates` help when aligning SVG paths to HTML planes.

## DrawSVG alternatives (free)

DrawSVG animates stroke drawing. Without it, use stroke-dashoffset directly —
GSAP can tween it as an attribute/CSS property:

```js
document.querySelectorAll(".draw").forEach(p => {
  const len = p.getTotalLength();
  gsap.set(p, { strokeDasharray: len, strokeDashoffset: len });
});
tl.to(".draw", { strokeDashoffset: 0, duration: 0.8, stagger: 0.12,
                 ease: "power2.inOut" }, "diagram");
```

| Effect | DrawSVG | Manual |
|---|---|---|
| Line draws in | `drawSVG:"0% 100%"` | dasharray/dashoffset as above |
| Partial segment | `drawSVG:"20% 80%"` | dasharray with offset arithmetic |
| Draw then fill | timeline two tweens | same: offset tween, then fill autoAlpha |
| Shape morph | MorphSVG (Club) | Crossfade + shared-element move; or interpolate path `d` with same command structure |

## Deterministic animation

```js
// Seeded PRNG (mulberry32): same sequence every render.
function rng(seed){ return function(){ seed|=0; seed=seed+0x6D2B79F5|0;
  let t=Math.imul(seed^seed>>>15,1|seed); t=t+Math.imul(t^t>>>7,61|t)^t;
  return ((t^t>>>14)>>>0)/4294967296; }; }
const rand = rng(42);
// Precompute all random values at build time; never call rand() inside onUpdate.
```

Checklist: fonts loaded (`document.fonts.ready`) before timeline build or
first render; images decoded; no network fetches during render; all random
values precomputed; no `Date`/`performance.now` in tween logic; CSS
transitions/animations disabled on animated elements (GSAP owns motion).

## Seek, preview, render

```bash
npx hyperframes preview     # interactive preview (check installed version flags)
npx hyperframes render      # render master mp4
# Verify determinism: render twice, compare frame hashes at beat labels.
ffmpeg -i out.mp4 -vf "select='eq(n\,120)'" -vframes 1 frame120.png
```

Expose the timeline for tooling: `window.__tl = tl;` then
`__tl.seek("claim")`, `__tl.duration()`, `__tl.getChildren()` for QC scripts.
Render at 60fps for snappy UI work; 30fps acceptable for calmer films.
Master at 1920x1080 unless the placement demands otherwise; recompose, never
centre-crop, for other formats.

## Properties worth tweening (and what they cost)

| Property | Cost class | Guidance |
|---|---|---|
| x / y / scale / rotation | transform | GPU-composited; cheapest. Default choice. |
| rotationX / rotationY + transformPerspective | transform 3D | UI plane tilt; keep perspective on parent or per-element. |
| autoAlpha / opacity | compositing | Cheap; pair with visibility via autoAlpha. |
| filter: blur() | paint | Expensive at large radius/area; animate sparingly, cap radius. |
| filter: drop-shadow() | paint | Expensive; prefer box-shadow on static, transform on moving. |
| boxShadow | paint | Animate only small elements or short durations. |
| backgroundColor / color | paint | Cheap enough for state changes; not per-frame on huge areas. |
| width / height / top / left | layout | Avoid per-frame; use scale and transforms instead. |
| clipPath: inset/circle | paint/clip | Good for wipes and masks; moderate cost. |
| strokeDashoffset | paint | Diagram draws; fine at typical path counts. |
| innerText (counter via snap) | layout+paint | Tabular figures; update text only when integer changes. |
| --custom-property | depends | Register with @property for tweenable typed values. |
## Easing reference: sampled values

Progress at normalised time t. Use to sanity-check spacing: power3.out covers ~68% of distance in the first quarter — that front-loading is why entrances feel snappy while still settling gently.
| Ease | t=0.00 | t=0.10 | t=0.20 | t=0.30 | t=0.40 | t=0.50 | t=0.60 | t=0.70 | t=0.80 | t=0.90 | t=1.00 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| power1.out | 0.000 | 0.190 | 0.360 | 0.510 | 0.640 | 0.750 | 0.840 | 0.910 | 0.960 | 0.990 | 1.000 |
| power2.out | 0.000 | 0.271 | 0.488 | 0.657 | 0.784 | 0.875 | 0.936 | 0.973 | 0.992 | 0.999 | 1.000 |
| power3.out | 0.000 | 0.344 | 0.590 | 0.760 | 0.870 | 0.938 | 0.974 | 0.992 | 0.998 | 1.000 | 1.000 |
| power4.out | 0.000 | 0.410 | 0.672 | 0.832 | 0.922 | 0.969 | 0.990 | 0.998 | 1.000 | 1.000 | 1.000 |
| power2.inOut | 0.000 | 0.004 | 0.032 | 0.108 | 0.256 | 0.500 | 0.744 | 0.892 | 0.968 | 0.996 | 1.000 |
| power3.inOut | 0.000 | 0.001 | 0.013 | 0.065 | 0.205 | 0.500 | 0.795 | 0.935 | 0.987 | 0.999 | 1.000 |
| sine.out | 0.000 | 0.156 | 0.309 | 0.454 | 0.588 | 0.707 | 0.809 | 0.891 | 0.951 | 0.988 | 1.000 |
| expo.out | 0.000 | 0.500 | 0.750 | 0.875 | 0.938 | 0.969 | 0.984 | 0.992 | 0.996 | 0.998 | 1.000 |
| circ.out | 0.000 | 0.436 | 0.600 | 0.714 | 0.800 | 0.866 | 0.917 | 0.954 | 0.980 | 0.995 | 1.000 |
| back.out(1.4) | 0.000 | 0.384 | 0.667 | 0.863 | 0.986 | 1.050 | 1.070 | 1.061 | 1.037 | 1.012 | 1.000 |
## Frame-by-frame entrance spacing (60fps)

Distance covered per frame for a 600ms entrance over 200px. If your extracted frames don't match this spacing shape, the wrong ease is applied.

### power3.out, 600ms, 200px

| Frame | ms | Position px | Delta px |
|---|---|---|---|
| 0 | 0 | 0.0 | 0.0 |
| 1 | 17 | 21.3 | 21.3 |
| 2 | 33 | 40.9 | 19.6 |
| 3 | 50 | 58.8 | 17.9 |
| 4 | 67 | 75.1 | 16.4 |
| 5 | 83 | 90.0 | 14.9 |
| 6 | 100 | 103.5 | 13.5 |
| 7 | 117 | 115.8 | 12.2 |
| 8 | 133 | 126.8 | 11.0 |
| 9 | 150 | 136.7 | 9.9 |
| 10 | 167 | 145.6 | 8.9 |
| 11 | 183 | 153.5 | 7.9 |
| 12 | 200 | 160.5 | 7.0 |
| 13 | 217 | 166.7 | 6.2 |
| 14 | 233 | 172.1 | 5.4 |
| 15 | 250 | 176.8 | 4.7 |
| 16 | 267 | 180.9 | 4.1 |
| 17 | 283 | 184.5 | 3.5 |
| 18 | 300 | 187.5 | 3.0 |
| 19 | 317 | 190.1 | 2.6 |
| 20 | 333 | 192.2 | 2.1 |
| 21 | 350 | 194.0 | 1.8 |
| 22 | 367 | 195.4 | 1.5 |
| 23 | 383 | 196.6 | 1.2 |
| 24 | 400 | 197.5 | 0.9 |
| 25 | 417 | 198.3 | 0.7 |
| 26 | 433 | 198.8 | 0.6 |
| 27 | 450 | 199.2 | 0.4 |
| 28 | 467 | 199.5 | 0.3 |
| 29 | 483 | 199.7 | 0.2 |
| 30 | 500 | 199.8 | 0.1 |
| 31 | 517 | 199.9 | 0.1 |
| 32 | 533 | 200.0 | 0.0 |
| 33 | 550 | 200.0 | 0.0 |
| 34 | 567 | 200.0 | 0.0 |
| 35 | 583 | 200.0 | 0.0 |
| 36 | 600 | 200.0 | 0.0 |

### power2.inOut, 600ms, 200px

| Frame | ms | Position px | Delta px |
|---|---|---|---|
| 0 | 0 | 0.0 | 0.0 |
| 1 | 17 | 0.0 | 0.0 |
| 2 | 33 | 0.1 | 0.1 |
| 3 | 50 | 0.5 | 0.3 |
| 4 | 67 | 1.1 | 0.6 |
| 5 | 83 | 2.1 | 1.0 |
| 6 | 100 | 3.7 | 1.6 |
| 7 | 117 | 5.9 | 2.2 |
| 8 | 133 | 8.8 | 2.9 |
| 9 | 150 | 12.5 | 3.7 |
| 10 | 167 | 17.1 | 4.6 |
| 11 | 183 | 22.8 | 5.7 |
| 12 | 200 | 29.6 | 6.8 |
| 13 | 217 | 37.7 | 8.0 |
| 14 | 233 | 47.1 | 9.4 |
| 15 | 250 | 57.9 | 10.8 |
| 16 | 267 | 70.2 | 12.4 |
| 17 | 283 | 84.2 | 14.0 |
| 18 | 300 | 100.0 | 15.8 |
| 19 | 317 | 115.8 | 15.8 |
| 20 | 333 | 129.8 | 14.0 |
| 21 | 350 | 142.1 | 12.4 |
| 22 | 367 | 152.9 | 10.8 |
| 23 | 383 | 162.3 | 9.4 |
| 24 | 400 | 170.4 | 8.0 |
| 25 | 417 | 177.2 | 6.8 |
| 26 | 433 | 182.9 | 5.7 |
| 27 | 450 | 187.5 | 4.6 |
| 28 | 467 | 191.2 | 3.7 |
| 29 | 483 | 194.1 | 2.9 |
| 30 | 500 | 196.3 | 2.2 |
| 31 | 517 | 197.9 | 1.6 |
| 32 | 533 | 198.9 | 1.0 |
| 33 | 550 | 199.5 | 0.6 |
| 34 | 567 | 199.9 | 0.3 |
| 35 | 583 | 200.0 | 0.1 |
| 36 | 600 | 200.0 | 0.0 |

### expo.out, 600ms, 200px

| Frame | ms | Position px | Delta px |
|---|---|---|---|
| 0 | 0 | 0.0 | 0.0 |
| 1 | 17 | 35.0 | 35.0 |
| 2 | 33 | 63.9 | 28.9 |
| 3 | 50 | 87.8 | 23.8 |
| 4 | 67 | 107.4 | 19.7 |
| 5 | 83 | 123.6 | 16.2 |
| 6 | 100 | 137.0 | 13.4 |
| 7 | 117 | 148.0 | 11.0 |
| 8 | 133 | 157.1 | 9.1 |
| 9 | 150 | 164.6 | 7.5 |
| 10 | 167 | 170.8 | 6.2 |
| 11 | 183 | 175.9 | 5.1 |
| 12 | 200 | 180.2 | 4.2 |
| 13 | 217 | 183.6 | 3.5 |
| 14 | 233 | 186.5 | 2.9 |
| 15 | 250 | 188.9 | 2.4 |
| 16 | 267 | 190.8 | 2.0 |
| 17 | 283 | 192.4 | 1.6 |
| 18 | 300 | 193.8 | 1.3 |
| 19 | 317 | 194.8 | 1.1 |
| 20 | 333 | 195.7 | 0.9 |
| 21 | 350 | 196.5 | 0.7 |
| 22 | 367 | 197.1 | 0.6 |
| 23 | 383 | 197.6 | 0.5 |
| 24 | 400 | 198.0 | 0.4 |
| 25 | 417 | 198.4 | 0.3 |
| 26 | 433 | 198.7 | 0.3 |
| 27 | 450 | 198.9 | 0.2 |
| 28 | 467 | 199.1 | 0.2 |
| 29 | 483 | 199.2 | 0.2 |
| 30 | 500 | 199.4 | 0.1 |
| 31 | 517 | 199.5 | 0.1 |
| 32 | 533 | 199.6 | 0.1 |
| 33 | 550 | 199.7 | 0.1 |
| 34 | 567 | 199.7 | 0.1 |
| 35 | 583 | 199.8 | 0.1 |
| 36 | 600 | 200.0 | 0.2 |

## Recipe patterns

### Counter with tabular figures
```js
const obj = { v: 0 };
tl.to(obj, { v: TARGET, duration: 1.1, ease: "power2.out",
  onUpdate: () => el.textContent = Math.round(obj.v).toLocaleString("en-US") }, "proof");
// TARGET must be a supplied value. font-variant-numeric: tabular-nums.
```
Note: `onUpdate` here is render-safe because text is a pure function of `v`,
which is a pure function of timeline time.

### Shared-element morph
```js
// Measure both states at build time (fixed stage => stable measurements).
const a = elA.getBoundingClientRect(), b = elB.getBoundingClientRect();
tl.to(elA, { x: b.left-a.left, y: b.top-a.top, scaleX: b.width/a.width,
             scaleY: b.height/a.height, duration: 0.6 }, "morph")
  .set(elA, { autoAlpha: 0 }).set(elB, { autoAlpha: 1 });
```

### Camera move (stage transform, objects stay put)
```js
tl.to("#world", { scale: 1.06, x: -30, duration: 2.4, ease: "sine.inOut" }, "hold");
// Slow push during holds; never compete with object entrances.
```

### Masked line reveal
```html
<div class="mask" style="overflow:hidden"><div class="line">Ship calmer.</div></div>
```
```js
tl.from(".line", { yPercent: 110, duration: 0.55, stagger: 0.16 }, "claim");
```

## API quick reference (GSAP 3 core + common plugins)

| Call | Purpose | Render-safety note |
|---|---|---|
| gsap.to(targets, vars) | Animate to values | Safe |
| gsap.from(targets, vars) | Animate from values | Watch immediateRender conflicts |
| gsap.fromTo(t, from, to) | Exact both ends | Safest for seeking |
| gsap.set(targets, vars) | Instant state | Safe; use instead of callbacks |
| gsap.timeline(vars) | Sequencing container | One master timeline |
| tl.add(child, position) | Nest timelines | Beat = nested timeline is clean |
| tl.addLabel(name, pos) | Named beat | Key QC/SFX off labels |
| tl.seek(timeOrLabel) | Jump playhead | Preview/QC only |
| tl.progress(0..1) | Normalised seek | Frame extraction math |
| tl.duration() / totalDuration() | Length queries | Assert against brief ceiling |
| gsap.utils.toArray(sel) | Element list | Build-time only |
| gsap.utils.mapRange(a,b,c,d,v) | Remap values | Deterministic |
| gsap.utils.clamp(min,max,v) | Bound values | Deterministic |
| gsap.utils.snap(increment, v) | Quantise | Counters, grids |
| gsap.utils.interpolate(a,b,p) | Blend values/objects | Deterministic |
| gsap.getProperty(el, prop) | Read current value | Build-time reads only |
| MotionPathPlugin | Path travel | Register plugin |
| Flip plugin | Layout-change animation | Capture state at build time for render |
| ScrollTrigger | Scroll-driven | Not for rendered film timelines |
| Draggable / Inertia | Interaction | Not for rendered film timelines |


## Appendix A: tween template library

Every combination below is a starting point: set the value range from your staging, keep durations inside the spec, and verify on extracted frames. Defaults live on the timeline; per-tween ease overrides should be listed with a reason in code review.

### G001 — x / power3.out / entrance
Use: horizontal travel / entrance offset. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G002 — x / power3.out / exit
Use: horizontal travel / entrance offset. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
```

### G003 — x / power3.out / settle
Use: horizontal travel / entrance offset. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
```

### G007 — x / power2.inOut / entrance
Use: horizontal travel / entrance offset. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
```

### G008 — x / power2.inOut / exit
Use: horizontal travel / entrance offset. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
```

### G009 — x / power2.inOut / settle
Use: horizontal travel / entrance offset. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
```

### G010 — x / power2.in / entrance
Use: horizontal travel / entrance offset. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
```

### G011 — x / power2.in / exit
Use: horizontal travel / entrance offset. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
```

## Appendix B: duration <-> frames conversion

| ms | 24fps | 25fps | 30fps | 50fps | 60fps | Typical role |
|---|---|---|---|---|---|---|
| 50 | 1.2 | 1.2 | 1.5 | 2.5 | 3.0 | exit |
| 100 | 2.4 | 2.5 | 3.0 | 5.0 | 6.0 | exit |
| 150 | 3.6 | 3.8 | 4.5 | 7.5 | 9.0 | exit |
| 200 | 4.8 | 5.0 | 6.0 | 10.0 | 12.0 | exit |
| 250 | 6.0 | 6.2 | 7.5 | 12.5 | 15.0 | exit |
| 300 | 7.2 | 7.5 | 9.0 | 15.0 | 18.0 |  |
| 350 | 8.4 | 8.8 | 10.5 | 17.5 | 21.0 | entrance |
| 400 | 9.6 | 10.0 | 12.0 | 20.0 | 24.0 | entrance |
| 450 | 10.8 | 11.2 | 13.5 | 22.5 | 27.0 | entrance |
| 500 | 12.0 | 12.5 | 15.0 | 25.0 | 30.0 | entrance |
| 550 | 13.2 | 13.8 | 16.5 | 27.5 | 33.0 | entrance |
| 600 | 14.4 | 15.0 | 18.0 | 30.0 | 36.0 | entrance |
| 650 | 15.6 | 16.2 | 19.5 | 32.5 | 39.0 | entrance |
| 700 | 16.8 | 17.5 | 21.0 | 35.0 | 42.0 | entrance |
| 750 | 18.0 | 18.8 | 22.5 | 37.5 | 45.0 | entrance |
| 800 | 19.2 | 20.0 | 24.0 | 40.0 | 48.0 | entrance |
| 850 | 20.4 | 21.2 | 25.5 | 42.5 | 51.0 | hold |
| 900 | 21.6 | 22.5 | 27.0 | 45.0 | 54.0 | hold |
| 950 | 22.8 | 23.8 | 28.5 | 47.5 | 57.0 | hold |
| 1000 | 24.0 | 25.0 | 30.0 | 50.0 | 60.0 | hold |
| 1050 | 25.2 | 26.2 | 31.5 | 52.5 | 63.0 | hold |
| 1100 | 26.4 | 27.5 | 33.0 | 55.0 | 66.0 | hold |
| 1150 | 27.6 | 28.8 | 34.5 | 57.5 | 69.0 | hold |
| 1200 | 28.8 | 30.0 | 36.0 | 60.0 | 72.0 | hold |
| 1250 | 30.0 | 31.2 | 37.5 | 62.5 | 75.0 | hold |
| 1300 | 31.2 | 32.5 | 39.0 | 65.0 | 78.0 | hold |
| 1350 | 32.4 | 33.8 | 40.5 | 67.5 | 81.0 | hold |
| 1400 | 33.6 | 35.0 | 42.0 | 70.0 | 84.0 | hold |
| 1450 | 34.8 | 36.2 | 43.5 | 72.5 | 87.0 | hold |
| 1500 | 36.0 | 37.5 | 45.0 | 75.0 | 90.0 | hold |
| 1550 | 37.2 | 38.8 | 46.5 | 77.5 | 93.0 | hold |
| 1600 | 38.4 | 40.0 | 48.0 | 80.0 | 96.0 | hold |
| 1650 | 39.6 | 41.2 | 49.5 | 82.5 | 99.0 | hold |
| 1700 | 40.8 | 42.5 | 51.0 | 85.0 | 102.0 | hold |
| 1750 | 42.0 | 43.8 | 52.5 | 87.5 | 105.0 | hold |
| 1800 | 43.2 | 45.0 | 54.0 | 90.0 | 108.0 | hold |
| 1850 | 44.4 | 46.2 | 55.5 | 92.5 | 111.0 | hold |
| 1900 | 45.6 | 47.5 | 57.0 | 95.0 | 114.0 | hold |
| 1950 | 46.8 | 48.8 | 58.5 | 97.5 | 117.0 | hold |
| 2000 | 48.0 | 50.0 | 60.0 | 100.0 | 120.0 | hold |

## Appendix C: stagger total-span table

Total span = (count-1) x each + duration. Keep word staggers 150-300ms; card staggers 40-90ms.

| Items | 40ms each | 60ms | 90ms | 150ms | 200ms | 300ms |
|---|---|---|---|---|---|---|
| 2 | 0.04s | 0.06s | 0.09s | 0.15s | 0.20s | 0.30s |
| 3 | 0.08s | 0.12s | 0.18s | 0.30s | 0.40s | 0.60s |
| 4 | 0.12s | 0.18s | 0.27s | 0.45s | 0.60s | 0.90s |
| 5 | 0.16s | 0.24s | 0.36s | 0.60s | 0.80s | 1.20s |
| 6 | 0.20s | 0.30s | 0.45s | 0.75s | 1.00s | 1.50s |
| 7 | 0.24s | 0.36s | 0.54s | 0.90s | 1.20s | 1.80s |
| 8 | 0.28s | 0.42s | 0.63s | 1.05s | 1.40s | 2.10s |
| 9 | 0.32s | 0.48s | 0.72s | 1.20s | 1.60s | 2.40s |
| 10 | 0.36s | 0.54s | 0.81s | 1.35s | 1.80s | 2.70s |
| 11 | 0.40s | 0.60s | 0.90s | 1.50s | 2.00s | 3.00s |
| 12 | 0.44s | 0.66s | 0.99s | 1.65s | 2.20s | 3.30s |
| 13 | 0.48s | 0.72s | 1.08s | 1.80s | 2.40s | 3.60s |
| 14 | 0.52s | 0.78s | 1.17s | 1.95s | 2.60s | 3.90s |
| 15 | 0.56s | 0.84s | 1.26s | 2.10s | 2.80s | 4.20s |
| 16 | 0.60s | 0.90s | 1.35s | 2.25s | 3.00s | 4.50s |
| 17 | 0.64s | 0.96s | 1.44s | 2.40s | 3.20s | 4.80s |
| 18 | 0.68s | 1.02s | 1.53s | 2.55s | 3.40s | 5.10s |
| 19 | 0.72s | 1.08s | 1.62s | 2.70s | 3.60s | 5.40s |
| 20 | 0.76s | 1.14s | 1.71s | 2.85s | 3.80s | 5.70s |
| 21 | 0.80s | 1.20s | 1.80s | 3.00s | 4.00s | 6.00s |
| 22 | 0.84s | 1.26s | 1.89s | 3.15s | 4.20s | 6.30s |
| 23 | 0.88s | 1.32s | 1.98s | 3.30s | 4.40s | 6.60s |
| 24 | 0.92s | 1.38s | 2.07s | 3.45s | 4.60s | 6.90s |
| 25 | 0.96s | 1.44s | 2.16s | 3.60s | 4.80s | 7.20s |
| 26 | 1.00s | 1.50s | 2.25s | 3.75s | 5.00s | 7.50s |
| 27 | 1.04s | 1.56s | 2.34s | 3.90s | 5.20s | 7.80s |
| 28 | 1.08s | 1.62s | 2.43s | 4.05s | 5.40s | 8.10s |
| 29 | 1.12s | 1.68s | 2.52s | 4.20s | 5.60s | 8.40s |
| 30 | 1.16s | 1.74s | 2.61s | 4.35s | 5.80s | 8.70s |
| 31 | 1.20s | 1.80s | 2.70s | 4.50s | 6.00s | 9.00s |
| 32 | 1.24s | 1.86s | 2.79s | 4.65s | 6.20s | 9.30s |
| 33 | 1.28s | 1.92s | 2.88s | 4.80s | 6.40s | 9.60s |
| 34 | 1.32s | 1.98s | 2.97s | 4.95s | 6.60s | 9.90s |
| 35 | 1.36s | 2.04s | 3.06s | 5.10s | 6.80s | 10.20s |
| 36 | 1.40s | 2.10s | 3.15s | 5.25s | 7.00s | 10.50s |
| 37 | 1.44s | 2.16s | 3.24s | 5.40s | 7.20s | 10.80s |
| 38 | 1.48s | 2.22s | 3.33s | 5.55s | 7.40s | 11.10s |
| 39 | 1.52s | 2.28s | 3.42s | 5.70s | 7.60s | 11.40s |
| 40 | 1.56s | 2.34s | 3.51s | 5.85s | 7.80s | 11.70s |

## Appendix D: grid stagger delays (from centre, 60ms each)


### 3x2 grid

| c1 | c2 | c3 |
|---|---|---|
| 67ms | 30ms | 67ms |
| 67ms | 30ms | 67ms |

## Appendix E: beat timeline code templates by scene, format, tone

Skeleton per combination: label = beat, hold = empty time, exit directional. Fill staging from the beat sheet; keep timing inside spec.

### B001 — chaos opening / 16:9 1920x1080 / calm premium
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B010 — claim headline / 16:9 1920x1080 / calm premium
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-claim-headline",
```

### B019 — UI reveal / 16:9 1920x1080 / calm premium
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
```

### B028 — cursor task / 16:9 1920x1080 / calm premium
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-cursor-task",
```

### B037 — morph / 16:9 1920x1080 / calm premium
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-morph",
```

### B046 — counter proof / 16:9 1920x1080 / calm premium
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-counter-proof",
```

### B055 — diagram build / 16:9 1920x1080 / calm premium
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-diagram-build",
```

### B064 — approval flow / 16:9 1920x1080 / calm premium
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-approval-flow",
```

## Appendix F: easing x duration frame counts

| Duration ms | Frames @24 | @30 | @60 |
|---|---|---|---|
| 100 | 2 | 3 | 6 |
| 200 | 5 | 6 | 12 |
| 300 | 7 | 9 | 18 |
| 400 | 10 | 12 | 24 |
| 500 | 12 | 15 | 30 |
| 600 | 14 | 18 | 36 |
| 700 | 17 | 21 | 42 |
| 800 | 19 | 24 | 48 |
| 900 | 22 | 27 | 54 |
| 1000 | 24 | 30 | 60 |
| 1100 | 26 | 33 | 66 |
| 1200 | 29 | 36 | 72 |
| 1300 | 31 | 39 | 78 |
| 1400 | 34 | 42 | 84 |
| 1500 | 36 | 45 | 90 |


## Appendix G: debugging playbook

Symptom-first fixes for deterministic GSAP compositions.

### 001 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / x/y
Symptom in x/y animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 002 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / scale
Symptom in scale animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 003 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / rotationY
Symptom in rotationY animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 004 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / autoAlpha
Symptom in autoAlpha animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 005 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / filter blur
Symptom in filter blur animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 006 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / clipPath
Symptom in clipPath animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 007 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / strokeDashoffset
Symptom in strokeDashoffset animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 008 — ('element jumps at tween start', 'immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo') / counter text
Symptom in counter text animation: element jumps at tween start. First fix: immediateRender conflict between from-tweens; set immediateRender:false on later tweens or use fromTo. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

## Appendix H: plugin and technique selection

Choosing the lightest tool that achieves the staging, deterministically.

### 001 — word stagger / free/manual
Need: word stagger. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 002 — word stagger / Club plugin
Need: word stagger. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 003 — word stagger / CSS-only
Need: word stagger. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 004 — word stagger / SVG-native
Need: word stagger. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 005 — char stagger / free/manual
Need: char stagger. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 006 — char stagger / Club plugin
Need: char stagger. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 007 — char stagger / CSS-only
Need: char stagger. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 008 — char stagger / SVG-native
Need: char stagger. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

## Appendix I: composition architecture patterns

Structuring compositions so beats, formats, and revisions stay manageable.

### 001 — one master timeline / 16:9 master
Architecture: one master timeline for 16:9 master. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 002 — one master timeline / 9:16 recompose
Architecture: one master timeline for 9:16 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 004 — one master timeline / multi-format set
Architecture: one master timeline for multi-format set. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 005 — nested beat timelines / 16:9 master
Architecture: nested beat timelines for 16:9 master. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 006 — nested beat timelines / 9:16 recompose
Architecture: nested beat timelines for 9:16 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 008 — nested beat timelines / multi-format set
Architecture: nested beat timelines for multi-format set. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 009 — data-driven beats / 16:9 master
Architecture: data-driven beats for 16:9 master. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 010 — data-driven beats / 9:16 recompose
Architecture: data-driven beats for 9:16 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.


> **Deduplicated (v1.1):** 567 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
