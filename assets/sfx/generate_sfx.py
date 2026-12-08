#!/usr/bin/env python3
"""
Synthesize the premium SaaS motion-graphics SFX pack.

No samples, no recordings, no third-party audio: every file is generated
from sine waves and filtered noise with amplitude/pitch/filter envelopes
(NumPy + the stdlib `wave` module). Deterministic (fixed seed), so re-running
reproduces byte-identical WAVs.

Usage:  python3 generate_sfx.py [output_dir]   # default: this file's folder
Output: 44.1 kHz, 16-bit, stereo WAV (dual-mono: identical L/R,
phase-safe on any timeline), peak-normalised to about -1 dBFS.
"""
import os
import sys
import wave

import numpy as np

SR = 44100
rng = np.random.default_rng(20261208)


def t_axis(dur):
    return np.arange(int(SR * dur)) / SR


def env_decay(dur, tau, attack=0.002):
    t = t_axis(dur)
    e = np.exp(-t / tau)
    a = np.minimum(1.0, t / max(attack, 1e-4))
    return e * a


def env_swell(dur, peak_at=0.7, curve=2.0):
    """Smooth rise to a peak then fall -- whooshes / risers / reverses."""
    t = t_axis(dur) / dur
    e = np.where(
        t < peak_at,
        (t / peak_at) ** curve,
        ((1.0 - t) / max(1.0 - peak_at, 1e-3)) ** (curve * 0.8),
    )
    return np.clip(e, 0, 1)


def sine_glide(dur, f0, f1, curve=1.0):
    """Sine whose frequency glides f0 -> f1 (phase-integrated)."""
    t = t_axis(dur)
    frac = (t / dur) ** curve
    freq = f0 * (f1 / f0) ** frac  # exponential glide sounds natural
    phase = 2 * np.pi * np.cumsum(freq) / SR
    return np.sin(phase)


def tone(dur, f0, f1=None, harmonics=(1.0, 0.35, 0.12), curve=1.0):
    f1 = f0 if f1 is None else f1
    out = np.zeros(int(SR * dur))
    for i, amp in enumerate(harmonics, start=1):
        out += amp * sine_glide(dur, f0 * i, f1 * i, curve)
    return out / max(sum(harmonics), 1e-6)


def _one_pole(x, cutoff):
    """Time-varying one-pole lowpass. cutoff: scalar or per-sample array."""
    alpha = 1.0 - np.exp(-2 * np.pi * np.asarray(cutoff, dtype=float) / SR)
    if alpha.ndim == 0:
        alpha = np.full(len(x), float(alpha))
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += alpha[i] * (x[i] - acc)
        y[i] = acc
    return y


def noise(dur):
    return rng.standard_normal(int(SR * dur))


def noise_lp(dur, fc0, fc1=None):
    x = noise(dur)
    if fc1 is None:
        return _one_pole(x, fc0)
    fc = fc0 * (fc1 / fc0) ** (t_axis(dur) / dur)
    return _one_pole(x, fc)


def noise_hp(dur, fc):
    x = noise(dur)
    return x - _one_pole(x, fc)


def noise_bp(dur, fc0, fc1):
    """Bandpass approx: lowpass at the (sweeping) centre minus a lower lowpass."""
    x = noise(dur)
    fc = fc0 * (fc1 / fc0) ** (t_axis(dur) / dur)
    return _one_pole(x, fc) - _one_pole(x, fc * 0.35)


def mix(*parts):
    n = max(len(p) for p in parts)
    out = np.zeros(n)
    for p in parts:
        out[: len(p)] += p
    return out


def place(base, clip, at_sec, gain=1.0):
    i = int(at_sec * SR)
    end = min(len(base), i + len(clip))
    if end > i:
        base[i:end] += gain * clip[: end - i]
    return base


