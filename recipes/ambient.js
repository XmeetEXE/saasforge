// Background actor + camera. Slow drift, never frozen, never competing.
function bgDrift(tl, sel, dur=24){
  tl.to(sel,{x:30,y:-20,rotation:2,duration:dur,ease:"sine.inOut",yoyo:true,repeat:1},0);
}
function cameraPush(tl, stage, at, dur=3){
  tl.to(stage,{scale:1.06,duration:dur,ease:"power2.inOut"},at);
}
function microDrift(tl, stage, at, dur=2){
  tl.to(stage,{scale:"+=0.015",x:6,duration:dur,ease:"sine.inOut"},at);
}
function bob(tl, sel, at=0){
  tl.to(sel,{y:-6,duration:1.6,ease:"sine.inOut",yoyo:true,repeat:5,stagger:.15},at);
}
// Callout outline draw ~500ms, emerges from annotated element
function callout(tl, box, label, at){
  tl.fromTo(box,{scale:.6,opacity:0},{scale:1,opacity:1,duration:.5,ease:"power3.out"},at)
    .fromTo(label,{y:12,opacity:0},{y:0,opacity:1,duration:.4,ease:"power3.out"},at+.25);
}
