# FFmpeg cookbook for motion edits

Copy-paste recipes for loudness, SFX mixing, frame extraction, contact
sheets, motion-energy analysis, encoding, alpha, GIF, and thumbnails.
Assumes a recent FFmpeg (6.x+). Always probe first:

```bash
ffprobe -hide_banner -i input.mp4
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,codec_name,pix_fmt -of default=nw=1 input.mp4
ffprobe -v error -show_entries format=duration,size,bit_rate -of default=nw=1 input.mp4
```

## Loudness: measure, then normalise (two-pass loudnorm)

Target for social/web delivery: **-14 LUFS integrated, true peak <= -1 dBTP**
(platforms normalise around there; louder only gets turned down and can clip
on transcode).

```bash
# Pass 1: measure
ffmpeg -i in.mp4 -vn -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
# Read measured_I, measured_TP, measured_LRA, measured_thresh, offset from JSON.

# Pass 2: apply with measured values (linear mode when possible)
ffmpeg -i in.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1:LRA=11:\
measured_I=-18.4:measured_TP=-3.1:measured_LRA=6.2:measured_thresh=-28.9:\
offset=0.3:linear=true" -c:a aac -b:a 192k out.mp4

# Verify the result, don't trust the command:
ffmpeg -i out.mp4 -vn -af loudnorm=I=-14:TP=-1:print_format=json -f null -
ffmpeg -i out.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | tail -20
```

| Destination | Integrated target | True peak |
|---|---|---|
| Social/web video (general) | -14 LUFS | <= -1 dBTP |
| Podcast-style voice | -16 LUFS | <= -1 dBTP |
| Broadcast (EBU R128) | -23 LUFS | <= -1 dBTP |
| Quiet/premium film feel | -16 to -18 LUFS | <= -1.5 dBTP |

Single-pass loudnorm is acceptable for previews; two-pass for delivery.
If `linear=false` is forced (source too dynamic), expect pumping — fix the
mix (compress peaks) rather than accepting it.

## SFX mix: sparse, placed, ducked

Build the SFX track from a cue list keyed to beat labels/timestamps. Each cue:
file, start time, gain. Delay each cue, trim tails, mix without normalising
away your gains, then limit.

```bash
ffmpeg -i film_silent.mp4 \
  -i whoosh.wav -i click.wav -i land.wav -i logo.wav \
  -filter_complex "
    [1:a]atrim=0:0.6,adelay=3200|3200,volume=0.5[a1];
    [2:a]atrim=0:0.2,adelay=5100|5100,volume=0.7[a2];
    [3:a]atrim=0:0.5,adelay=7800|7800,volume=0.6[a3];
    [4:a]atrim=0:1.2,adelay=21400|21400,volume=0.8[a4];
    [a1][a2][a3][a4]amix=inputs=4:normalize=0,alimiter=limit=0.89[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k film_sfx.mp4
# Then loudnorm two-pass as above. SFX first, loudness last. Always.
```

Rules: one SFX per morph peak/click/landing/logo; if a cue list has more
cues than beats, cut cues. Music (only if licensed and supplied) ducks under
voice/SFX with `sidechaincompress`; never let music set the loudness.

Synthesise placeholder SFX when no library is available:

```bash
# Soft click: short filtered noise burst
ffmpeg -f lavfi -i "anoisesrc=d=0.08:c=pink:a=0.6" -af "highpass=f=1200,afade=t=out:st=0.02:d=0.06" click.wav
# Whoosh: swept bandpass noise
ffmpeg -f lavfi -i "anoisesrc=d=0.5:c=white:a=0.4" -af "bandpass=f=900:w=600,afade=t=in:d=0.15,afade=t=out:st=0.3:d=0.2" whoosh.wav
# Landing thump: decaying sine
ffmpeg -f lavfi -i "sine=frequency=90:d=0.35" -af "afade=t=out:st=0.05:d=0.3,volume=0.8" land.wav
```

## Frame extraction

```bash
# Single frame at time / by frame number
ffmpeg -ss 7.2 -i in.mp4 -frames:v 1 frame_7.2.png
ffmpeg -i in.mp4 -vf "select='eq(n\,432)'" -vsync vfr frame432.png
# Every beat boundary from a list of seconds
for t in 0 2.4 5.1 7.8 11.0 14.6 18.2 21.4; do
  ffmpeg -v error -ss $t -i in.mp4 -frames:v 1 "beat_${t}.png"; done
# 2 fps review strip (small, fast)
ffmpeg -i in.mp4 -vf "fps=2,scale=480:-1" -q:v 4 strip_%03d.jpg
# Scene-change frames only
ffmpeg -i in.mp4 -vf "select='gt(scene\,0.35)',scale=640:-1" -vsync vfr scene_%03d.jpg
```

