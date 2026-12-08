// Diagrams that act live.
// Status thread: line draw, dot pop, pill expands, check draws
function statusThread(tl, line, dots, pills, at){
  tl.fromTo(line,{scaleY:0,transformOrigin:"top"},{scaleY:1,duration:1.2,ease:"power2.out"},at)
    .fromTo(dots,{scale:0},{scale:1,duration:.35,ease:"back.out(1.7)",stagger:.3},at+.2)
    .fromTo(pills,{scaleX:0,transformOrigin:"left",opacity:0},
      {scaleX:1,opacity:1,duration:.5,ease:"power3.out",stagger:.3},at+.3);
}
// Orbit ring: pills pop by angle, container rotates, pills counter-rotate
function orbitRing(tl, ring, pills, at){
  tl.fromTo(ring,{opacity:0,scale:.8},{opacity:1,scale:1,duration:.8,ease:"power3.out"},at)
    .fromTo(pills,{scale:0},{scale:1,duration:.45,ease:"back.out(1.7)",stagger:.25},at+.3)
    .to(ring,{rotation:24,duration:4,ease:"none"},at+.8)
    .to(pills,{rotation:-24,duration:4,ease:"none"},at+.8);
}
// Scan sweep + field boxes stagger
function scan(tl, sweep, fields, at){
  tl.fromTo(sweep,{yPercent:-100},{yPercent:100,duration:.8,ease:"power2.inOut"},at)
    .fromTo(fields,{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,
      ease:"back.out(1.7)",stagger:.18},at+.2);
}
// Neon border travel (CSS): conic-gradient rotating angle + blurred copy.
// @property --a {syntax:'<angle>';initial-value:0deg;inherits:false}
// .neon{background:conic-gradient(from var(--a),transparent,var(--accent),transparent)}
// animate --a 0deg->360deg linear infinite via GSAP css var tween.
function neonBorder(tl, sel, at){
  tl.fromTo(sel,{"--a":"0deg"},{"--a":"360deg",duration:2.4,ease:"none",repeat:2},at);
}
// Particle stream scatter -> align
function particleStream(tl, sel, at){
  tl.fromTo(sel,{x:()=>gsap.utils.random(-500,500),y:()=>gsap.utils.random(-300,300),opacity:0},
    {x:0,y:0,opacity:1,duration:.9,ease:"power3.out",stagger:.02},at);
}
