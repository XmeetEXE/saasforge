// Pain spatial -> order. Pills/chips/cards pile, then collapse.
// Pill chaos: readable stagger 570-700ms for hook, 100-200ms for UI pops
function pillChaos(tl, sel, at, stagger=.6){
  tl.fromTo(sel,{y:-120,opacity:0,rotation:()=>gsap.utils.random(-14,14)},
    {y:0,opacity:1,rotation:()=>gsap.utils.random(-4,4),
     duration:.55,ease:"back.out(1.4)",stagger},at);
}
// Chip swarm collapse to centre point (protagonist birth)
function swarmCollapse(tl, sel, at){
  tl.to(sel,{x:0,y:0,scale:0,filter:"blur(6px)",opacity:0,
    duration:.7,ease:"power2.in",stagger:.03},at);
}
// Card multiply ("many" without listing)
function cardMultiply(tl, sel, at){
  tl.fromTo(sel,{scale:.6,opacity:0},{scale:1,opacity:1,duration:.5,
    ease:"back.out(1.4)",stagger:.12},at);
}
// Ghost grid + bouncing dot (amplitude decay 400->150ms intervals)
function ghostDot(tl, dot, at){
  [120,80,45,20].forEach((h,i)=>{
    tl.to(dot,{y:-h,duration:.2,ease:"power2.out"},at+i*.32)
      .to(dot,{y:0,duration:.16,ease:"power2.in"},at+i*.32+.2);
  });
}
// Headline splits, product walks in
function headlineSplit(tl, left, right, card, at){
  tl.to(left,{x:-260,duration:.6,ease:"power3.inOut"},at)
    .to(right,{x:260,duration:.6,ease:"power3.inOut"},at)
    .fromTo(card,{scale:.7,opacity:0,filter:"blur(8px)"},
      {scale:1,opacity:1,filter:"blur(0px)",duration:.7,ease:"power3.out"},at+.15);
}