def finish(x, peak=0.89, fade_ms=4):
    x = np.asarray(x, dtype=float)
    # tiny edge fades prevent playback clicks (the intended click is inside)
    n = min(int(SR * fade_ms / 1000), len(x) // 2)
    if n > 0:
        ramp = np.linspace(0, 1, n)
        x[:n] *= ramp
        x[-n:] *= ramp[::-1]
    m = np.max(np.abs(x)) or 1.0
    return x * (peak / m)


def save(out_dir, folder, name, x):
    path = os.path.join(out_dir, folder)
    os.makedirs(path, exist_ok=True)
    mono = (np.clip(finish(x), -1, 1) * 32767).astype("<i2")
    pcm = np.repeat(mono[:, None], 2, axis=1)  # dual-mono stereo
    with wave.open(os.path.join(path, name), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return name


# ---------------------------------------------------------------- builders
def click(dur, freq, bright, body=0.5):
    return mix(
        body * tone(dur, freq, freq * 0.72) * env_decay(dur, dur * 0.28),
        bright * noise_hp(dur, 2500) * env_decay(dur, dur * 0.12),
    )


def pop(dur, f0, f1):
    return mix(
        tone(dur, f0, f1, harmonics=(1.0, 0.25)) * env_decay(dur, dur * 0.32, 0.004),
        0.18 * noise_lp(dur, 1200) * env_decay(dur, dur * 0.15),
    )


def whoosh(dur, fc0, fc1, peak_at=0.55):
    return noise_bp(dur, fc0, fc1) * env_swell(dur, peak_at) * 3.0


def riser(dur, f0, f1, noisy=0.35):
    e = env_swell(dur, peak_at=0.92, curve=1.6)
    return mix(
        tone(dur, f0, f1, harmonics=(1.0, 0.4, 0.18, 0.07)) * e,
        noisy * noise_bp(dur, 600, 6000) * e * 2.0,
    )


def tick(dur, freq):
    return mix(
        tone(dur, freq, freq * 0.9, harmonics=(1.0, 0.2)) * env_decay(dur, dur * 0.3),
        0.5 * noise_hp(dur, 4000) * env_decay(dur, dur * 0.18),
    )


def land(dur, f0, softness=1.0):
    return mix(
        tone(dur, f0, f0 * 0.42, harmonics=(1.0, 0.3, 0.08))
        * env_decay(dur, dur * 0.30, 0.006),
        0.55 * softness * noise_lp(dur, 500, 140) * env_decay(dur, dur * 0.22, 0.004),
    )


def morph(dur, f0, f1):
    e = env_swell(dur, peak_at=0.5, curve=1.4)
    shimmer = tone(dur, f0 * 2.02, f1 * 1.98, harmonics=(0.5, 0.2))
    return mix(
        tone(dur, f0, f1, harmonics=(1.0, 0.45, 0.2)) * e,
        0.45 * shimmer * e,
        0.20 * noise_bp(dur, 900, 3400) * e * 2.0,
    )


def key(dur, freq, clack=0.7):
    return mix(
        clack * noise_bp(dur, 1800, 900) * env_decay(dur, dur * 0.16) * 2.2,
        0.6 * tone(dur, freq, freq * 0.6, harmonics=(1.0, 0.25))
        * env_decay(dur, dur * 0.30),
    )


def key_sequence(n, gap, freq, dur=1.4):
    out = np.zeros(int(SR * dur))
    at = 0.02
    for i in range(n):
        place(out, key(0.14, freq * rng.uniform(0.92, 1.1)), at, rng.uniform(0.8, 1.0))
        at += gap * rng.uniform(0.8, 1.25)
    return out


def chime(notes, dur, gap, bell=0.35):
    out = np.zeros(int(SR * dur))
    for i, f in enumerate(notes):
        clip = tone(dur, f, harmonics=(1.0, bell, 0.12, 0.05)) * env_decay(
            dur, 0.42, 0.003
        )
        place(out, clip, i * gap)
    return out


def transition(dur, fc0, fc1, f0, f1, peak_at=0.6):
    return mix(
        0.9 * whoosh(dur, fc0, fc1, peak_at),
        0.55 * tone(dur, f0, f1, harmonics=(1.0, 0.3)) * env_swell(dur, peak_at),
    )


# ------------------------------------------------------------------- pack
def build(out_dir):
    made = []

    # clicks -- UI taps / button presses (short, dry, varied pitch)
    for name, dur, f, b in [
        ("click-soft-01.wav", 0.09, 880, 0.35),
        ("click-soft-02.wav", 0.11, 660, 0.30),
        ("click-crisp-01.wav", 0.07, 1320, 0.80),
        ("click-crisp-02.wav", 0.08, 1760, 0.90),
        ("click-deep-01.wav", 0.14, 330, 0.25),
        ("click-double-01.wav", 0.30, 990, 0.55),
    ]:
        if "double" in name:
            x = np.zeros(int(SR * dur))
            place(x, click(0.09, f, b), 0.0)
            place(x, click(0.09, f * 1.25, b), 0.13)
        else:
            x = click(dur, f, b)
        made.append(save(out_dir, "clicks", name, x))

    # pops -- elements appearing / bubbles / badges
    for name, dur, f0, f1 in [
        ("pop-soft-01.wav", 0.18, 520, 180),
        ("pop-soft-02.wav", 0.22, 420, 150),
        ("pop-bright-01.wav", 0.15, 880, 320),
        ("pop-bright-02.wav", 0.13, 1100, 420),
        ("pop-deep-01.wav", 0.28, 300, 95),
        ("pop-triple-01.wav", 0.55, 640, 240),
    ]:
        if "triple" in name:
            x = np.zeros(int(SR * dur))
            for i, mult in enumerate((1.0, 1.26, 1.5)):
                place(x, pop(0.18, f0 * mult, f1 * mult), i * 0.14)
        else:
            x = pop(dur, f0, f1)
        made.append(save(out_dir, "pops", name, x))

    # whooshes -- cards / panels flying in or out
    for name, dur, a, b, pk in [
        ("whoosh-in-01.wav", 0.55, 400, 3200, 0.65),
        ("whoosh-in-02.wav", 0.75, 300, 2400, 0.70),
        ("whoosh-out-01.wav", 0.55, 3200, 400, 0.35),
        ("whoosh-out-02.wav", 0.70, 2600, 320, 0.30),
        ("whoosh-fast-01.wav", 0.32, 600, 4200, 0.55),
        ("whoosh-soft-01.wav", 1.05, 250, 1500, 0.55),
    ]:
        made.append(save(out_dir, "whooshes", name, whoosh(dur, a, b, pk)))

    # risers -- build-up before a reveal / logo / CTA
    for name, dur, f0, f1, nz in [
        ("riser-short-01.wav", 0.9, 220, 880, 0.30),
        ("riser-medium-01.wav", 1.6, 196, 1175, 0.35),
        ("riser-long-01.wav", 2.4, 147, 1568, 0.40),
        ("riser-soft-01.wav", 1.8, 262, 784, 0.12),
        ("riser-noise-01.wav", 1.4, 330, 990, 0.85),
        ("riser-pulse-01.wav", 1.8, 175, 1047, 0.25),
    ]:
        x = riser(dur, f0, f1, nz)
        if "pulse" in name:  # gentle tremolo that speeds up with the rise
            t = t_axis(dur)
            x = x * (0.72 + 0.28 * np.sin(2 * np.pi * (2 * t + 5 * t**2 / dur)))
        made.append(save(out_dir, "risers", name, x))

    # ticks -- counters, checklists, progress steps (very short)
    for name, dur, f in [
        ("tick-01.wav", 0.05, 1568),
        ("tick-02.wav", 0.05, 2093),
        ("tick-low-01.wav", 0.06, 1047),
        ("tick-soft-01.wav", 0.07, 1319),
        ("tick-countup-01.wav", 0.85, 1175),
        ("tick-checklist-01.wav", 0.75, 1568),
    ]:
        if "countup" in name:
            x = np.zeros(int(SR * dur))
            for i in range(9):
                place(x, tick(0.05, f * (1 + 0.06 * i)), i * 0.085)
        elif "checklist" in name:
            x = np.zeros(int(SR * dur))
            for i, mult in enumerate((1.0, 1.19, 1.5)):
                place(x, tick(0.06, f * mult), i * 0.22)
        else:
            x = tick(dur, f)
        made.append(save(out_dir, "ticks", name, x))

    # lands -- elements settling / dropping into place (low, soft thump)
    for name, dur, f, s in [
        ("land-soft-01.wav", 0.45, 130, 0.8),
        ("land-soft-02.wav", 0.55, 110, 0.7),
        ("land-deep-01.wav", 0.75, 85, 1.0),
        ("land-light-01.wav", 0.32, 175, 0.55),
        ("land-card-01.wav", 0.50, 145, 0.9),
        ("land-logo-01.wav", 1.00, 98, 0.85),
    ]:
        x = land(dur, f, s)
        if "logo" in name:  # a faint major-third bloom after the thump
            place(x, chime([523.25, 659.25], 0.8, 0.05, bell=0.2), 0.10, 0.35)
        made.append(save(out_dir, "lands", name, x))

    # morphs -- shape / layout / state transformations
    for name, dur, f0, f1 in [
        ("morph-up-01.wav", 0.70, 392, 784),
        ("morph-up-02.wav", 0.90, 330, 880),
        ("morph-down-01.wav", 0.70, 784, 392),
        ("morph-down-02.wav", 0.85, 880, 440),
        ("morph-shimmer-01.wav", 1.10, 523, 1047),
        ("morph-swap-01.wav", 0.80, 440, 660),
    ]:
        x = morph(dur, f0, f1)
        if "swap" in name:  # glide up, then settle back -- a two-state swap
            half = len(x) // 2
            x = mix(
                np.concatenate([x[:half], np.zeros(len(x) - half)]),
                np.concatenate([np.zeros(half), morph(dur / 2, f1, f0)]),
            )
        made.append(save(out_dir, "morphs", name, x))

    # typing -- keyboard keys, single and short bursts
    for name, x in [
        ("key-single-01.wav", key(0.13, 210, 0.7)),
        ("key-single-02.wav", key(0.13, 260, 0.85)),
        ("key-space-01.wav", key(0.20, 140, 0.5)),
        ("key-enter-01.wav", mix(key(0.16, 180, 0.8), 0.4 * pop(0.2, 500, 200))),
        ("typing-burst-01.wav", key_sequence(6, 0.16, 230, dur=1.25)),
        ("typing-burst-02.wav", key_sequence(9, 0.11, 270, dur=1.25)),
    ]:
        made.append(save(out_dir, "typing", name, x))

    # success -- confirmations, checkmarks, completed states (major/pentatonic)
    for name, x in [
        ("success-chime-01.wav", chime([659.25, 987.77], 1.0, 0.12)),
        ("success-chime-02.wav", chime([523.25, 659.25, 783.99], 1.3, 0.11)),
        ("success-arpeggio-01.wav", chime([523.25, 659.25, 783.99, 1046.5], 1.6, 0.10)),
        ("success-soft-01.wav", chime([440.0, 659.25], 1.1, 0.14, bell=0.15)),
        ("success-sparkle-01.wav", chime([1046.5, 1318.5, 1568.0, 2093.0], 1.4, 0.07)),
        ("success-check-01.wav", mix(
            tick(0.06, 1568),
            np.concatenate([np.zeros(int(SR * 0.09)), chime([783.99, 1174.66], 0.9, 0.10)]),
        )),
    ]:
        made.append(save(out_dir, "success", name, x))

    # transitions -- scene changes, wipes, zooms, reverse swells
    for name, x in [
        ("transition-sweep-01.wav", transition(0.85, 350, 3800, 220, 660)),
        ("transition-sweep-down-01.wav", transition(0.85, 3800, 350, 660, 220, 0.35)),
        ("transition-zoom-01.wav", transition(0.60, 500, 5200, 330, 990, 0.75)),
        ("transition-reverse-01.wav", noise_hp(1.1, 900) * env_swell(1.1, 0.94, 2.2) * 1.6),
        ("transition-glide-01.wav", transition(1.10, 300, 2200, 262, 523, 0.5)),
        ("transition-cut-01.wav", mix(
            whoosh(0.38, 700, 4500, 0.8),
            np.concatenate([np.zeros(int(SR * 0.30)), land(0.45, 120, 0.8)]),
        )),
    ]:
        made.append(save(out_dir, "transitions", name, x))

    return made


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    files = build(out)
    total = 0
    for folder in sorted(os.listdir(out)):
        d = os.path.join(out, folder)
        if os.path.isdir(d):
            wavs = [f for f in os.listdir(d) if f.endswith(".wav")]
            size = sum(os.path.getsize(os.path.join(d, f)) for f in wavs)
            total += size
            print(f"{folder:14s} {len(wavs):2d} files  {size/1024:8.1f} KiB")
    print(f"{'TOTAL':14s} {len(files):2d} files  {total/1024/1024:.2f} MiB")
