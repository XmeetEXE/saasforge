// Kinetic type recipes. Headline words pre-split into .word spans,
// keyword span has .accent class.
// Word stagger entrance: tinted/blurred -> settled (150-300ms stagger)
function wordEntrance(tl, sel, at=0){
  tl.fromTo(sel,{y:40,opacity:0,filter:"blur(12px)",scale:1.15,color:"var(--accent)"},
    {y:0,opacity:1,filter:"blur(0px)",scale:1,color:"var(--ink)",
     duration:.45,ease:"power3.out",stagger:.22},at);
}
// Word blur-scale swap (400-500ms, overlap -250ms)
function wordSwap(tl,outSel,inSel,at){
  tl.to(outSel,{scale:.6,filter:"blur(10px)",opacity:0,duration:.45,ease:"power3.in"},at)
    .fromTo(inSel,{scale:1.6,filter:"blur(12px)",opacity:0},
      {scale:1,filter:"blur(0px)",opacity:1,duration:.5,ease:"power3.out"},at+.25);
}
// Typing tint-settle (45-60ms/char, caret stays)
function typing(tl, el, text, at, msPerChar=55){
  const state={n:0};
  tl.to(state,{n:text.length,duration:text.length*msPerChar/1000,ease:"none",
    onUpdate:()=>{ el.textContent=text.slice(0,Math.round(state.n)); }},at);
}
// Scramble decode (resolve L->R 50-70ms/char)
function scramble(tl, el, text, at, msPerChar=60){
  const chars="!<>-_\/[]{}=+*^?#"; const state={p:0};
  tl.to(state,{p:1,duration:text.length*msPerChar/1000+0.3,ease:"none",
    onUpdate:()=>{ const done=Math.floor(state.p*text.length);
      el.textContent=text.split("").map((c,i)=> i<done?c:chars[Math.floor(Math.random()*chars.length)]).join(""); }},at);
}
// Giant cropped type pan (1.7-3.6s)
function giantPan(tl, sel, at){
  tl.fromTo(sel,{xPercent:60,filter:"blur(0px)"},
    {xPercent:-160,duration:3.2,ease:"power2.inOut"},at);
}
// Type exit: blur + drift (never plain fade)
function typeExit(tl, sel, at){
  tl.to(sel,{y:-30,filter:"blur(10px)",opacity:0,duration:.25,ease:"power2.in"},at);
}