## Contact sheets

```bash
# 24 frames, 6x4, from a 24s film (1 fps), labelled by drawtext timecode
ffmpeg -i in.mp4 -vf "fps=1,scale=320:180,drawtext=text='%{pts\:hms}':x=8:y=8:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x4:margin=6:padding=4" -frames:v 1 contact.png
# Beat sheet: exact timestamps via select on time
ffmpeg -i in.mp4 -vf "select='eq(t\,0)+eq(t\,2.4)+eq(t\,5.1)',scale=480:-1,tile=3x1" -vsync vfr -frames:v 1 beats.png
```

Read a contact sheet for: protagonist continuity, accent-colour count, hold
frames (near-identical neighbours = hold; no identical neighbours = no rest),
final frame as poster.

## Motion energy (is the rhythm spike-and-hold?)

Frame-difference energy per frame; spikes should cluster at beat transitions
with quiet holds between. Constant medium energy = the classic AI-edit smell.

```bash
ffmpeg -i in.mp4 -vf "tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG" -f null - 2>energy.txt
```

```python
# motion_energy.py — summarise per-second motion energy
import re, statistics
vals = [float(m) for m in re.findall(r"YAVG=([0-9.]+)", open("energy.txt").read())]
fps = 60
for s in range(0, len(vals)//fps):
    chunk = vals[s*fps:(s+1)*fps]
    print(f"{s:3d}s mean={statistics.mean(chunk):6.2f} max={max(chunk):6.2f} "
          f"hold_frames={sum(1 for v in chunk if v < 0.5)}/{fps}")
```

Interpretation: hold seconds show many near-zero frames; transition seconds
spike. A film with no low-energy seconds has no holds — retime before
redecorating. A film with long zero stretches mid-story has dead air.

## Encoding

```bash
# Delivery master (H.264, visually lossless-ish, faststart for web)
ffmpeg -i master.mov -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p \
  -profile:v high -level 4.2 -movflags +faststart -c:a aac -b:a 192k out.mp4
# Smaller social upload (platforms re-encode; give them quality headroom)
ffmpeg -i master.mov -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p \
  -movflags +faststart -c:a aac -b:a 160k social.mp4
# HEVC where supported (smaller, slower)
ffmpeg -i master.mov -c:v libx265 -preset medium -crf 20 -tag:v hvc1 \
  -pix_fmt yuv420p -c:a aac -b:a 160k out_hevc.mp4
# VP9/WebM
ffmpeg -i master.mov -c:v libvpx-vp9 -crf 24 -b:v 0 -row-mt 1 -c:a libopus -b:a 128k out.webm
# AV1 (slow; for archival/small-file where decode support is known)
ffmpeg -i master.mov -c:v libsvtav1 -crf 28 -preset 6 -c:a libopus -b:a 128k out_av1.mp4
# ProRes intermediate (edit/archive)
ffmpeg -i in.mp4 -c:v prores_ks -profile:v 3 -c:a pcm_s16le master.mov
```

CRF guidance: lower = better/bigger. 17-19 delivery, 20-23 preview,
24+ draft only. Preset trades encode time for size at same quality;
`slow` for masters, `medium`/`fast` for iteration. Never encode delivery
from a delivery encode (generation loss) — always from the master.

## Alpha / transparency

```bash
# ProRes 4444 with alpha (editors)
ffmpeg -i comp.mov -c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le alpha.mov
# VP9 WebM with alpha (web overlays)
ffmpeg -i comp.mov -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 2M alpha.webm
# PNG sequence (universal, huge)
ffmpeg -i comp.mov frames/%05d.png
# Check alpha exists:
ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt -of csv=p=0 alpha.mov
```

H.264/MP4 has no alpha. If a client asks for "transparent MP4", deliver
ProRes 4444 or VP9-alpha and explain in one line.

## GIF (palette method, always two-pass)

```bash
ffmpeg -i in.mp4 -vf "fps=15,scale=640:-1:flags=lanczos,palettegen=stats_mode=diff" palette.png
ffmpeg -i in.mp4 -i palette.png -lavfi "fps=15,scale=640:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3" out.gif
```

GIF is for docs/issues/previews. For product pages prefer muted looping
MP4/WebM (10x smaller, better colour).

## Thumbnails / poster frames

```bash
# Most representative frame in first 10s
ffmpeg -ss 0 -t 10 -i in.mp4 -vf "thumbnail=240,scale=1280:720" -frames:v 1 thumb.jpg
# Exact chosen frame, high quality
ffmpeg -ss 21.4 -i in.mp4 -frames:v 1 -q:v 2 poster.jpg
# Side-by-side A/B of two cuts at same timestamp
ffmpeg -ss 7.2 -i a.mp4 -ss 7.2 -i b.mp4 -filter_complex "[0:v]scale=640:360[l];[1:v]scale=640:360[r];[l][r]hstack" -frames:v 1 ab.png
```

