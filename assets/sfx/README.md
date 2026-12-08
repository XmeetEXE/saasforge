# SFX pack — synthesized premium UI sounds

60 royalty-free sound effects for SaaS motion graphics: **44.1 kHz, 16-bit
stereo WAV** (dual-mono — identical left/right, phase-safe on any timeline),
peak-normalised to ≈ −1 dBFS. Total ≈ 7.1 MiB.

No samples and no recordings: every file was synthesized from scratch with
[`generate_sfx.py`](generate_sfx.py) (sine-wave pitch glides + filtered noise
with amplitude/filter envelopes, NumPy + Python stdlib). Re-running the script
reproduces the pack byte-for-byte (fixed seed), and tweaking a frequency,
duration or envelope in the script is the intended way to make variants.
Use them freely in commercial work; no attribution needed.

## Folders (6 files each)

| Folder | Use it for | Character |
|---|---|---|
| `clicks/` | cursor taps, button presses, toggles | soft / crisp / deep, 70–300 ms, plus a double-click |
| `pops/` | badges, pills, icons appearing | pitch-dropping sine pops, soft → bright, plus a triple-pop |
| `whooshes/` | cards and panels flying in/out | band-passed noise sweeps, in / out / fast / soft |
| `risers/` | build-up before a reveal, logo or CTA | 0.9–2.4 s rising tone + noise, soft and pulsing variants |
| `ticks/` | counters, checklists, progress steps | 50 ms ticks, a 9-step count-up, a 3-step checklist |
| `lands/` | elements settling into place | low soft thumps; `land-logo-01` adds a faint major-third bloom |
| `morphs/` | shape / layout / state transformations | gliding tones with shimmer, up / down / swap |
| `typing/` | search bars, chat, code typing | single keys, spacebar, enter, two typing bursts |
| `success/` | confirmations, checkmarks, done states | major/pentatonic chimes and arpeggios |
| `transitions/` | scene changes, wipes, zooms | sweeps, a reverse swell, a zoom, a cut-with-land |

## Usage guidance

- **Sparse is premium.** Put SFX on morph peaks, clicks, landings and the logo
  only — not on every element. If everything makes a sound, nothing does.
- **Level:** files peak at −1 dBFS so they survive editing; in the mix, clicks
  and ticks usually sit 12–20 dB under the loudest moment, whooshes/risers
  6–12 dB under. Aim for ≈ −14 LUFS integrated, true peak ≤ −1 dBTP.
- **Sync the transient, not the file start:** align the audible peak (a few ms
  in for clicks, the swell peak for whooshes/risers) with the visual contact
  frame. Risers should *end* on the reveal frame.
- **Vary repeats:** alternate `…-01`/`…-02` variants (or pitch-shift ±2–4 %)
  when the same action repeats, so it doesn't sound machine-stamped.
- **ffmpeg example** — place a click at 1.25 s and a whoosh at 2.0 s over a
  silent/music bed, then loudness-normalise:

  ```bash
  ffmpeg -i film.mp4 \
    -i clicks/click-crisp-01.wav -i whooshes/whoosh-in-01.wav \
    -filter_complex "[1]adelay=1250|1250,volume=0.5[c]; \
                     [2]adelay=2000|2000,volume=0.7[w]; \
                     [0:a][c][w]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1[a]" \
    -map 0:v -map "[a]" -c:v copy out.mp4
  ```

## How they were generated

`generate_sfx.py` builds each sound from a few primitives:

- **Sine glides** — phase-integrated exponential frequency sweeps with a small
  harmonic stack (pops, morphs, chimes, land thumps).
- **Filtered noise** — white noise through time-varying one-pole low/high/
  band-pass filters whose cutoff sweeps with the gesture (whooshes, risers,
  key clacks, transition swells).
- **Envelopes** — exponential decays for percussive sounds, smooth
  rise-and-fall swells for whooshes/risers; 4 ms edge fades prevent playback
  clicks, then peak-normalisation to 0.89 (≈ −1 dBFS).

Regenerate or extend:

```bash
python3 generate_sfx.py            # rewrites the pack in place (needs numpy)
python3 generate_sfx.py /tmp/sfx   # or write it somewhere else
```
