// Cursor as actor: bezier hop, dwell, click dip. Needs MotionPathPlugin.
function cursorHop(tl, cursor, points, at, dur=.7){
  tl.to(cursor,{motionPath:{path:points,curviness:1.4},
    duration:dur,ease:"power2.inOut"},at);
}
function cursorClick(tl, cursor, ripple, at){
  tl.to(cursor,{scale:.85,duration:.09,ease:"power2.in"},at)
    .to(cursor,{scale:1,duration:.12,ease:"power2.out"},at+.09)
    .fromTo(ripple,{scale:0,opacity:.7},{scale:2.4,opacity:0,duration:.45,ease:"power2.out"},at);
}
// Full beat: hop -> dwell 350ms -> click
function cursorBeat(tl, cursor, ripple, points, at){
  cursorHop(tl,cursor,points,at,.7);
  cursorClick(tl,cursor,ripple,at+1.05); // 700 hop + 350 dwell
}
// Selection box drag: box lags cursor ~80ms, guides follow box
function selectionDrag(tl, box, cursor, to, at){
  tl.to(cursor,{x:to.x,y:to.y,duration:.9,ease:"power2.inOut"},at)
    .to(box,{width:to.w,height:to.h,rotation:to.r||0,duration:.9,ease:"power2.inOut"},at+.08);
}