## Filter catalog (practical subset)

| Filter | What it does | Example |
|---|---|---|
| loudnorm | EBU R128 loudness normalisation | loudnorm=I=-14:TP=-1:LRA=11 |
| ebur128 | Measure loudness (integrated, TP, LRA) | ebur128=peak=true |
| astats | Audio statistics per channel | astats=metadata=1 |
| volumedetect | Mean/max volume quick check | (analysis filter, no output change) |
| amix | Mix multiple audio inputs | amix=inputs=3:normalize=0 |
| adelay | Delay audio (SFX placement) | adelay=1250|1250 |
| atrim | Trim audio segment | atrim=start=0:end=0.4 |
| afade | Audio fade in/out | afade=t=in:st=0:d=0.05 |
| sidechaincompress | Duck music under voice/SFX | sidechaincompress=threshold=0.02:ratio=8 |
| acompressor | Dynamics compression | acompressor=threshold=-18dB:ratio=3 |
| alimiter | True-peak limiting | alimiter=limit=0.89 |
| aresample | Sample-rate conversion | aresample=48000 |
| aformat | Force sample format/layout | aformat=sample_fmts=fltp:channel_layouts=stereo |
| anullsrc | Generate silence | anullsrc=r=48000:cl=stereo |
| sine | Generate test tone / synth base | sine=frequency=880:duration=0.2 |
| aevalsrc | Synthesise audio by expression | aevalsrc='sin(2*PI*440*t)':d=1 |
| fps | Convert frame rate | fps=30 |
| scale | Resize | scale=1920:1080:flags=lanczos |
| crop | Crop region | crop=1080:1080:(in_w-1080)/2:0 |
| pad | Pad to size with colour | pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black |
| setsar | Set sample aspect ratio | setsar=1 |
| format | Pixel format conversion | format=yuv420p |
| select | Pick frames by expression | select='eq(n\,120)' |
| thumbnail | Pick most representative frame | thumbnail=100 |
| tile | Contact sheet grid | tile=6x4:margin=8:padding=4 |
| drawtext | Burn text/timecode | drawtext=text='%{pts\:hms}':x=24:y=24:fontsize=36:fontcolor=white |
| drawbox | Draw rectangle overlay | drawbox=x=0:y=0:w=iw:h=80:color=black@0.5:t=fill |
| overlay | Composite one video over another | overlay=(W-w)/2:(H-h)/2 |
| xfade | Crossfade/transition between clips | xfade=transition=fade:duration=0.4:offset=5 |
| fade | Fade video in/out | fade=t=in:st=0:d=0.3 |
| gblur / boxblur | Blur | gblur=sigma=12 |
| unsharp | Sharpen | unsharp=5:5:0.8 |
| eq | Brightness/contrast/saturation | eq=contrast=1.05:saturation=1.1 |
| curves | Tone curves | curves=preset=increase_contrast |
| hue | Hue/saturation shift | hue=s=0.9 |
| colorbalance | Colour balance | colorbalance=rs=0.05:bs=-0.05 |
| vignette | Vignette | vignette=PI/5 |
| noise | Film grain | noise=alls=6:allf=t |
| tblend | Blend consecutive frames | tblend=all_mode=difference |
| blend | Blend two streams | blend=all_mode=difference |
| signalstats | Per-frame signal statistics | signalstats |
| metadata / lavfi showinfo | Frame metadata logging | showinfo |
| blackdetect | Detect black segments | blackdetect=d=0.2:pix_th=0.1 |
| freezedetect | Detect frozen segments | freezedetect=n=-60dB:d=1 |
| scdet / select scene | Scene-change detection | select='gt(scene\,0.4)' |
| silencedetect | Detect silent segments | silencedetect=noise=-50dB:d=0.5 |
| palettegen / paletteuse | High-quality GIF palette | palettegen=stats_mode=diff |
| split | Duplicate stream for parallel filters | split[a][b] |
| hstack / vstack / xstack | Stack videos side by side | hstack=inputs=2 |
| loop | Loop a still/clip | loop=loop=-1:size=1 |
| trim / setpts | Trim video, reset timestamps | trim=start=2:end=8,setpts=PTS-STARTPTS |
| atempo / setpts speed | Speed change | setpts=0.5*PTS (2x video) |
| minterpolate | Motion-interpolated fps conversion | minterpolate=fps=60:mi_mode=mci |
| deflicker | Reduce flicker | deflicker=size=5 |
| deshake / vidstab | Stabilisation | vidstabdetect then vidstabtransform |
| chromakey / colorkey | Key out a colour | chromakey=0x00FF00:0.1:0.1 |
| alphamerge | Apply alpha from second stream | alphamerge |
| geq | Per-pixel expression | geq=lum='p(X,Y)' |
| lut3d | Apply 3D LUT | lut3d=file=look.cube |
| zscale / colorspace | Colour-space conversion | zscale=t=bt709:m=bt709:r=tv |
| tonemap | HDR to SDR tonemapping | tonemap=hable |
| hwdownload / hwupload | GPU frame transfer | (hardware pipelines) |
| realtime | Throttle to realtime (streaming tests) | realtime |
| mpdecimate | Drop duplicate frames | mpdecimate |
| decimate | Drop frames to target pattern | decimate=cycle=5 |
| interlace / yadif | Deinterlace legacy sources | yadif=1 |
| rotate | Rotate video | rotate=PI/2 |
| transpose | Transpose/flip axes | transpose=1 |
| hflip / vflip | Mirror | hflip |
| scroll | Scrolling crop window | scroll=h=0.001 |
| zoompan | Ken Burns on stills | zoompan=z='min(zoom+0.0015,1.5)':d=150 |
| perspective | Perspective warp | perspective=x0=0:y0=0:x1=W:y1=40:x2=0:y2=H:x3=W:y3=H-40 |
| lenscorrection | Lens distortion fix | lenscorrection=k1=-0.1:k2=0.05 |
| removegrain / hqdn3d | Denoise | hqdn3d=2:1.5:3:2 |
| nlmeans | High-quality denoise (slow) | nlmeans=s=3:p=7:r=15 |
| deband | Fix gradient banding | deband=1thr=0.02 |
| gradfun | Deband alternative | gradfun=1.2:8 |
| erosion / dilation | Morphological ops (masks) | erosion |
| premultiply | Premultiply alpha | premultiply=inplace=1 |
| unpremultiply | Unpremultiply alpha | unpremultiply |
## Encoding ladder: estimated sizes

