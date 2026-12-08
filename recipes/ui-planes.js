// 3D UI planes, deck, conveyor, tunnel. Wrapper needs perspective:1200px.
// Tilted plane corrects to front on camera push (~2.5s)
function tiltedPlane(tl, sel, at){
  tl.fromTo(sel,{rotationX:18,rotationY:-28,scale:.92,opacity:0},
    {rotationX:4,rotationY:-4,scale:1.05,opacity:1,duration:2.2,ease:"power2.out"},at);
}
// Exit past camera with blur
function exitPastCamera(tl, sel, at){
  tl.to(sel,{scale:1.6,filter:"blur(14px)",opacity:0,duration:.45,ease:"power3.in"},at);
}
// Deck fan (origin bottom, stagger 15-20ms)
function deckFan(tl, sel, at){
  tl.fromTo(sel,{rotationY:-40,rotationZ:-6,opacity:0},
    {rotationY:0,rotationZ:i=>(i-2)*4,opacity:1,duration:.7,
     ease:"power3.out",stagger:.018,transformOrigin:"50% 100%"},at);
}
// Card conveyor (centre scale 1.25, neighbours blur, dwell .8 move .45)
function conveyor(tl, track, cards, at, steps=3){
  for(let s=0;s<steps;s++){
    tl.to(track,{xPercent:-(s+1)*33.33,duration:.45,ease:"power3.inOut"},at+s*1.25);
  }
  tl.to(cards,{filter:"blur(0px)",duration:.3},at);
}
// Tunnel dolly (container scale, centre text counter-scales)
function tunnel(tl, wrap, centre, at){
  tl.to(wrap,{scale:1.9,duration:2.3,ease:"power2.inOut"},at)
    .to(centre,{scale:.62,duration:2.3,ease:"power2.inOut"},at)
    .to(wrap,{scale:3.2,filter:"blur(10px)",opacity:0,duration:.7,ease:"power3.in"},at+2.3);
}
// Object into UI drop zone
function objectIntoUI(tl, obj, zone, at){
  tl.to(obj,{scale:.35,duration:.4,ease:"power2.in"},at)
    .to(zone,{boxShadow:"0 0 60px var(--accent)",duration:.3,yoyo:true,repeat:1},at+.4);
}
// Glass material (CSS): background:color-mix(in srgb,var(--accent) 18%,transparent);
// backdrop-filter:blur(12px); border:1px solid rgba(255,255,255,.35);
