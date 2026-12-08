# HyperFrames + GSAP setup
HyperFrames renders HTML/CSS/GSAP compositions to video deterministically —
ideal for this grammar (type, UI planes, morphs, counters).
## Install (Node 18+)
```bash
npm install -g hyperframes   # or use npx hyperframes
npx hyperframes init my-film
cd my-film
npx hyperframes preview      # live preview
npx hyperframes render       # render to mp4
```
Check the project README of your installed version for exact flags; CLIs evolve.
## Composition skeleton
```html
<div id="stage" style="width:1920px;height:1080px;position:relative;overflow:hidden;background:#0b0b12">
  <div id="bg"></div>        <!-- rings/grid/glow, slow drift -->
  <div id="ui"></div>        <!-- tilted UI plane -->
  <div id="type"></div>      <!-- kinetic headline -->
  <div id="hero"></div>      <!-- protagonist object -->
  <div id="cursor"></div>
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/MotionPathPlugin.min.js"></script>
<script>
gsap.registerPlugin(MotionPathPlugin);
const tl = gsap.timeline({defaults:{ease:"power3.out"}});
// Build beats per docs/04 + ms specs in docs/05. Holds = empty timeline time.
</script>
```
## Rules that matter
- One accent CSS variable; semantic colours as variables too.
- Perspective wrapper for UI planes (`perspective:1200px`).
- Split headline words into spans for stagger; keyword span accent class.
- Deterministic: no Date.now()/Math.random() without seed in render path.
- Render 60fps for snappy UI; 30fps acceptable. 1920x1080 master.
- Alternatives: Remotion (React, data-driven, heavier), After Effects
  (industry standard, manual), Blender/C4D for true 3D hero assets.