Rough H.264 sizes at typical CRF 18-20 for motion-graphics content (flat colour compresses well; grain/noise multiplies size). Use for planning uploads, not as quality promises — measure your own master.
| Resolution | fps | Est. Mb/s | 15s MB | 30s MB | 60s MB |
|---|---|---|---|---|---|
| 640x360 | 24 | 0.5 | 0.9 | 1.9 | 3.7 |
| 640x360 | 30 | 0.6 | 1.2 | 2.3 | 4.7 |
| 640x360 | 60 | 1.0 | 1.8 | 3.6 | 7.3 |
| 854x480 | 24 | 0.9 | 1.7 | 3.3 | 6.6 |
| 854x480 | 30 | 1.1 | 2.1 | 4.2 | 8.3 |
| 854x480 | 60 | 1.7 | 3.2 | 6.5 | 12.9 |
| 1280x720 | 24 | 2.0 | 3.7 | 7.5 | 14.9 |
| 1280x720 | 30 | 2.5 | 4.7 | 9.3 | 18.7 |
| 1280x720 | 60 | 3.9 | 7.3 | 14.5 | 29.0 |
| 1600x900 | 24 | 3.1 | 5.8 | 11.7 | 23.3 |
| 1600x900 | 30 | 3.9 | 7.3 | 14.6 | 29.2 |
| 1600x900 | 60 | 6.0 | 11.3 | 22.7 | 45.4 |
| 1920x1080 | 24 | 4.5 | 8.4 | 16.8 | 33.6 |
| 1920x1080 | 30 | 5.6 | 10.5 | 21.0 | 42.0 |
| 1920x1080 | 60 | 8.7 | 16.3 | 32.7 | 65.3 |
| 2560x1440 | 24 | 8.0 | 14.9 | 29.9 | 59.7 |
| 2560x1440 | 30 | 10.0 | 18.7 | 37.3 | 74.6 |
| 2560x1440 | 60 | 15.5 | 29.0 | 58.1 | 116.1 |
| 3840x2160 | 24 | 17.9 | 33.6 | 67.2 | 134.4 |
| 3840x2160 | 30 | 22.4 | 42.0 | 84.0 | 168.0 |
| 3840x2160 | 60 | 34.8 | 65.3 | 130.6 | 261.3 |
| 1080x1920 | 24 | 4.5 | 8.4 | 16.8 | 33.6 |
| 1080x1920 | 30 | 5.6 | 10.5 | 21.0 | 42.0 |
| 1080x1920 | 60 | 8.7 | 16.3 | 32.7 | 65.3 |
| 1080x1080 | 24 | 2.5 | 4.7 | 9.4 | 18.9 |
| 1080x1080 | 30 | 3.1 | 5.9 | 11.8 | 23.6 |
| 1080x1080 | 60 | 4.9 | 9.2 | 18.4 | 36.7 |
| 1080x1350 | 24 | 3.1 | 5.9 | 11.8 | 23.6 |
| 1080x1350 | 30 | 3.9 | 7.4 | 14.8 | 29.5 |
| 1080x1350 | 60 | 6.1 | 11.5 | 23.0 | 45.9 |
## Diagnostics one-liners

