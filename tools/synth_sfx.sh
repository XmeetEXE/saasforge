#!/usr/bin/env bash
# Generate a small legal SFX starter kit with ffmpeg. Usage: bash synth_sfx.sh [outdir]
set -e; OUT="${1:-sfx}"; mkdir -p "$OUT"
ffmpeg -y -v error -f lavfi -i "anoisesrc=d=0.05:c=white:a=0.6" -af "highpass=f=2000,afade=t=out:st=0.01:d=0.04" "$OUT/click.wav"
ffmpeg -y -v error -f lavfi -i "sine=frequency=600:d=0.12" -af "afade=t=out:st=0.02:d=0.1,volume=0.7" "$OUT/pop.wav"
ffmpeg -y -v error -f lavfi -i "anoisesrc=d=0.5:c=pink:a=0.5" -af "bandpass=f=800:w=600,afade=t=in:d=0.15,afade=t=out:st=0.25:d=0.25" "$OUT/whoosh.wav"
ffmpeg -y -v error -f lavfi -i "sine=frequency=200:d=1.2" -af "afade=t=in:d=0.8,afade=t=out:st=1.0:d=0.2,volume=0.4" "$OUT/riser.wav"
ffmpeg -y -v error -f lavfi -i "sine=frequency=1200:d=0.04" -af "afade=t=out:st=0.01:d=0.03,volume=0.5" "$OUT/tick.wav"
ffmpeg -y -v error -f lavfi -i "sine=frequency=70:d=0.4" -af "afade=t=out:st=0.05:d=0.35,volume=0.9" "$OUT/land.wav"
echo "SFX kit in $OUT"
