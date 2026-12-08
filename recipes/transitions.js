// Morph-first transitions. Incoming starts 100-400ms early.
// Pill -> ring -> check (~600 + 900 + 350ms)
function pillRingCheck(tl, pill, ring, check, at){
  tl.to(pill,{width:120,height:120,borderRadius:"50%",duration:.6,ease:"power3.inOut"},at)
    .fromTo(ring,{strokeDashoffset:380},{strokeDashoffset:0,duration:.9,ease:"power2.out"},at+.5)
    .fromTo(check,{strokeDashoffset:60},{strokeDashoffset:0,duration:.35,ease:"power2.out"},at+1.35);
}
// Tiles -> dots -> ring -> star (shared nodes, ~1.5s)
function tilesToStar(tl, tiles, ring, star, at){
  tl.to(tiles,{scale:.18,borderRadius:"50%",duration:.3,ease:"power3.in",stagger:.02},at)
    .fromTo(ring,{scale:.4,opacity:0},{scale:1,opacity:1,duration:.6,ease:"power3.out"},at+.35)
    .to(ring,{rotation:90,scale:.6,opacity:0,duration:.47,ease:"power2.in"},at+.95)
    .fromTo(star,{scale:0,rotation:-40},{scale:1,rotation:0,duration:.5,ease:"back.out(1.5)"},at+1.1);
}
// Shrink-to-card (scale .42, radius 24, 800ms)
function shrinkToCard(tl, sel, at){
  tl.to(sel,{scale:.42,borderRadius:24,duration:.8,ease:"power3.inOut"},at);
}
// Sparkle/bloom wipe (swap scene at full coverage)
function bloomWipe(tl, bloom, swapFn, at){
  tl.fromTo(bloom,{scale:0,opacity:1},{scale:3.2,duration:.4,ease:"power3.in",
      onComplete:swapFn},at)
    .to(bloom,{opacity:0,duration:.4,ease:"power2.out"},at+.4);
}
// Zoom-through (origin at button, swap at fill)
function zoomThrough(tl, sel, swapFn, at){
  tl.to(sel,{scale:6,filter:"blur(4px)",duration:.6,ease:"power3.in",onComplete:swapFn},at);
}
// Whip-pan punctuation (~270ms)
function whip(tl, stage, at){
  tl.to(stage,{x:-80,filter:"blur(14px)",duration:.13,ease:"power3.in"},at)
    .fromTo(stage,{x:80},{x:0,filter:"blur(0px)",duration:.14,ease:"power3.out"},at+.13);
}