```bash
ffmpeg -i in.mp4 -vf blackdetect=d=0.2:pix_th=0.10 -f null - 2>&1 | grep black
ffmpeg -i in.mp4 -vf freezedetect=n=-60dB:d=1 -f null - 2>&1 | grep freeze
ffmpeg -i in.mp4 -af silencedetect=noise=-50dB:d=0.5 -f null - 2>&1 | grep silence
ffmpeg -i in.mp4 -vf "cropdetect=limit=24:round=2:reset=0" -frames:v 100 -f null - 2>&1 | tail
# Frame count / exact duration
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 in.mp4
# Is faststart set? moov before mdat:
ffprobe -v trace in.mp4 2>&1 | grep -E "type:'(moov|mdat)'" | head
```


## Appendix A: encoding command matrix (H.264)

Pick resolution/fps for the placement, CRF for the purpose (17-19 delivery, 20-23 preview), preset for your time budget. Always encode from the master, never from a delivery file. Estimated size assumes flat motion-graphics content at ~0.09 bits/pixel/frame (30fps) scaling with CRF.

### E001 — 640x360 @ 24fps, CRF 17, preset fast
Est. ~0.7 Mb/s video (~2.5 MB per 30s) for flat motion graphics; grain/noise raises this sharply.
```bash
ffmpeg -i master.mov -vf "scale=640:360:flags=lanczos,fps=24,format=yuv420p" \
  -c:v libx264 -preset fast -crf 17 -profile:v high \
  -movflags +faststart -c:a aac -b:a 192k -ar 48000 out_640x360_24_crf17.mp4
```

### E002 — 640x360 @ 24fps, CRF 17, preset medium
```bash
  -c:v libx264 -preset medium -crf 17 -profile:v high \
```

### E003 — 640x360 @ 24fps, CRF 17, preset slow
```bash
  -c:v libx264 -preset slow -crf 17 -profile:v high \
```

## Appendix B: loudness gain planning

Gain needed = target - measured integrated. If gain pushes true peak above -1 dBTP, limiting/compression must absorb the difference — check before applying.

| Measured | -> -23 | -> -18 | -> -16 | -> -14 | -> -12 |
|---|---|---|---|---|---|
| -30 LUFS | +7 dB | +12 dB | +14 dB | +16 dB | +18 dB |
| -28 LUFS | +5 dB | +10 dB | +12 dB | +14 dB | +16 dB |
| -26 LUFS | +3 dB | +8 dB | +10 dB | +12 dB | +14 dB |
| -24 LUFS | +1 dB | +6 dB | +8 dB | +10 dB | +12 dB |
| -22 LUFS | -1 dB | +4 dB | +6 dB | +8 dB | +10 dB |
| -20 LUFS | -3 dB | +2 dB | +4 dB | +6 dB | +8 dB |
| -18 LUFS | -5 dB | +0 dB | +2 dB | +4 dB | +6 dB |
| -16 LUFS | -7 dB | -2 dB | +0 dB | +2 dB | +4 dB |
| -14 LUFS | -9 dB | -4 dB | -2 dB | +0 dB | +2 dB |
| -12 LUFS | -11 dB | -6 dB | -4 dB | -2 dB | +0 dB |
| -10 LUFS | -13 dB | -8 dB | -6 dB | -4 dB | -2 dB |
| -8 LUFS | -15 dB | -10 dB | -8 dB | -6 dB | -4 dB |

## Appendix C: GIF / thumbnail / contact-sheet size matrix

