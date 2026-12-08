# ffmpeg commands
## Loudness measure + normalise to -14 LUFS, TP -1
```bash
ffmpeg -i in.mp4 -af loudnorm=print_format=json -f null -
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy out.mp4
```
## Mix SFX cues onto silent render (adelay per cue, amix)
```bash
ffmpeg -i silent.mp4 -i click.wav -i whoosh.wav -filter_complex "[1:a]adelay=3200|3200[a1];[2:a]adelay=6100|6100[a2];[a1][a2]amix=inputs=2:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac out.mp4
```
## Extract frames for analysis (5fps + native burst window)
```bash
ffmpeg -i ref.mp4 -vf fps=5 frames/%04d.jpg
ffmpeg -ss 6.0 -i ref.mp4 -t 1.5 -vf fps=30 burst/%03d.jpg
```
## Contact sheet
```bash
ffmpeg -i ref.mp4 -vf "fps=2,scale=320:-1,tile=6x8" sheet.jpg
# or Python PIL montage of extracted frames
```
## Probe specs
```bash
ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of default=noprint_wrappers=1 in.mp4
```
## Trim / pad to vertical canvas (static, no zoom)
```bash
ffmpeg -loop 1 -i img.jpg -i music.mp3 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black[v]" -map "[v]" -map 1:a -t 7 -c:v libx264 -pix_fmt yuv420p -c:a aac out.mp4
```
