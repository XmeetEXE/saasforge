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
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G003 — x / power3.out / settle
Use: horizontal travel / entrance offset. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G004 — x / power2.out / entrance
Use: horizontal travel / entrance offset. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G005 — x / power2.out / exit
Use: horizontal travel / entrance offset. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G006 — x / power2.out / settle
Use: horizontal travel / entrance offset. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G007 — x / power2.inOut / entrance
Use: horizontal travel / entrance offset. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G008 — x / power2.inOut / exit
Use: horizontal travel / entrance offset. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G009 — x / power2.inOut / settle
Use: horizontal travel / entrance offset. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G010 — x / power2.in / entrance
Use: horizontal travel / entrance offset. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G011 — x / power2.in / exit
Use: horizontal travel / entrance offset. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G012 — x / power2.in / settle
Use: horizontal travel / entrance offset. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G013 — x / expo.out / entrance
Use: horizontal travel / entrance offset. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G014 — x / expo.out / exit
Use: horizontal travel / entrance offset. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G015 — x / expo.out / settle
Use: horizontal travel / entrance offset. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G016 — x / sine.inOut / entrance
Use: horizontal travel / entrance offset. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { x: /* value in px */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G017 — x / sine.inOut / exit
Use: horizontal travel / entrance offset. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { x: /* value in px */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G018 — x / sine.inOut / settle
Use: horizontal travel / entrance offset. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { x: /* value in px */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G019 — y / power3.out / entrance
Use: vertical rise / settle. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { y: /* value in px */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G020 — y / power3.out / exit
Use: vertical rise / settle. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { y: /* value in px */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G021 — y / power3.out / settle
Use: vertical rise / settle. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { y: /* value in px */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G022 — y / power2.out / entrance
Use: vertical rise / settle. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { y: /* value in px */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G023 — y / power2.out / exit
Use: vertical rise / settle. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { y: /* value in px */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G024 — y / power2.out / settle
Use: vertical rise / settle. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { y: /* value in px */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G025 — y / power2.inOut / entrance
Use: vertical rise / settle. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { y: /* value in px */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G026 — y / power2.inOut / exit
Use: vertical rise / settle. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { y: /* value in px */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G027 — y / power2.inOut / settle
Use: vertical rise / settle. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { y: /* value in px */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G028 — y / power2.in / entrance
Use: vertical rise / settle. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { y: /* value in px */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G029 — y / power2.in / exit
Use: vertical rise / settle. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { y: /* value in px */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G030 — y / power2.in / settle
Use: vertical rise / settle. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { y: /* value in px */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G031 — y / expo.out / entrance
Use: vertical rise / settle. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { y: /* value in px */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G032 — y / expo.out / exit
Use: vertical rise / settle. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { y: /* value in px */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G033 — y / expo.out / settle
Use: vertical rise / settle. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { y: /* value in px */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G034 — y / sine.inOut / entrance
Use: vertical rise / settle. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { y: /* value in px */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G035 — y / sine.inOut / exit
Use: vertical rise / settle. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { y: /* value in px */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G036 — y / sine.inOut / settle
Use: vertical rise / settle. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { y: /* value in px */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G037 — scale / power3.out / entrance
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scale: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G038 — scale / power3.out / exit
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { scale: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G039 — scale / power3.out / settle
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scale: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G040 — scale / power2.out / entrance
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scale: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G041 — scale / power2.out / exit
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { scale: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G042 — scale / power2.out / settle
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scale: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G043 — scale / power2.inOut / entrance
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scale: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G044 — scale / power2.inOut / exit
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { scale: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G045 — scale / power2.inOut / settle
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scale: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G046 — scale / power2.in / entrance
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scale: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G047 — scale / power2.in / exit
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { scale: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G048 — scale / power2.in / settle
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scale: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G049 — scale / expo.out / entrance
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scale: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G050 — scale / expo.out / exit
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { scale: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G051 — scale / expo.out / settle
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scale: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G052 — scale / sine.inOut / entrance
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scale: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G053 — scale / sine.inOut / exit
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { scale: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G054 — scale / sine.inOut / settle
Use: grow/shrink from centre; set transformOrigin deliberately. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scale: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G055 — scaleX / power3.out / entrance
Use: width illusion without layout cost. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleX: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G056 — scaleX / power3.out / exit
Use: width illusion without layout cost. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleX: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G057 — scaleX / power3.out / settle
Use: width illusion without layout cost. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleX: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G058 — scaleX / power2.out / entrance
Use: width illusion without layout cost. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleX: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G059 — scaleX / power2.out / exit
Use: width illusion without layout cost. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleX: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G060 — scaleX / power2.out / settle
Use: width illusion without layout cost. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleX: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G061 — scaleX / power2.inOut / entrance
Use: width illusion without layout cost. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleX: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G062 — scaleX / power2.inOut / exit
Use: width illusion without layout cost. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleX: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G063 — scaleX / power2.inOut / settle
Use: width illusion without layout cost. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleX: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G064 — scaleX / power2.in / entrance
Use: width illusion without layout cost. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleX: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G065 — scaleX / power2.in / exit
Use: width illusion without layout cost. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleX: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G066 — scaleX / power2.in / settle
Use: width illusion without layout cost. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleX: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G067 — scaleX / expo.out / entrance
Use: width illusion without layout cost. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleX: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G068 — scaleX / expo.out / exit
Use: width illusion without layout cost. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleX: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G069 — scaleX / expo.out / settle
Use: width illusion without layout cost. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleX: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G070 — scaleX / sine.inOut / entrance
Use: width illusion without layout cost. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleX: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G071 — scaleX / sine.inOut / exit
Use: width illusion without layout cost. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleX: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G072 — scaleX / sine.inOut / settle
Use: width illusion without layout cost. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleX: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G073 — scaleY / power3.out / entrance
Use: height illusion / bar growth. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleY: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G074 — scaleY / power3.out / exit
Use: height illusion / bar growth. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleY: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G075 — scaleY / power3.out / settle
Use: height illusion / bar growth. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleY: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G076 — scaleY / power2.out / entrance
Use: height illusion / bar growth. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleY: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G077 — scaleY / power2.out / exit
Use: height illusion / bar growth. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleY: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G078 — scaleY / power2.out / settle
Use: height illusion / bar growth. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleY: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G079 — scaleY / power2.inOut / entrance
Use: height illusion / bar growth. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleY: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G080 — scaleY / power2.inOut / exit
Use: height illusion / bar growth. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleY: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G081 — scaleY / power2.inOut / settle
Use: height illusion / bar growth. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleY: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G082 — scaleY / power2.in / entrance
Use: height illusion / bar growth. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleY: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G083 — scaleY / power2.in / exit
Use: height illusion / bar growth. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleY: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G084 — scaleY / power2.in / settle
Use: height illusion / bar growth. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleY: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G085 — scaleY / expo.out / entrance
Use: height illusion / bar growth. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleY: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G086 — scaleY / expo.out / exit
Use: height illusion / bar growth. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleY: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G087 — scaleY / expo.out / settle
Use: height illusion / bar growth. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleY: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G088 — scaleY / sine.inOut / entrance
Use: height illusion / bar growth. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { scaleY: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G089 — scaleY / sine.inOut / exit
Use: height illusion / bar growth. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { scaleY: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G090 — scaleY / sine.inOut / settle
Use: height illusion / bar growth. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { scaleY: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G091 — rotation / power3.out / entrance
Use: small tilts only; dashboards stay near level. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotation: /* value in deg */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G092 — rotation / power3.out / exit
Use: small tilts only; dashboards stay near level. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotation: /* value in deg */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G093 — rotation / power3.out / settle
Use: small tilts only; dashboards stay near level. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotation: /* value in deg */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G094 — rotation / power2.out / entrance
Use: small tilts only; dashboards stay near level. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotation: /* value in deg */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G095 — rotation / power2.out / exit
Use: small tilts only; dashboards stay near level. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotation: /* value in deg */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G096 — rotation / power2.out / settle
Use: small tilts only; dashboards stay near level. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotation: /* value in deg */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G097 — rotation / power2.inOut / entrance
Use: small tilts only; dashboards stay near level. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotation: /* value in deg */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G098 — rotation / power2.inOut / exit
Use: small tilts only; dashboards stay near level. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotation: /* value in deg */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G099 — rotation / power2.inOut / settle
Use: small tilts only; dashboards stay near level. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotation: /* value in deg */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G100 — rotation / power2.in / entrance
Use: small tilts only; dashboards stay near level. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotation: /* value in deg */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G101 — rotation / power2.in / exit
Use: small tilts only; dashboards stay near level. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotation: /* value in deg */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G102 — rotation / power2.in / settle
Use: small tilts only; dashboards stay near level. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotation: /* value in deg */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G103 — rotation / expo.out / entrance
Use: small tilts only; dashboards stay near level. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotation: /* value in deg */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G104 — rotation / expo.out / exit
Use: small tilts only; dashboards stay near level. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotation: /* value in deg */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G105 — rotation / expo.out / settle
Use: small tilts only; dashboards stay near level. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotation: /* value in deg */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G106 — rotation / sine.inOut / entrance
Use: small tilts only; dashboards stay near level. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotation: /* value in deg */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G107 — rotation / sine.inOut / exit
Use: small tilts only; dashboards stay near level. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotation: /* value in deg */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G108 — rotation / sine.inOut / settle
Use: small tilts only; dashboards stay near level. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotation: /* value in deg */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G109 — rotationX / power3.out / entrance
Use: UI plane top/bottom tilt in 3D. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationX: /* value in deg */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G110 — rotationX / power3.out / exit
Use: UI plane top/bottom tilt in 3D. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationX: /* value in deg */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G111 — rotationX / power3.out / settle
Use: UI plane top/bottom tilt in 3D. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationX: /* value in deg */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G112 — rotationX / power2.out / entrance
Use: UI plane top/bottom tilt in 3D. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationX: /* value in deg */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G113 — rotationX / power2.out / exit
Use: UI plane top/bottom tilt in 3D. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationX: /* value in deg */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G114 — rotationX / power2.out / settle
Use: UI plane top/bottom tilt in 3D. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationX: /* value in deg */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G115 — rotationX / power2.inOut / entrance
Use: UI plane top/bottom tilt in 3D. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationX: /* value in deg */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G116 — rotationX / power2.inOut / exit
Use: UI plane top/bottom tilt in 3D. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationX: /* value in deg */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G117 — rotationX / power2.inOut / settle
Use: UI plane top/bottom tilt in 3D. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationX: /* value in deg */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G118 — rotationX / power2.in / entrance
Use: UI plane top/bottom tilt in 3D. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationX: /* value in deg */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G119 — rotationX / power2.in / exit
Use: UI plane top/bottom tilt in 3D. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationX: /* value in deg */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G120 — rotationX / power2.in / settle
Use: UI plane top/bottom tilt in 3D. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationX: /* value in deg */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G121 — rotationX / expo.out / entrance
Use: UI plane top/bottom tilt in 3D. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationX: /* value in deg */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G122 — rotationX / expo.out / exit
Use: UI plane top/bottom tilt in 3D. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationX: /* value in deg */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G123 — rotationX / expo.out / settle
Use: UI plane top/bottom tilt in 3D. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationX: /* value in deg */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G124 — rotationX / sine.inOut / entrance
Use: UI plane top/bottom tilt in 3D. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationX: /* value in deg */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G125 — rotationX / sine.inOut / exit
Use: UI plane top/bottom tilt in 3D. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationX: /* value in deg */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G126 — rotationX / sine.inOut / settle
Use: UI plane top/bottom tilt in 3D. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationX: /* value in deg */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G127 — rotationY / power3.out / entrance
Use: UI plane side tilt, -15..-35deg entry. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationY: /* value in deg */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G128 — rotationY / power3.out / exit
Use: UI plane side tilt, -15..-35deg entry. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationY: /* value in deg */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G129 — rotationY / power3.out / settle
Use: UI plane side tilt, -15..-35deg entry. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationY: /* value in deg */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G130 — rotationY / power2.out / entrance
Use: UI plane side tilt, -15..-35deg entry. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationY: /* value in deg */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G131 — rotationY / power2.out / exit
Use: UI plane side tilt, -15..-35deg entry. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationY: /* value in deg */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G132 — rotationY / power2.out / settle
Use: UI plane side tilt, -15..-35deg entry. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationY: /* value in deg */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G133 — rotationY / power2.inOut / entrance
Use: UI plane side tilt, -15..-35deg entry. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationY: /* value in deg */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G134 — rotationY / power2.inOut / exit
Use: UI plane side tilt, -15..-35deg entry. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationY: /* value in deg */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G135 — rotationY / power2.inOut / settle
Use: UI plane side tilt, -15..-35deg entry. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationY: /* value in deg */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G136 — rotationY / power2.in / entrance
Use: UI plane side tilt, -15..-35deg entry. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationY: /* value in deg */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G137 — rotationY / power2.in / exit
Use: UI plane side tilt, -15..-35deg entry. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationY: /* value in deg */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G138 — rotationY / power2.in / settle
Use: UI plane side tilt, -15..-35deg entry. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationY: /* value in deg */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G139 — rotationY / expo.out / entrance
Use: UI plane side tilt, -15..-35deg entry. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationY: /* value in deg */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G140 — rotationY / expo.out / exit
Use: UI plane side tilt, -15..-35deg entry. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationY: /* value in deg */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G141 — rotationY / expo.out / settle
Use: UI plane side tilt, -15..-35deg entry. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationY: /* value in deg */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G142 — rotationY / sine.inOut / entrance
Use: UI plane side tilt, -15..-35deg entry. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { rotationY: /* value in deg */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G143 — rotationY / sine.inOut / exit
Use: UI plane side tilt, -15..-35deg entry. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { rotationY: /* value in deg */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G144 — rotationY / sine.inOut / settle
Use: UI plane side tilt, -15..-35deg entry. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { rotationY: /* value in deg */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G145 — skewX / power3.out / entrance
Use: speed lean on travel, returns to 0 on landing. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { skewX: /* value in deg */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G146 — skewX / power3.out / exit
Use: speed lean on travel, returns to 0 on landing. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { skewX: /* value in deg */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G147 — skewX / power3.out / settle
Use: speed lean on travel, returns to 0 on landing. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { skewX: /* value in deg */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G148 — skewX / power2.out / entrance
Use: speed lean on travel, returns to 0 on landing. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { skewX: /* value in deg */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G149 — skewX / power2.out / exit
Use: speed lean on travel, returns to 0 on landing. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { skewX: /* value in deg */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G150 — skewX / power2.out / settle
Use: speed lean on travel, returns to 0 on landing. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { skewX: /* value in deg */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G151 — skewX / power2.inOut / entrance
Use: speed lean on travel, returns to 0 on landing. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { skewX: /* value in deg */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G152 — skewX / power2.inOut / exit
Use: speed lean on travel, returns to 0 on landing. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { skewX: /* value in deg */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G153 — skewX / power2.inOut / settle
Use: speed lean on travel, returns to 0 on landing. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { skewX: /* value in deg */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G154 — skewX / power2.in / entrance
Use: speed lean on travel, returns to 0 on landing. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { skewX: /* value in deg */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G155 — skewX / power2.in / exit
Use: speed lean on travel, returns to 0 on landing. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { skewX: /* value in deg */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G156 — skewX / power2.in / settle
Use: speed lean on travel, returns to 0 on landing. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { skewX: /* value in deg */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G157 — skewX / expo.out / entrance
Use: speed lean on travel, returns to 0 on landing. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { skewX: /* value in deg */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G158 — skewX / expo.out / exit
Use: speed lean on travel, returns to 0 on landing. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { skewX: /* value in deg */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G159 — skewX / expo.out / settle
Use: speed lean on travel, returns to 0 on landing. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { skewX: /* value in deg */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G160 — skewX / sine.inOut / entrance
Use: speed lean on travel, returns to 0 on landing. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { skewX: /* value in deg */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G161 — skewX / sine.inOut / exit
Use: speed lean on travel, returns to 0 on landing. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { skewX: /* value in deg */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G162 — skewX / sine.inOut / settle
Use: speed lean on travel, returns to 0 on landing. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { skewX: /* value in deg */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G163 — autoAlpha / power3.out / entrance
Use: opacity+visibility; the only fade you need. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { autoAlpha: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G164 — autoAlpha / power3.out / exit
Use: opacity+visibility; the only fade you need. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { autoAlpha: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G165 — autoAlpha / power3.out / settle
Use: opacity+visibility; the only fade you need. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { autoAlpha: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G166 — autoAlpha / power2.out / entrance
Use: opacity+visibility; the only fade you need. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { autoAlpha: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G167 — autoAlpha / power2.out / exit
Use: opacity+visibility; the only fade you need. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { autoAlpha: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G168 — autoAlpha / power2.out / settle
Use: opacity+visibility; the only fade you need. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { autoAlpha: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G169 — autoAlpha / power2.inOut / entrance
Use: opacity+visibility; the only fade you need. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { autoAlpha: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G170 — autoAlpha / power2.inOut / exit
Use: opacity+visibility; the only fade you need. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { autoAlpha: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G171 — autoAlpha / power2.inOut / settle
Use: opacity+visibility; the only fade you need. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { autoAlpha: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G172 — autoAlpha / power2.in / entrance
Use: opacity+visibility; the only fade you need. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { autoAlpha: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G173 — autoAlpha / power2.in / exit
Use: opacity+visibility; the only fade you need. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { autoAlpha: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G174 — autoAlpha / power2.in / settle
Use: opacity+visibility; the only fade you need. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { autoAlpha: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G175 — autoAlpha / expo.out / entrance
Use: opacity+visibility; the only fade you need. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { autoAlpha: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G176 — autoAlpha / expo.out / exit
Use: opacity+visibility; the only fade you need. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { autoAlpha: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G177 — autoAlpha / expo.out / settle
Use: opacity+visibility; the only fade you need. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { autoAlpha: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G178 — autoAlpha / sine.inOut / entrance
Use: opacity+visibility; the only fade you need. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { autoAlpha: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G179 — autoAlpha / sine.inOut / exit
Use: opacity+visibility; the only fade you need. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { autoAlpha: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G180 — autoAlpha / sine.inOut / settle
Use: opacity+visibility; the only fade you need. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { autoAlpha: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G181 — filter blur / power3.out / entrance
Use: arrive-blurred type; cap radius, short duration. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { filter_blur: /* value in px */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G182 — filter blur / power3.out / exit
Use: arrive-blurred type; cap radius, short duration. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { filter_blur: /* value in px */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G183 — filter blur / power3.out / settle
Use: arrive-blurred type; cap radius, short duration. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { filter_blur: /* value in px */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G184 — filter blur / power2.out / entrance
Use: arrive-blurred type; cap radius, short duration. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { filter_blur: /* value in px */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G185 — filter blur / power2.out / exit
Use: arrive-blurred type; cap radius, short duration. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { filter_blur: /* value in px */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G186 — filter blur / power2.out / settle
Use: arrive-blurred type; cap radius, short duration. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { filter_blur: /* value in px */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G187 — filter blur / power2.inOut / entrance
Use: arrive-blurred type; cap radius, short duration. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { filter_blur: /* value in px */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G188 — filter blur / power2.inOut / exit
Use: arrive-blurred type; cap radius, short duration. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { filter_blur: /* value in px */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G189 — filter blur / power2.inOut / settle
Use: arrive-blurred type; cap radius, short duration. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { filter_blur: /* value in px */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G190 — filter blur / power2.in / entrance
Use: arrive-blurred type; cap radius, short duration. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { filter_blur: /* value in px */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G191 — filter blur / power2.in / exit
Use: arrive-blurred type; cap radius, short duration. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { filter_blur: /* value in px */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G192 — filter blur / power2.in / settle
Use: arrive-blurred type; cap radius, short duration. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { filter_blur: /* value in px */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G193 — filter blur / expo.out / entrance
Use: arrive-blurred type; cap radius, short duration. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { filter_blur: /* value in px */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G194 — filter blur / expo.out / exit
Use: arrive-blurred type; cap radius, short duration. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { filter_blur: /* value in px */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G195 — filter blur / expo.out / settle
Use: arrive-blurred type; cap radius, short duration. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { filter_blur: /* value in px */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G196 — filter blur / sine.inOut / entrance
Use: arrive-blurred type; cap radius, short duration. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { filter_blur: /* value in px */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G197 — filter blur / sine.inOut / exit
Use: arrive-blurred type; cap radius, short duration. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { filter_blur: /* value in px */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G198 — filter blur / sine.inOut / settle
Use: arrive-blurred type; cap radius, short duration. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { filter_blur: /* value in px */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G199 — clipPath inset / power3.out / entrance
Use: wipes and masked reveals. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { clipPath_inset: /* value in % */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G200 — clipPath inset / power3.out / exit
Use: wipes and masked reveals. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { clipPath_inset: /* value in % */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G201 — clipPath inset / power3.out / settle
Use: wipes and masked reveals. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { clipPath_inset: /* value in % */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G202 — clipPath inset / power2.out / entrance
Use: wipes and masked reveals. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { clipPath_inset: /* value in % */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G203 — clipPath inset / power2.out / exit
Use: wipes and masked reveals. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { clipPath_inset: /* value in % */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G204 — clipPath inset / power2.out / settle
Use: wipes and masked reveals. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { clipPath_inset: /* value in % */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G205 — clipPath inset / power2.inOut / entrance
Use: wipes and masked reveals. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { clipPath_inset: /* value in % */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G206 — clipPath inset / power2.inOut / exit
Use: wipes and masked reveals. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { clipPath_inset: /* value in % */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G207 — clipPath inset / power2.inOut / settle
Use: wipes and masked reveals. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { clipPath_inset: /* value in % */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G208 — clipPath inset / power2.in / entrance
Use: wipes and masked reveals. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { clipPath_inset: /* value in % */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G209 — clipPath inset / power2.in / exit
Use: wipes and masked reveals. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { clipPath_inset: /* value in % */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G210 — clipPath inset / power2.in / settle
Use: wipes and masked reveals. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { clipPath_inset: /* value in % */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G211 — clipPath inset / expo.out / entrance
Use: wipes and masked reveals. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { clipPath_inset: /* value in % */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G212 — clipPath inset / expo.out / exit
Use: wipes and masked reveals. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { clipPath_inset: /* value in % */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G213 — clipPath inset / expo.out / settle
Use: wipes and masked reveals. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { clipPath_inset: /* value in % */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G214 — clipPath inset / sine.inOut / entrance
Use: wipes and masked reveals. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { clipPath_inset: /* value in % */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G215 — clipPath inset / sine.inOut / exit
Use: wipes and masked reveals. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { clipPath_inset: /* value in % */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G216 — clipPath inset / sine.inOut / settle
Use: wipes and masked reveals. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { clipPath_inset: /* value in % */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G217 — backgroundColor / power3.out / entrance
Use: state change colour. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { backgroundColor: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G218 — backgroundColor / power3.out / exit
Use: state change colour. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { backgroundColor: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G219 — backgroundColor / power3.out / settle
Use: state change colour. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { backgroundColor: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G220 — backgroundColor / power2.out / entrance
Use: state change colour. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { backgroundColor: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G221 — backgroundColor / power2.out / exit
Use: state change colour. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { backgroundColor: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G222 — backgroundColor / power2.out / settle
Use: state change colour. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { backgroundColor: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G223 — backgroundColor / power2.inOut / entrance
Use: state change colour. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { backgroundColor: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G224 — backgroundColor / power2.inOut / exit
Use: state change colour. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { backgroundColor: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G225 — backgroundColor / power2.inOut / settle
Use: state change colour. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { backgroundColor: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G226 — backgroundColor / power2.in / entrance
Use: state change colour. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { backgroundColor: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G227 — backgroundColor / power2.in / exit
Use: state change colour. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { backgroundColor: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G228 — backgroundColor / power2.in / settle
Use: state change colour. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { backgroundColor: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G229 — backgroundColor / expo.out / entrance
Use: state change colour. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { backgroundColor: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G230 — backgroundColor / expo.out / exit
Use: state change colour. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { backgroundColor: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G231 — backgroundColor / expo.out / settle
Use: state change colour. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { backgroundColor: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G232 — backgroundColor / sine.inOut / entrance
Use: state change colour. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { backgroundColor: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G233 — backgroundColor / sine.inOut / exit
Use: state change colour. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { backgroundColor: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G234 — backgroundColor / sine.inOut / settle
Use: state change colour. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { backgroundColor: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G235 — color / power3.out / entrance
Use: keyword accent settle. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { color: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G236 — color / power3.out / exit
Use: keyword accent settle. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { color: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G237 — color / power3.out / settle
Use: keyword accent settle. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { color: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G238 — color / power2.out / entrance
Use: keyword accent settle. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { color: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G239 — color / power2.out / exit
Use: keyword accent settle. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { color: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G240 — color / power2.out / settle
Use: keyword accent settle. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { color: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G241 — color / power2.inOut / entrance
Use: keyword accent settle. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { color: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G242 — color / power2.inOut / exit
Use: keyword accent settle. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { color: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G243 — color / power2.inOut / settle
Use: keyword accent settle. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { color: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G244 — color / power2.in / entrance
Use: keyword accent settle. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { color: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G245 — color / power2.in / exit
Use: keyword accent settle. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { color: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G246 — color / power2.in / settle
Use: keyword accent settle. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { color: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G247 — color / expo.out / entrance
Use: keyword accent settle. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { color: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G248 — color / expo.out / exit
Use: keyword accent settle. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { color: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G249 — color / expo.out / settle
Use: keyword accent settle. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { color: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G250 — color / sine.inOut / entrance
Use: keyword accent settle. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { color: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G251 — color / sine.inOut / exit
Use: keyword accent settle. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { color: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G252 — color / sine.inOut / settle
Use: keyword accent settle. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { color: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G253 — borderRadius / power3.out / entrance
Use: morph between pill and card. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { borderRadius: /* value in px */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G254 — borderRadius / power3.out / exit
Use: morph between pill and card. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { borderRadius: /* value in px */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G255 — borderRadius / power3.out / settle
Use: morph between pill and card. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { borderRadius: /* value in px */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G256 — borderRadius / power2.out / entrance
Use: morph between pill and card. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { borderRadius: /* value in px */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G257 — borderRadius / power2.out / exit
Use: morph between pill and card. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { borderRadius: /* value in px */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G258 — borderRadius / power2.out / settle
Use: morph between pill and card. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { borderRadius: /* value in px */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G259 — borderRadius / power2.inOut / entrance
Use: morph between pill and card. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { borderRadius: /* value in px */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G260 — borderRadius / power2.inOut / exit
Use: morph between pill and card. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { borderRadius: /* value in px */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G261 — borderRadius / power2.inOut / settle
Use: morph between pill and card. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { borderRadius: /* value in px */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G262 — borderRadius / power2.in / entrance
Use: morph between pill and card. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { borderRadius: /* value in px */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G263 — borderRadius / power2.in / exit
Use: morph between pill and card. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { borderRadius: /* value in px */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G264 — borderRadius / power2.in / settle
Use: morph between pill and card. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { borderRadius: /* value in px */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G265 — borderRadius / expo.out / entrance
Use: morph between pill and card. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { borderRadius: /* value in px */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G266 — borderRadius / expo.out / exit
Use: morph between pill and card. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { borderRadius: /* value in px */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G267 — borderRadius / expo.out / settle
Use: morph between pill and card. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { borderRadius: /* value in px */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G268 — borderRadius / sine.inOut / entrance
Use: morph between pill and card. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { borderRadius: /* value in px */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G269 — borderRadius / sine.inOut / exit
Use: morph between pill and card. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { borderRadius: /* value in px */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G270 — borderRadius / sine.inOut / settle
Use: morph between pill and card. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { borderRadius: /* value in px */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G271 — boxShadow / power3.out / entrance
Use: lift on drag/hover; small elements only. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { boxShadow: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G272 — boxShadow / power3.out / exit
Use: lift on drag/hover; small elements only. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { boxShadow: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G273 — boxShadow / power3.out / settle
Use: lift on drag/hover; small elements only. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { boxShadow: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G274 — boxShadow / power2.out / entrance
Use: lift on drag/hover; small elements only. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { boxShadow: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G275 — boxShadow / power2.out / exit
Use: lift on drag/hover; small elements only. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { boxShadow: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G276 — boxShadow / power2.out / settle
Use: lift on drag/hover; small elements only. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { boxShadow: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G277 — boxShadow / power2.inOut / entrance
Use: lift on drag/hover; small elements only. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { boxShadow: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G278 — boxShadow / power2.inOut / exit
Use: lift on drag/hover; small elements only. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { boxShadow: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G279 — boxShadow / power2.inOut / settle
Use: lift on drag/hover; small elements only. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { boxShadow: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G280 — boxShadow / power2.in / entrance
Use: lift on drag/hover; small elements only. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { boxShadow: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G281 — boxShadow / power2.in / exit
Use: lift on drag/hover; small elements only. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { boxShadow: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G282 — boxShadow / power2.in / settle
Use: lift on drag/hover; small elements only. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { boxShadow: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G283 — boxShadow / expo.out / entrance
Use: lift on drag/hover; small elements only. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { boxShadow: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G284 — boxShadow / expo.out / exit
Use: lift on drag/hover; small elements only. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { boxShadow: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G285 — boxShadow / expo.out / settle
Use: lift on drag/hover; small elements only. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { boxShadow: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G286 — boxShadow / sine.inOut / entrance
Use: lift on drag/hover; small elements only. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { boxShadow: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G287 — boxShadow / sine.inOut / exit
Use: lift on drag/hover; small elements only. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { boxShadow: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G288 — boxShadow / sine.inOut / settle
Use: lift on drag/hover; small elements only. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { boxShadow: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G289 — strokeDashoffset / power3.out / entrance
Use: diagram line draw. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { strokeDashoffset: /* value */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G290 — strokeDashoffset / power3.out / exit
Use: diagram line draw. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { strokeDashoffset: /* value */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G291 — strokeDashoffset / power3.out / settle
Use: diagram line draw. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { strokeDashoffset: /* value */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G292 — strokeDashoffset / power2.out / entrance
Use: diagram line draw. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { strokeDashoffset: /* value */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G293 — strokeDashoffset / power2.out / exit
Use: diagram line draw. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { strokeDashoffset: /* value */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G294 — strokeDashoffset / power2.out / settle
Use: diagram line draw. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { strokeDashoffset: /* value */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G295 — strokeDashoffset / power2.inOut / entrance
Use: diagram line draw. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { strokeDashoffset: /* value */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G296 — strokeDashoffset / power2.inOut / exit
Use: diagram line draw. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { strokeDashoffset: /* value */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G297 — strokeDashoffset / power2.inOut / settle
Use: diagram line draw. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { strokeDashoffset: /* value */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G298 — strokeDashoffset / power2.in / entrance
Use: diagram line draw. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { strokeDashoffset: /* value */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G299 — strokeDashoffset / power2.in / exit
Use: diagram line draw. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { strokeDashoffset: /* value */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G300 — strokeDashoffset / power2.in / settle
Use: diagram line draw. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { strokeDashoffset: /* value */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G301 — strokeDashoffset / expo.out / entrance
Use: diagram line draw. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { strokeDashoffset: /* value */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G302 — strokeDashoffset / expo.out / exit
Use: diagram line draw. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { strokeDashoffset: /* value */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G303 — strokeDashoffset / expo.out / settle
Use: diagram line draw. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { strokeDashoffset: /* value */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G304 — strokeDashoffset / sine.inOut / entrance
Use: diagram line draw. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { strokeDashoffset: /* value */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G305 — strokeDashoffset / sine.inOut / exit
Use: diagram line draw. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { strokeDashoffset: /* value */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G306 — strokeDashoffset / sine.inOut / settle
Use: diagram line draw. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { strokeDashoffset: /* value */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G307 — width (avoid) / power3.out / entrance
Use: layout cost; prefer scaleX. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { width: /* value in px */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G308 — width (avoid) / power3.out / exit
Use: layout cost; prefer scaleX. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { width: /* value in px */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G309 — width (avoid) / power3.out / settle
Use: layout cost; prefer scaleX. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { width: /* value in px */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G310 — width (avoid) / power2.out / entrance
Use: layout cost; prefer scaleX. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { width: /* value in px */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G311 — width (avoid) / power2.out / exit
Use: layout cost; prefer scaleX. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { width: /* value in px */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G312 — width (avoid) / power2.out / settle
Use: layout cost; prefer scaleX. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { width: /* value in px */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G313 — width (avoid) / power2.inOut / entrance
Use: layout cost; prefer scaleX. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { width: /* value in px */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G314 — width (avoid) / power2.inOut / exit
Use: layout cost; prefer scaleX. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { width: /* value in px */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G315 — width (avoid) / power2.inOut / settle
Use: layout cost; prefer scaleX. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { width: /* value in px */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G316 — width (avoid) / power2.in / entrance
Use: layout cost; prefer scaleX. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { width: /* value in px */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G317 — width (avoid) / power2.in / exit
Use: layout cost; prefer scaleX. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { width: /* value in px */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G318 — width (avoid) / power2.in / settle
Use: layout cost; prefer scaleX. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { width: /* value in px */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G319 — width (avoid) / expo.out / entrance
Use: layout cost; prefer scaleX. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { width: /* value in px */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G320 — width (avoid) / expo.out / exit
Use: layout cost; prefer scaleX. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { width: /* value in px */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G321 — width (avoid) / expo.out / settle
Use: layout cost; prefer scaleX. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { width: /* value in px */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G322 — width (avoid) / sine.inOut / entrance
Use: layout cost; prefer scaleX. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { width: /* value in px */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G323 — width (avoid) / sine.inOut / exit
Use: layout cost; prefer scaleX. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { width: /* value in px */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G324 — width (avoid) / sine.inOut / settle
Use: layout cost; prefer scaleX. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { width: /* value in px */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G325 — letterSpacing / power3.out / entrance
Use: type settle from slightly open to normal. Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { letterSpacing: /* value in em */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G326 — letterSpacing / power3.out / exit
Use: type settle from slightly open to normal. Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { letterSpacing: /* value in em */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G327 — letterSpacing / power3.out / settle
Use: type settle from slightly open to normal. Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { letterSpacing: /* value in em */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G328 — letterSpacing / power2.out / entrance
Use: type settle from slightly open to normal. Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { letterSpacing: /* value in em */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G329 — letterSpacing / power2.out / exit
Use: type settle from slightly open to normal. Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { letterSpacing: /* value in em */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G330 — letterSpacing / power2.out / settle
Use: type settle from slightly open to normal. Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { letterSpacing: /* value in em */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G331 — letterSpacing / power2.inOut / entrance
Use: type settle from slightly open to normal. Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { letterSpacing: /* value in em */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G332 — letterSpacing / power2.inOut / exit
Use: type settle from slightly open to normal. Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { letterSpacing: /* value in em */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G333 — letterSpacing / power2.inOut / settle
Use: type settle from slightly open to normal. Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { letterSpacing: /* value in em */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G334 — letterSpacing / power2.in / entrance
Use: type settle from slightly open to normal. Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { letterSpacing: /* value in em */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G335 — letterSpacing / power2.in / exit
Use: type settle from slightly open to normal. Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { letterSpacing: /* value in em */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G336 — letterSpacing / power2.in / settle
Use: type settle from slightly open to normal. Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { letterSpacing: /* value in em */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G337 — letterSpacing / expo.out / entrance
Use: type settle from slightly open to normal. Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { letterSpacing: /* value in em */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G338 — letterSpacing / expo.out / exit
Use: type settle from slightly open to normal. Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { letterSpacing: /* value in em */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G339 — letterSpacing / expo.out / settle
Use: type settle from slightly open to normal. Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { letterSpacing: /* value in em */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G340 — letterSpacing / sine.inOut / entrance
Use: type settle from slightly open to normal. Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { letterSpacing: /* value in em */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G341 — letterSpacing / sine.inOut / exit
Use: type settle from slightly open to normal. Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { letterSpacing: /* value in em */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G342 — letterSpacing / sine.inOut / settle
Use: type settle from slightly open to normal. Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { letterSpacing: /* value in em */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G343 — yPercent / power3.out / entrance
Use: masked line reveal (110 -> 0). Ease role: default entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { yPercent: /* value in % */,
  duration: 0.55, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G344 — yPercent / power3.out / exit
Use: masked line reveal (110 -> 0). Ease role: default entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { yPercent: /* value in % */,
  duration: 0.18, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G345 — yPercent / power3.out / settle
Use: masked line reveal (110 -> 0). Ease role: default entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { yPercent: /* value in % */,
  duration: 0.4, ease: "power3.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G346 — yPercent / power2.out / entrance
Use: masked line reveal (110 -> 0). Ease role: gentler entrance. Timing: 350-800ms, then hold.
```js
tl.from(".target", { yPercent: /* value in % */,
  duration: 0.55, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G347 — yPercent / power2.out / exit
Use: masked line reveal (110 -> 0). Ease role: gentler entrance. Timing: 50-250ms, directional.
```js
tl.to(".target", { yPercent: /* value in % */,
  duration: 0.18, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G348 — yPercent / power2.out / settle
Use: masked line reveal (110 -> 0). Ease role: gentler entrance. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { yPercent: /* value in % */,
  duration: 0.4, ease: "power2.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G349 — yPercent / power2.inOut / entrance
Use: masked line reveal (110 -> 0). Ease role: travel / morph. Timing: 350-800ms, then hold.
```js
tl.from(".target", { yPercent: /* value in % */,
  duration: 0.55, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G350 — yPercent / power2.inOut / exit
Use: masked line reveal (110 -> 0). Ease role: travel / morph. Timing: 50-250ms, directional.
```js
tl.to(".target", { yPercent: /* value in % */,
  duration: 0.18, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G351 — yPercent / power2.inOut / settle
Use: masked line reveal (110 -> 0). Ease role: travel / morph. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { yPercent: /* value in % */,
  duration: 0.4, ease: "power2.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G352 — yPercent / power2.in / entrance
Use: masked line reveal (110 -> 0). Ease role: exit acceleration. Timing: 350-800ms, then hold.
```js
tl.from(".target", { yPercent: /* value in % */,
  duration: 0.55, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G353 — yPercent / power2.in / exit
Use: masked line reveal (110 -> 0). Ease role: exit acceleration. Timing: 50-250ms, directional.
```js
tl.to(".target", { yPercent: /* value in % */,
  duration: 0.18, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G354 — yPercent / power2.in / settle
Use: masked line reveal (110 -> 0). Ease role: exit acceleration. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { yPercent: /* value in % */,
  duration: 0.4, ease: "power2.in" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G355 — yPercent / expo.out / entrance
Use: masked line reveal (110 -> 0). Ease role: long settle, premium landing. Timing: 350-800ms, then hold.
```js
tl.from(".target", { yPercent: /* value in % */,
  duration: 0.55, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G356 — yPercent / expo.out / exit
Use: masked line reveal (110 -> 0). Ease role: long settle, premium landing. Timing: 50-250ms, directional.
```js
tl.to(".target", { yPercent: /* value in % */,
  duration: 0.18, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G357 — yPercent / expo.out / settle
Use: masked line reveal (110 -> 0). Ease role: long settle, premium landing. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { yPercent: /* value in % */,
  duration: 0.4, ease: "expo.out" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G358 — yPercent / sine.inOut / entrance
Use: masked line reveal (110 -> 0). Ease role: camera drift / holds. Timing: 350-800ms, then hold.
```js
tl.from(".target", { yPercent: /* value in % */,
  duration: 0.55, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G359 — yPercent / sine.inOut / exit
Use: masked line reveal (110 -> 0). Ease role: camera drift / holds. Timing: 50-250ms, directional.
```js
tl.to(".target", { yPercent: /* value in % */,
  duration: 0.18, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
```

### G360 — yPercent / sine.inOut / settle
Use: masked line reveal (110 -> 0). Ease role: camera drift / holds. Timing: overshoot-free landing into rest state.
```js
tl.fromTo(".target", { yPercent: /* value in % */,
  duration: 0.4, ease: "sine.inOut" }, "beatLabel");
// Verify: frames at start / midpoint / landing; protagonist continuity intact;
// no layout properties animated per-frame; locked beats untouched.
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

### 4x3 grid

| c1 | c2 | c3 | c4 |
|---|---|---|---|
| 108ms | 67ms | 67ms | 108ms |
| 90ms | 30ms | 30ms | 90ms |
| 108ms | 67ms | 67ms | 108ms |

### 6x4 grid

| c1 | c2 | c3 | c4 | c5 | c6 |
|---|---|---|---|---|---|
| 175ms | 127ms | 95ms | 95ms | 127ms | 175ms |
| 153ms | 95ms | 42ms | 42ms | 95ms | 153ms |
| 153ms | 95ms | 42ms | 42ms | 95ms | 153ms |
| 175ms | 127ms | 95ms | 95ms | 127ms | 175ms |

### 8x5 grid

| c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 |
|---|---|---|---|---|---|---|---|
| 242ms | 192ms | 150ms | 124ms | 124ms | 150ms | 192ms | 242ms |
| 218ms | 162ms | 108ms | 67ms | 67ms | 108ms | 162ms | 218ms |
| 210ms | 150ms | 90ms | 30ms | 30ms | 90ms | 150ms | 210ms |
| 218ms | 162ms | 108ms | 67ms | 67ms | 108ms | 162ms | 218ms |
| 242ms | 192ms | 150ms | 124ms | 124ms | 150ms | 192ms | 242ms |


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

### B002 — chaos opening / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B003 — chaos opening / 16:9 1920x1080 / technical
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B004 — chaos opening / 9:16 1080x1920 / calm premium
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B005 — chaos opening / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B006 — chaos opening / 9:16 1080x1920 / technical
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B007 — chaos opening / 1:1 1080x1080 / calm premium
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B008 — chaos opening / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B009 — chaos opening / 1:1 1080x1080 / technical
```js
tl.addLabel("chaos_opening")
  .from(".beat-chaos-opening .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "chaos_opening")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-chaos-opening",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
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
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B011 — claim headline / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B012 — claim headline / 16:9 1920x1080 / technical
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B013 — claim headline / 9:16 1080x1920 / calm premium
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B014 — claim headline / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B015 — claim headline / 9:16 1080x1920 / technical
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B016 — claim headline / 1:1 1080x1080 / calm premium
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B017 — claim headline / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B018 — claim headline / 1:1 1080x1080 / technical
```js
tl.addLabel("claim_headline")
  .from(".beat-claim-headline .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "claim_headline")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-claim-headline",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B019 — UI reveal / 16:9 1920x1080 / calm premium
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B020 — UI reveal / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B021 — UI reveal / 16:9 1920x1080 / technical
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B022 — UI reveal / 9:16 1080x1920 / calm premium
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B023 — UI reveal / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B024 — UI reveal / 9:16 1080x1920 / technical
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B025 — UI reveal / 1:1 1080x1080 / calm premium
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B026 — UI reveal / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B027 — UI reveal / 1:1 1080x1080 / technical
```js
tl.addLabel("UI_reveal")
  .from(".beat-UI-reveal .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "UI_reveal")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-UI-reveal",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B028 — cursor task / 16:9 1920x1080 / calm premium
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B029 — cursor task / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B030 — cursor task / 16:9 1920x1080 / technical
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B031 — cursor task / 9:16 1080x1920 / calm premium
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B032 — cursor task / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B033 — cursor task / 9:16 1080x1920 / technical
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B034 — cursor task / 1:1 1080x1080 / calm premium
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B035 — cursor task / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B036 — cursor task / 1:1 1080x1080 / technical
```js
tl.addLabel("cursor_task")
  .from(".beat-cursor-task .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "cursor_task")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-cursor-task",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B037 — morph / 16:9 1920x1080 / calm premium
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B038 — morph / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B039 — morph / 16:9 1920x1080 / technical
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B040 — morph / 9:16 1080x1920 / calm premium
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B041 — morph / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B042 — morph / 9:16 1080x1920 / technical
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B043 — morph / 1:1 1080x1080 / calm premium
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B044 — morph / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B045 — morph / 1:1 1080x1080 / technical
```js
tl.addLabel("morph")
  .from(".beat-morph .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "morph")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-morph",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B046 — counter proof / 16:9 1920x1080 / calm premium
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B047 — counter proof / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B048 — counter proof / 16:9 1920x1080 / technical
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B049 — counter proof / 9:16 1080x1920 / calm premium
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B050 — counter proof / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B051 — counter proof / 9:16 1080x1920 / technical
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B052 — counter proof / 1:1 1080x1080 / calm premium
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B053 — counter proof / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B054 — counter proof / 1:1 1080x1080 / technical
```js
tl.addLabel("counter_proof")
  .from(".beat-counter-proof .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "counter_proof")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-counter-proof",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B055 — diagram build / 16:9 1920x1080 / calm premium
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B056 — diagram build / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B057 — diagram build / 16:9 1920x1080 / technical
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B058 — diagram build / 9:16 1080x1920 / calm premium
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B059 — diagram build / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B060 — diagram build / 9:16 1080x1920 / technical
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B061 — diagram build / 1:1 1080x1080 / calm premium
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B062 — diagram build / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B063 — diagram build / 1:1 1080x1080 / technical
```js
tl.addLabel("diagram_build")
  .from(".beat-diagram-build .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "diagram_build")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-diagram-build",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B064 — approval flow / 16:9 1920x1080 / calm premium
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B065 — approval flow / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B066 — approval flow / 16:9 1920x1080 / technical
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B067 — approval flow / 9:16 1080x1920 / calm premium
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B068 — approval flow / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B069 — approval flow / 9:16 1080x1920 / technical
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B070 — approval flow / 1:1 1080x1080 / calm premium
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B071 — approval flow / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B072 — approval flow / 1:1 1080x1080 / technical
```js
tl.addLabel("approval_flow")
  .from(".beat-approval-flow .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "approval_flow")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-approval-flow",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B073 — scale-out / 16:9 1920x1080 / calm premium
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B074 — scale-out / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B075 — scale-out / 16:9 1920x1080 / technical
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B076 — scale-out / 9:16 1080x1920 / calm premium
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B077 — scale-out / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B078 — scale-out / 9:16 1080x1920 / technical
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B079 — scale-out / 1:1 1080x1080 / calm premium
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B080 — scale-out / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B081 — scale-out / 1:1 1080x1080 / technical
```js
tl.addLabel("scale-out")
  .from(".beat-scale-out .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "scale-out")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-scale-out",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B082 — logo lockup / 16:9 1920x1080 / calm premium
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B083 — logo lockup / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B084 — logo lockup / 16:9 1920x1080 / technical
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B085 — logo lockup / 9:16 1080x1920 / calm premium
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B086 — logo lockup / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B087 — logo lockup / 9:16 1080x1920 / technical
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B088 — logo lockup / 1:1 1080x1080 / calm premium
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B089 — logo lockup / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B090 — logo lockup / 1:1 1080x1080 / technical
```js
tl.addLabel("logo_lockup")
  .from(".beat-logo-lockup .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "logo_lockup")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-logo-lockup",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B091 — quiet close / 16:9 1920x1080 / calm premium
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B092 — quiet close / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B093 — quiet close / 16:9 1920x1080 / technical
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B094 — quiet close / 9:16 1080x1920 / calm premium
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B095 — quiet close / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B096 — quiet close / 9:16 1080x1920 / technical
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B097 — quiet close / 1:1 1080x1080 / calm premium
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B098 — quiet close / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B099 — quiet close / 1:1 1080x1080 / technical
```js
tl.addLabel("quiet_close")
  .from(".beat-quiet-close .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "quiet_close")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-quiet-close",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B100 — world flip / 16:9 1920x1080 / calm premium
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B101 — world flip / 16:9 1920x1080 / energetic launch
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B102 — world flip / 16:9 1920x1080 / technical
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1920x1080: recompose staging for 16:9; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B103 — world flip / 9:16 1080x1920 / calm premium
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B104 — world flip / 9:16 1080x1920 / energetic launch
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B105 — world flip / 9:16 1080x1920 / technical
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1920: recompose staging for 9:16; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B106 — world flip / 1:1 1080x1080 / calm premium
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.65, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 1.1 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B107 — world flip / 1:1 1080x1080 / energetic launch
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.42, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 0.7 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
```

### B108 — world flip / 1:1 1080x1080 / technical
```js
tl.addLabel("world_flip")
  .from(".beat-world-flip .item",
        { y: 32, autoAlpha: 0, filter: "blur(6px)",
           duration: 0.5, stagger: 0.07, ease: "power3.out" }, "world_flip")
  .to({}, { duration: 0.9 })  // hold: empty timeline time
  .to(".beat-world-flip",
      { y: -18, autoAlpha: 0, duration: 0.18, ease: "power2.in" });
// Stage 1080x1080: recompose staging for 1:1; protagonist continuous with
// previous beat; SFX (if any) on the landing, keyed to this label.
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

### 009 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / x/y
Symptom in x/y animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 010 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / scale
Symptom in scale animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 011 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / rotationY
Symptom in rotationY animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 012 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / autoAlpha
Symptom in autoAlpha animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 013 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / filter blur
Symptom in filter blur animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 014 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / clipPath
Symptom in clipPath animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 015 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / strokeDashoffset
Symptom in strokeDashoffset animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 016 — ('seeking backwards looks different', 'side effect in onUpdate/onComplete; make state a pure function of timeline time') / counter text
Symptom in counter text animation: seeking backwards looks different. First fix: side effect in onUpdate/onComplete; make state a pure function of timeline time. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 017 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / x/y
Symptom in x/y animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 018 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / scale
Symptom in scale animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 019 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / rotationY
Symptom in rotationY animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 020 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / autoAlpha
Symptom in autoAlpha animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 021 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / filter blur
Symptom in filter blur animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 022 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / clipPath
Symptom in clipPath animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 023 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / strokeDashoffset
Symptom in strokeDashoffset animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 024 — ('text pops / reflows mid-render', 'font not loaded before build; await document.fonts.ready, subset weights') / counter text
Symptom in counter text animation: text pops / reflows mid-render. First fix: font not loaded before build; await document.fonts.ready, subset weights. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 025 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / x/y
Symptom in x/y animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 026 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / scale
Symptom in scale animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 027 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / rotationY
Symptom in rotationY animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 028 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / autoAlpha
Symptom in autoAlpha animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 029 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / filter blur
Symptom in filter blur animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 030 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / clipPath
Symptom in clipPath animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 031 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / strokeDashoffset
Symptom in strokeDashoffset animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 032 — ('cursor path offset from target', 'align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin') / counter text
Symptom in counter text animation: cursor path offset from target. First fix: align/alignOrigin mismatch or scaled parent; convertCoordinates, check transformOrigin. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 033 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / x/y
Symptom in x/y animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 034 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / scale
Symptom in scale animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 035 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / rotationY
Symptom in rotationY animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 036 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / autoAlpha
Symptom in autoAlpha animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 037 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / filter blur
Symptom in filter blur animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 038 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / clipPath
Symptom in clipPath animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 039 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / strokeDashoffset
Symptom in strokeDashoffset animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 040 — ('blur looks muddy, render slow', 'radius too large over too much area; cap 8-16px at 1080p, shorten duration') / counter text
Symptom in counter text animation: blur looks muddy, render slow. First fix: radius too large over too much area; cap 8-16px at 1080p, shorten duration. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 041 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / x/y
Symptom in x/y animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 042 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / scale
Symptom in scale animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 043 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / rotationY
Symptom in rotationY animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 044 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / autoAlpha
Symptom in autoAlpha animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 045 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / filter blur
Symptom in filter blur animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 046 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / clipPath
Symptom in clipPath animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 047 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / strokeDashoffset
Symptom in strokeDashoffset animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 048 — ('stagger order wrong', 'grid/from settings; reading order for type, from:center for grids') / counter text
Symptom in counter text animation: stagger order wrong. First fix: grid/from settings; reading order for type, from:center for grids. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 049 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / x/y
Symptom in x/y animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 050 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / scale
Symptom in scale animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 051 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / rotationY
Symptom in rotationY animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 052 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / autoAlpha
Symptom in autoAlpha animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 053 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / filter blur
Symptom in filter blur animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 054 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / clipPath
Symptom in clipPath animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 055 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / strokeDashoffset
Symptom in strokeDashoffset animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 056 — ('counter digits jitter', 'proportional figures; font-variant-numeric: tabular-nums') / counter text
Symptom in counter text animation: counter digits jitter. First fix: proportional figures; font-variant-numeric: tabular-nums. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 057 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / x/y
Symptom in x/y animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 058 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / scale
Symptom in scale animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 059 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / rotationY
Symptom in rotationY animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 060 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / autoAlpha
Symptom in autoAlpha animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 061 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / filter blur
Symptom in filter blur animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 062 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / clipPath
Symptom in clipPath animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 063 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / strokeDashoffset
Symptom in strokeDashoffset animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 064 — ('morph distorts text', 'scaleX/scaleY on text container; morph the card, crossfade the text') / counter text
Symptom in counter text animation: morph distorts text. First fix: scaleX/scaleY on text container; morph the card, crossfade the text. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 065 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / x/y
Symptom in x/y animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 066 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / scale
Symptom in scale animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 067 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / rotationY
Symptom in rotationY animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 068 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / autoAlpha
Symptom in autoAlpha animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 069 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / filter blur
Symptom in filter blur animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 070 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / clipPath
Symptom in clipPath animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 071 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / strokeDashoffset
Symptom in strokeDashoffset animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 072 — ('hold feels dead', 'add micro-drift camera (sine.inOut, tiny scale) — never new information') / counter text
Symptom in counter text animation: hold feels dead. First fix: add micro-drift camera (sine.inOut, tiny scale) — never new information. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 073 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / x/y
Symptom in x/y animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 074 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / scale
Symptom in scale animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 075 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / rotationY
Symptom in rotationY animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 076 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / autoAlpha
Symptom in autoAlpha animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 077 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / filter blur
Symptom in filter blur animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 078 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / clipPath
Symptom in clipPath animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 079 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / strokeDashoffset
Symptom in strokeDashoffset animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.

### 080 — ('exit feels like a fade', 'directional exit toward next focus, 50-250ms, slight blur/scale') / counter text
Symptom in counter text animation: exit feels like a fade. First fix: directional exit toward next focus, 50-250ms, slight blur/scale. Diagnose by seeking the master timeline to the beat label and stepping frame by frame; extract frames at start/midpoint/landing and compare spacing against the easing table. Change one variable, re-render the beat, and confirm determinism (two renders, identical frames) before reviewing timing. Keep defaults on the timeline; document any per-tween ease override with a reason.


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

### 009 — line mask reveal / free/manual
Need: line mask reveal. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 010 — line mask reveal / Club plugin
Need: line mask reveal. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 011 — line mask reveal / CSS-only
Need: line mask reveal. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 012 — line mask reveal / SVG-native
Need: line mask reveal. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 013 — path travel / free/manual
Need: path travel. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 014 — path travel / Club plugin
Need: path travel. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 015 — path travel / CSS-only
Need: path travel. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 016 — path travel / SVG-native
Need: path travel. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 017 — line draw / free/manual
Need: line draw. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 018 — line draw / Club plugin
Need: line draw. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 019 — line draw / CSS-only
Need: line draw. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 020 — line draw / SVG-native
Need: line draw. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 021 — shape morph / free/manual
Need: shape morph. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 022 — shape morph / Club plugin
Need: shape morph. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 023 — shape morph / CSS-only
Need: shape morph. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 024 — shape morph / SVG-native
Need: shape morph. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 025 — layout flip / free/manual
Need: layout flip. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 026 — layout flip / Club plugin
Need: layout flip. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 027 — layout flip / CSS-only
Need: layout flip. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 028 — layout flip / SVG-native
Need: layout flip. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 029 — counter / free/manual
Need: counter. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 030 — counter / Club plugin
Need: counter. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 031 — counter / CSS-only
Need: counter. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 032 — counter / SVG-native
Need: counter. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 033 — camera push / free/manual
Need: camera push. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 034 — camera push / Club plugin
Need: camera push. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 035 — camera push / CSS-only
Need: camera push. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 036 — camera push / SVG-native
Need: camera push. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 037 — masked wipe / free/manual
Need: masked wipe. Route: free/manual. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 038 — masked wipe / Club plugin
Need: masked wipe. Route: Club plugin. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 039 — masked wipe / CSS-only
Need: masked wipe. Route: CSS-only. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.

### 040 — masked wipe / SVG-native
Need: masked wipe. Route: SVG-native. Decide by determinism first (pure function of timeline time), then render cost (transform/opacity before paint/layout), then code size. Fixed stage size means manual splitting and dashoffset techniques never need reflow handling. Register plugins explicitly, keep defaults on the timeline, and verify with frame extraction at beat labels plus a two-render determinism check.


## Appendix I: composition architecture patterns

Structuring compositions so beats, formats, and revisions stay manageable.

### 001 — one master timeline / 16:9 master
Architecture: one master timeline for 16:9 master. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 002 — one master timeline / 9:16 recompose
Architecture: one master timeline for 9:16 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 003 — one master timeline / 1:1 recompose
Architecture: one master timeline for 1:1 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 004 — one master timeline / multi-format set
Architecture: one master timeline for multi-format set. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 005 — nested beat timelines / 16:9 master
Architecture: nested beat timelines for 16:9 master. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 006 — nested beat timelines / 9:16 recompose
Architecture: nested beat timelines for 9:16 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 007 — nested beat timelines / 1:1 recompose
Architecture: nested beat timelines for 1:1 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 008 — nested beat timelines / multi-format set
Architecture: nested beat timelines for multi-format set. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 009 — data-driven beats / 16:9 master
Architecture: data-driven beats for 16:9 master. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 010 — data-driven beats / 9:16 recompose
Architecture: data-driven beats for 9:16 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 011 — data-driven beats / 1:1 recompose
Architecture: data-driven beats for 1:1 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 012 — data-driven beats / multi-format set
Architecture: data-driven beats for multi-format set. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 013 — shared visual system module / 16:9 master
Architecture: shared visual system module for 16:9 master. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 014 — shared visual system module / 9:16 recompose
Architecture: shared visual system module for 9:16 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 015 — shared visual system module / 1:1 recompose
Architecture: shared visual system module for 1:1 recompose. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 016 — shared visual system module / multi-format set
Architecture: shared visual system module for multi-format set. Labels equal beat-sheet names; defaults (ease, durations) live in one place; staging constants (accent, radius, shadow, type scale) are CSS variables. Randomness is seeded and precomputed, fonts load before build, and the timeline is exposed for QC seeking. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.