| GIF width | fps | Filter chain | Use |
|---|---|---|---|
| 320 | 10 | fps=10,scale=320:-1:flags=lanczos | docs/issues |
| 320 | 12 | fps=12,scale=320:-1:flags=lanczos | docs/issues |
| 320 | 15 | fps=15,scale=320:-1:flags=lanczos | docs/issues |
| 320 | 20 | fps=20,scale=320:-1:flags=lanczos | docs/issues |
| 480 | 10 | fps=10,scale=480:-1:flags=lanczos | docs/issues |
| 480 | 12 | fps=12,scale=480:-1:flags=lanczos | docs/issues |
| 480 | 15 | fps=15,scale=480:-1:flags=lanczos | docs/issues |
| 480 | 20 | fps=20,scale=480:-1:flags=lanczos | docs/issues |
| 640 | 10 | fps=10,scale=640:-1:flags=lanczos | docs/issues |
| 640 | 12 | fps=12,scale=640:-1:flags=lanczos | docs/issues |
| 640 | 15 | fps=15,scale=640:-1:flags=lanczos | docs/issues |
| 640 | 20 | fps=20,scale=640:-1:flags=lanczos | docs/issues |
| 800 | 10 | fps=10,scale=800:-1:flags=lanczos | preview (prefer muted MP4) |
| 800 | 12 | fps=12,scale=800:-1:flags=lanczos | preview (prefer muted MP4) |
| 800 | 15 | fps=15,scale=800:-1:flags=lanczos | preview (prefer muted MP4) |
| 800 | 20 | fps=20,scale=800:-1:flags=lanczos | preview (prefer muted MP4) |
| 960 | 10 | fps=10,scale=960:-1:flags=lanczos | preview (prefer muted MP4) |
| 960 | 12 | fps=12,scale=960:-1:flags=lanczos | preview (prefer muted MP4) |
| 960 | 15 | fps=15,scale=960:-1:flags=lanczos | preview (prefer muted MP4) |
| 960 | 20 | fps=20,scale=960:-1:flags=lanczos | preview (prefer muted MP4) |
| 1280 | 10 | fps=10,scale=1280:-1:flags=lanczos | preview (prefer muted MP4) |
| 1280 | 12 | fps=12,scale=1280:-1:flags=lanczos | preview (prefer muted MP4) |
| 1280 | 15 | fps=15,scale=1280:-1:flags=lanczos | preview (prefer muted MP4) |
| 1280 | 20 | fps=20,scale=1280:-1:flags=lanczos | preview (prefer muted MP4) |

## Appendix D: frame extraction at beat fractions

| Duration | 0% | 12.5% | 25% | 37.5% | 50% | 62.5% | 75% | 87.5% | 100% |
|---|---|---|---|---|---|---|---|---|---|
| 10s | 0.0s | 1.2s | 2.5s | 3.8s | 5.0s | 6.2s | 7.5s | 8.8s | 10.0s |
| 15s | 0.0s | 1.9s | 3.8s | 5.6s | 7.5s | 9.4s | 11.2s | 13.1s | 15.0s |
| 20s | 0.0s | 2.5s | 5.0s | 7.5s | 10.0s | 12.5s | 15.0s | 17.5s | 20.0s |
| 24s | 0.0s | 3.0s | 6.0s | 9.0s | 12.0s | 15.0s | 18.0s | 21.0s | 24.0s |
| 30s | 0.0s | 3.8s | 7.5s | 11.2s | 15.0s | 18.8s | 22.5s | 26.2s | 30.0s |
| 45s | 0.0s | 5.6s | 11.2s | 16.9s | 22.5s | 28.1s | 33.8s | 39.4s | 45.0s |
| 60s | 0.0s | 7.5s | 15.0s | 22.5s | 30.0s | 37.5s | 45.0s | 52.5s | 60.0s |
Extract these nine frames for a first-pass contact sheet on any film; then extract exact beat-label frames for QC.


## Appendix E: filterchain recipes (scale/fps/format/loudness combos)


### F001 — 1920x1080 @ 30fps, CRF 18, -14 LUFS
```bash
ffmpeg -i master.mov -vf "scale=1920:1080:flags=lanczos,fps=30,format=yuv420p" \
  -af "loudnorm=I=-14:TP=-1:LRA=11" \
  -c:v libx264 -preset slow -crf 18 -movflags +faststart \
  -c:a aac -b:a 192k out_1920x1080_30_-14lufs.mp4
# Delivery: prefer two-pass loudnorm with measured values (see main text).
```

## Appendix F: SFX cue-sheet timing examples

Cue = beat landing time; delay in ms for `adelay`. One cue per morph peak/click/landing/logo; cues <= beats.

