// Counters/charts: ease-out, steps shrink, synced to growth.
// Count-up (560-2000ms)
function countUp(tl, el, from, to, at, dur=1.6, fmt=v=>Math.round(v).toLocaleString()){
  const s={v:from};
  tl.to(s,{v:to,duration:dur,ease:"power3.out",
    onUpdate:()=>el.textContent=fmt(s.v)},at);
}
// Progress bar + count + shine sweep, synced
function progress(tl, bar, el, at){
  countUp(tl,el,0,100,at,1.6,v=>Math.round(v)+"%");
  tl.fromTo(bar,{width:"0%"},{width:"100%",duration:1.6,ease:"power3.out"},at);
}
// Chart draw / cliff / recovery (shock fast, relief slow)
function chartStory(tl, line, at){
  const len=line.getTotalLength();
  tl.fromTo(line,{strokeDasharray:len,strokeDashoffset:len},
      {strokeDashoffset:len*.55,duration:1.6,ease:"power2.out"},at)      // draw
    .to(line,{strokeDashoffset:len*.9,duration:.2,ease:"power3.in"},at+1.8) // cliff
    .to(line,{strokeDashoffset:0,duration:2,ease:"power2.out"},at+2.2);    // recovery
}
