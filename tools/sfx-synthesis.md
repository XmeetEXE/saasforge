# SFX sourcing + synthesis (legal premium sound)
## Sourcing
Use licensed packs you own, royalty-free libraries with clear licences, or
synthesize your own (below). Record source + licence per file. Never rip SFX
or music from reference videos. Sparse placement beats pack size.
## Synthesize with ffmpeg (no copyright, tweak freely)
```bash
# Click (short filtered noise burst)
ffmpeg -f lavfi -i "anoisesrc=d=0.05:c=white:a=0.6" -af "highpass=f=2000,afade=t=out:st=0.01:d=0.04" click.wav
# Pop (sine pitch drop)
ffmpeg -f lavfi -i "sine=frequency=600:d=0.12" -af "afade=t=out:st=0.02:d=0.1,volume=0.7" pop.wav
# Whoosh (bandpassed noise sweep)
ffmpeg -f lavfi -i "anoisesrc=d=0.5:c=pink:a=0.5" -af "bandpass=f=800:w=600,afade=t=in:d=0.15,afade=t=out:st=0.25:d=0.25" whoosh.wav
# Riser (rising sine + noise, logo reveal)
ffmpeg -f lavfi -i "sine=frequency=200:d=1.2" -af "afade=t=in:d=0.8,afade=t=out:st=1.0:d=0.2,volume=0.4" riser.wav
# Tick (status change)
ffmpeg -f lavfi -i "sine=frequency=1200:d=0.04" -af "afade=t=out:st=0.01:d=0.03,volume=0.5" tick.wav
# Sub land (price/logo impact)
ffmpeg -f lavfi -i "sine=frequency=70:d=0.4" -af "afade=t=out:st=0.05:d=0.35,volume=0.9" land.wav
```
Script version: `tools/synth_sfx.sh`. Mix sparse, then loudnorm -14 LUFS.