| Beat landing | Delay ms | Filter |
|---|---|---|
| 0.0s | 0 | adelay=0|0 |
| 0.5s | 500 | adelay=500|500 |
| 1.0s | 1000 | adelay=1000|1000 |
| 1.5s | 1500 | adelay=1500|1500 |
| 2.0s | 2000 | adelay=2000|2000 |
| 2.5s | 2500 | adelay=2500|2500 |
| 3.0s | 3000 | adelay=3000|3000 |
| 3.5s | 3500 | adelay=3500|3500 |
| 4.0s | 4000 | adelay=4000|4000 |
| 4.5s | 4500 | adelay=4500|4500 |
| 5.0s | 5000 | adelay=5000|5000 |
| 5.5s | 5500 | adelay=5500|5500 |
| 6.0s | 6000 | adelay=6000|6000 |
| 6.5s | 6500 | adelay=6500|6500 |
| 7.0s | 7000 | adelay=7000|7000 |
| 7.5s | 7500 | adelay=7500|7500 |
| 8.0s | 8000 | adelay=8000|8000 |
| 8.5s | 8500 | adelay=8500|8500 |
| 9.0s | 9000 | adelay=9000|9000 |
| 9.5s | 9500 | adelay=9500|9500 |
| 10.0s | 10000 | adelay=10000|10000 |
| 10.5s | 10500 | adelay=10500|10500 |
| 11.0s | 11000 | adelay=11000|11000 |
| 11.5s | 11500 | adelay=11500|11500 |
| 12.0s | 12000 | adelay=12000|12000 |
| 12.5s | 12500 | adelay=12500|12500 |
| 13.0s | 13000 | adelay=13000|13000 |
| 13.5s | 13500 | adelay=13500|13500 |
| 14.0s | 14000 | adelay=14000|14000 |
| 14.5s | 14500 | adelay=14500|14500 |
| 15.0s | 15000 | adelay=15000|15000 |
| 15.5s | 15500 | adelay=15500|15500 |
| 16.0s | 16000 | adelay=16000|16000 |
| 16.5s | 16500 | adelay=16500|16500 |
| 17.0s | 17000 | adelay=17000|17000 |
| 17.5s | 17500 | adelay=17500|17500 |
| 18.0s | 18000 | adelay=18000|18000 |
| 18.5s | 18500 | adelay=18500|18500 |
| 19.0s | 19000 | adelay=19000|19000 |
| 19.5s | 19500 | adelay=19500|19500 |
| 20.0s | 20000 | adelay=20000|20000 |
| 20.5s | 20500 | adelay=20500|20500 |
| 21.0s | 21000 | adelay=21000|21000 |
| 21.5s | 21500 | adelay=21500|21500 |
| 22.0s | 22000 | adelay=22000|22000 |
| 22.5s | 22500 | adelay=22500|22500 |
| 23.0s | 23000 | adelay=23000|23000 |
| 23.5s | 23500 | adelay=23500|23500 |
| 24.0s | 24000 | adelay=24000|24000 |
| 24.5s | 24500 | adelay=24500|24500 |
| 25.0s | 25000 | adelay=25000|25000 |
| 25.5s | 25500 | adelay=25500|25500 |
| 26.0s | 26000 | adelay=26000|26000 |
| 26.5s | 26500 | adelay=26500|26500 |
| 27.0s | 27000 | adelay=27000|27000 |
| 27.5s | 27500 | adelay=27500|27500 |
| 28.0s | 28000 | adelay=28000|28000 |
| 28.5s | 28500 | adelay=28500|28500 |
| 29.0s | 29000 | adelay=29000|29000 |
| 29.5s | 29500 | adelay=29500|29500 |
| 30.0s | 30000 | adelay=30000|30000 |

## Appendix G: alpha and GIF command matrix


### A01 — prores4444 1920x1080
```bash
ffmpeg -i comp.mov -vf scale=1920:1080 -c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le alpha_1920x1080.mov
```
Verify alpha with ffprobe pix_fmt; H.264/MP4 has no alpha.

### A02 — vp9-alpha 1920x1080
```bash
ffmpeg -i comp.mov -vf scale=1920:1080 -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 2M alpha_1920x1080.webm
```
Verify alpha with ffprobe pix_fmt; H.264/MP4 has no alpha.

### A03 — gif 1920x1080
```bash
ffmpeg -i in.mp4 -vf "fps=15,scale=1920:-1:flags=lanczos,palettegen=stats_mode=diff" palette.png # then paletteuse (two-pass)
```
Verify alpha with ffprobe pix_fmt; H.264/MP4 has no alpha.

### A04 — png-seq 1920x1080
```bash
ffmpeg -i comp.mov -vf scale=1920:1080 frames_1920x1080/%05d.png
```
Verify alpha with ffprobe pix_fmt; H.264/MP4 has no alpha.

## Appendix H: troubleshooting playbook

Symptom-first encoding and audio fixes, per delivery format.

### 001 — ('audio too quiet after upload', 'platform normalised down; deliver -14 LUFS two-pass loudnorm, verify with ebur128') / 16:9 1920x1080
Delivery format: 16:9 1920x1080. Likely cause and fix: platform normalised down; deliver -14 LUFS two-pass loudnorm, verify with ebur128. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

### 005 — ('audio too quiet after upload', 'platform normalised down; deliver -14 LUFS two-pass loudnorm, verify with ebur128') / 720p preview
Delivery format: 720p preview. Likely cause and fix: platform normalised down; deliver -14 LUFS two-pass loudnorm, verify with ebur128. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

