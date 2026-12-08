#!/usr/bin/env python3
"""Motion-energy + cut detection for a reference video.
Usage: python3 motion_energy.py ref.mp4 [--fps 30]
Needs: ffmpeg on PATH, Pillow (pip install pillow).
Outputs per-second mean diff, detected cuts, longest holds."""
import subprocess, sys, os, tempfile
from PIL import Image
import io

def frames(path, fps):
    cmd=["ffmpeg","-v","error","-i",path,"-vf",f"fps={fps},scale=160:-1",
         "-f","image2pipe","-vcodec","png","-"]
    data=subprocess.check_output(cmd)
    imgs=[]; buf=b""
    # split PNG stream by signature
    sig=b"\x89PNG\r\n\x1a\n"; parts=data.split(sig)
    for p in parts[1:]:
        imgs.append(Image.open(io.BytesIO(sig+p)).convert("L"))
    return imgs

def main():
    path=sys.argv[1]; fps=30
    if "--fps" in sys.argv: fps=int(sys.argv[sys.argv.index("--fps")+1])
    imgs=frames(path,fps); diffs=[]
    for a,b in zip(imgs,imgs[1:]):
        pa,pb=list(a.getdata()),list(b.getdata())
        diffs.append(sum(abs(x-y) for x,y in zip(pa,pb))/len(pa))
    print(f"frames={len(imgs)} fps={fps} mean_diff={sum(diffs)/max(len(diffs),1):.2f}")
    cuts=[(i/fps,round(d,1)) for i,d in enumerate(diffs) if d>25]
    print("likely cuts (t,diff):",cuts)
    # holds: runs of diff<0.5
    run=0; holds=[]
    for i,d in enumerate(diffs):
        run=run+1 if d<0.5 else 0
        if run>=fps//2 and (i+1==len(diffs) or diffs[i+1]>=0.5):
            holds.append((round((i-run+1)/fps,2),round(run/fps,2)))
    print("holds >=0.5s (start,dur):",holds)
    spikes=sorted(enumerate(diffs),key=lambda x:-x[1])[:10]
    print("top motion spikes (t,diff):",[(round(i/fps,2),round(d,1)) for i,d in sorted(spikes)])

if __name__=="__main__": main()
