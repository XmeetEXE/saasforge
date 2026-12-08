// Logo reveals + quiet lockup (hold >=1.5s, longest hold).
// Draw-on + fill sweep + click ignite
function logoDrawOn(tl, path, fill, bloom, at){
  const len=path.getTotalLength();
  tl.fromTo(path,{strokeDasharray:len,strokeDashoffset:len},
      {strokeDashoffset:0,duration:.6,ease:"power2.out"},at)
    .fromTo(fill,{opacity:0},{opacity:1,duration:.5,ease:"power2.out"},at+.5)
    .fromTo(bloom,{scale:0,opacity:.8},{scale:2.2,opacity:0,duration:.6,ease:"power2.out"},at+.8);
}
// Oversize blur -> shrink lockup (.7s expo.out)
function lockupShrink(tl, logo, at){
  tl.fromTo(logo,{scale:2.4,filter:"blur(18px)",opacity:0},
    {scale:1,filter:"blur(0px)",opacity:1,duration:.7,ease:"expo.out"},at);
}
// Wordmark char stagger 50-70ms
function wordmark(tl, chars, at){
  tl.fromTo(chars,{y:26,opacity:0,filter:"blur(8px)"},
    {y:0,opacity:1,filter:"blur(0px)",duration:.45,ease:"power3.out",stagger:.055},at);
}
// Hold helper: literal empty time (resist filling)
function hold(tl, seconds){ tl.to({},{duration:seconds}); }