### 006 — ('true peak clipping on transcode', 'TP above -1 dBTP; alimiter + loudnorm TP=-1, re-measure') / 16:9 1920x1080
Delivery format: 16:9 1920x1080. Likely cause and fix: TP above -1 dBTP; alimiter + loudnorm TP=-1, re-measure. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

### 010 — ('true peak clipping on transcode', 'TP above -1 dBTP; alimiter + loudnorm TP=-1, re-measure') / 720p preview
Delivery format: 720p preview. Likely cause and fix: TP above -1 dBTP; alimiter + loudnorm TP=-1, re-measure. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

### 011 — ('washed-out colours', 'colour range/matrix mismatch; set bt709 tags, yuv420p, check player') / 16:9 1920x1080
Delivery format: 16:9 1920x1080. Likely cause and fix: colour range/matrix mismatch; set bt709 tags, yuv420p, check player. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

### 015 — ('washed-out colours', 'colour range/matrix mismatch; set bt709 tags, yuv420p, check player') / 720p preview
Delivery format: 720p preview. Likely cause and fix: colour range/matrix mismatch; set bt709 tags, yuv420p, check player. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

### 016 — ('banding in dark gradients', '8-bit + compression; light grain/deband, CRF 17-19, check dark scenes') / 16:9 1920x1080
Delivery format: 16:9 1920x1080. Likely cause and fix: 8-bit + compression; light grain/deband, CRF 17-19, check dark scenes. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

### 020 — ('banding in dark gradients', '8-bit + compression; light grain/deband, CRF 17-19, check dark scenes') / 720p preview
Delivery format: 720p preview. Likely cause and fix: 8-bit + compression; light grain/deband, CRF 17-19, check dark scenes. Workflow: probe the file (ffprobe streams/format), reproduce on a 5s excerpt, apply the fix to the excerpt, measure (loudness/frames/size), then re-encode from the master — never patch a delivery encode. Record the command in the project notes so the next format inherits it.

## Appendix I: placement delivery recipes

Encode and loudness choices per placement; always from the master.

### 001 — website hero (muted loop) / muted
Placement: website hero (muted loop), audio: muted. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

### 002 — website hero (muted loop) / sound-on
Placement: website hero (muted loop), audio: sound-on. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

### 003 — website hero (muted loop) / voiceover
Placement: website hero (muted loop), audio: voiceover. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

### 004 — website hero (muted loop) / SFX only
Placement: website hero (muted loop), audio: SFX only. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

### 005 — vertical feed / muted
Placement: vertical feed, audio: muted. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

### 006 — vertical feed / sound-on
Placement: vertical feed, audio: sound-on. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

### 007 — vertical feed / voiceover
Placement: vertical feed, audio: voiceover. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

### 008 — vertical feed / SFX only
Placement: vertical feed, audio: SFX only. Recompose staging for the placement (never centre-crop), encode H.264 CRF 17-19 faststart yuv420p (VP9/WebM where supported), AAC 160-192k when audio exists, two-pass loudnorm to -14 LUFS / TP <= -1 dBTP for sound-on placements, poster frame from the final beat, captions verbatim if voice exists. Verify with ffprobe + ebur128 + contact sheet before delivery.

## Appendix J: QC measurement recipes

Measuring instead of eyeballing: loudness, black/freeze/silence, motion energy.

### 001 — loudness ebur128 / master
Check: loudness ebur128 on the master. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 002 — loudness ebur128 / 16:9 delivery
Check: loudness ebur128 on the 16:9 delivery. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 004 — loudness ebur128 / review copy
Check: loudness ebur128 on the review copy. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 005 — blackdetect / master
Check: blackdetect on the master. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 006 — blackdetect / 16:9 delivery
Check: blackdetect on the 16:9 delivery. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 008 — blackdetect / review copy
Check: blackdetect on the review copy. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 009 — freezedetect / master
Check: freezedetect on the master. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.

### 010 — freezedetect / 16:9 delivery
Check: freezedetect on the 16:9 delivery. Run the measurement, save output to qc/, compare against spec (-14 LUFS, TP <= -1 dBTP, no unintended black/freeze/silence, spike-and-hold motion energy), and fix from the master or composition — never by patching a delivery encode. Verify on extracted frames at beat boundaries, watch the full export at normal speed, and record measurements (duration, loudness, cut count, accent count) in the QC notes. Locked beats stay locked; changes arrive as a diff list with reasons. Nothing publishes, uploads, or sends without explicit approval, and unknown product facts are asked about — never invented.


> **Deduplicated (v1.1):** 482 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
