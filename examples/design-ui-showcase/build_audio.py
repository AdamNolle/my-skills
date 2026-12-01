#!/usr/bin/env python3
"""Deterministic, beat-synced 30.0s @ 120 BPM analog/FM soundtrack for 7-scene Edition 04."""
from pathlib import Path
import numpy as np
import wave

SR = 44100
DUR = 30.0
N = int(SR * DUR)

def hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))

def fftconv(x: np.ndarray, h: np.ndarray) -> np.ndarray:
    n = len(x) + len(h) - 1
    nf = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[:n]

def lowpass(x: np.ndarray, fc: float, taps: int = 161) -> np.ndarray:
    fc = min(fc, SR * 0.475)
    m = (taps - 1) // 2
    k = np.arange(taps) - m
    h = np.sinc(2.0 * fc / SR * k) * np.hanning(taps)
    h /= h.sum()
    return fftconv(x, h)[m:m + len(x)]

def adsr(n: int, a: float, d: float, s: float, r: float) -> np.ndarray:
    e = np.full(n, s, dtype=np.float64)
    ai, di, ri = min(n, int(a * SR)), min(n, int(d * SR)), min(n, int(r * SR))
    if ai > 0:
        e[:ai] = np.linspace(0.0, 1.0, ai)
    if di > 0 and ai + di <= n:
        e[ai:ai + di] = np.linspace(1.0, s, di)
    if 0 < ri < n:
        e[-ri:] *= np.linspace(1.0, 0.0, ri)
    return e

def place(buf: np.ndarray, start_s: float, sig: np.ndarray, gain: float = 1.0) -> None:
    i0 = int(start_s * SR)
    if i0 < 0 or i0 >= len(buf):
        return
    i1 = min(len(buf), i0 + len(sig))
    buf[i0:i1] += sig[:i1 - i0] * gain

def rhodes_note(freq: float, dur_s: float, brightness: float = 1.6) -> np.ndarray:
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    tine = np.sin(2 * np.pi * freq * 3.0 * t) * np.exp(-t / 0.11) * brightness
    body = np.sin(2 * np.pi * freq * t + 0.45 * tine)
    sub = 0.25 * np.sin(2 * np.pi * (freq * 0.5) * t) * np.exp(-t / 0.8)
    env = adsr(n, 0.012, 0.35, 0.42, min(0.65, dur_s * 0.35)) * np.exp(-t / 2.6)
    return (body + sub) * env

def warm_pad(voicing: list[int], dur_s: float) -> np.ndarray:
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    acc = np.zeros(n)
    for m in voicing:
        f = hz(m)
        vib = 1.0 + 0.0022 * np.sin(2 * np.pi * 4.2 * t)
        acc += (
            np.sin(2 * np.pi * f * vib * t)
            + 0.7 * np.sin(2 * np.pi * f * 1.0035 * t)
            + 0.7 * np.sin(2 * np.pi * f * 0.9965 * t)
        ) / 2.4
    acc /= max(1, len(voicing))
    return lowpass(acc, 1950.0) * adsr(n, 0.45, 0.4, 0.78, 0.75)

def analog_bass(freq: float, dur_s: float) -> np.ndarray:
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    raw = np.sin(2 * np.pi * freq * t) + 0.28 * np.sin(2 * np.pi * 2 * freq * t)
    env = adsr(n, 0.015, 0.25, 0.65, 0.25)
    return np.tanh(raw * 1.35) * env

def mech_click(pitch_hz: float = 1650.0, decay: float = 0.014, gain: float = 0.22) -> np.ndarray:
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(int(pitch_hz))
    snap = np.sin(2 * np.pi * pitch_hz * t * np.exp(-t / 0.02)) * np.exp(-t / decay)
    thock = np.sin(2 * np.pi * 220.0 * t) * np.exp(-t / 0.018) * 0.7
    air = lowpass(rng.standard_normal(n), 3200.0) * np.exp(-t / 0.008) * 0.35
    return (snap + thock + air) * gain

def soft_kick() -> np.ndarray:
    n = int(0.24 * SR)
    t = np.arange(n) / SR
    fsw = 88.0 * np.exp(-t / 0.032) + 42.0
    return np.sin(2 * np.pi * np.cumsum(fsw) / SR) * np.exp(-t / 0.14) * 0.65

def soft_hat(seed: int = 7) -> np.ndarray:
    n = int(0.04 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    noise = rng.standard_normal(n) * np.exp(-t / 0.012)
    hp = noise - np.concatenate([[0.0], noise[:-1]])
    return lowpass(hp, 8200.0) * 0.16

def reverb(x: np.ndarray, decay: float = 1.6, wet: float = 0.28, seed: int = 11) -> np.ndarray:
    L = int(SR * decay)
    tt = np.arange(L) / SR
    ir = np.random.default_rng(seed).standard_normal(L) * np.exp(-tt / (decay * 0.34))
    ir = lowpass(ir, 3800.0)
    ir /= np.abs(ir).max() + 1e-9
    w = fftconv(x, ir)[:len(x)]
    w /= np.abs(w).max() + 1e-9
    return x * (1.0 - wet) + w * wet * (np.abs(x).max() + 1e-9)

def main() -> None:
    pad = np.zeros(N)
    keys = np.zeros(N)
    bass = np.zeros(N)
    perc = np.zeros(N)

    bars = [
        # S1 (0..4.0s): Cloud Paper Toroid
        (0.0, 2.0, 50, [62, 65, 69, 72, 76]),
        (2.0, 2.0, 53, [60, 65, 69, 72, 76]),
        # S2 (4.0..8.2s): 260x112 ASCII Terrain
        (4.0, 2.1, 46, [58, 62, 65, 69, 72]),
        (6.1, 2.1, 45, [57, 62, 64, 69, 72]),
        # S3 (8.2..12.2s): 260x112 ASCII Gyroscope Globe
        (8.2, 2.0, 50, [62, 65, 69, 72, 76]),
        (10.2, 2.0, 48, [60, 64, 67, 71, 74]),
        # S4 (12.2..16.5s): Cobalt IGN + Optical Lens
        (12.2, 2.15, 46, [58, 62, 65, 69, 72]),
        (14.35, 2.15, 48, [60, 64, 67, 72, 76]),
        # S5 (16.5..20.5s): 3D Raymarched Trefoil Knot
        (16.5, 2.0, 43, [55, 62, 65, 69, 74]),
        (18.5, 2.0, 45, [57, 62, 64, 69, 74]),
        # S6 (20.5..25.8s): Hardware CRT Terminal
        (20.5, 2.6, 50, [62, 65, 69, 72, 76]),
        (23.1, 2.7, 45, [57, 62, 64, 69, 74]),
        # S7 (25.8..30.0s): Finale
        (25.8, 4.0, 50, [62, 66, 69, 73, 76]),
    ]

    for start, dur, bass_m, voicing in bars:
        place(pad, start, warm_pad(voicing, dur), gain=0.44)
        for m in voicing:
            place(keys, start, rhodes_note(hz(m), min(dur + 0.4, 2.6), brightness=1.45), gain=0.16)
        if dur >= 2.0 and start < 25.5:
            for idx, m in enumerate(voicing[1:]):
                place(keys, start + 1.0 + idx * 0.045, rhodes_note(hz(m), 1.1, brightness=1.1), gain=0.09)
        if 4.0 <= start < 26.5:
            place(bass, start, analog_bass(hz(bass_m - 12), dur * 0.92), gain=0.42)

    # S4 & S5 delicate optical arpeggio (12.2s -> 20.2s)
    arp_notes = [74, 76, 77, 81, 76, 79, 81, 84, 74, 77, 81, 86]
    for i in range(32):
        t_arp = 12.45 + i * 0.25
        if t_arp < 20.25:
            m = arp_notes[i % len(arp_notes)]
            place(keys, t_arp, rhodes_note(hz(m), 0.55, brightness=1.9), gain=0.10)

    # Soft pulse percussion across S2..S6 (4.0s -> 25.2s)
    kk = soft_kick()
    t_beat = 4.0
    while t_beat <= 25.2:
        place(perc, t_beat, kk, gain=0.55)
        if t_beat + 0.5 < 25.2:
            place(perc, t_beat + 0.25, soft_hat(int(t_beat * 100)), gain=0.35)
            place(perc, t_beat + 0.75, soft_hat(int(t_beat * 100) + 1), gain=0.50)
        t_beat += 1.0

    # Scene-synced mechanical clicks
    for ts, pitch in [(0.5, 1480.0), (4.0, 980.0), (8.2, 1320.0), (12.2, 1750.0), (16.5, 1500.0), (20.5, 1350.0), (25.8, 1250.0)]:
        place(perc, ts, mech_click(pitch, 0.014, 0.22))

    # S6 deterministic Alps keystrokes during CLI command typing (20.88s .. 22.13s)
    for k in range(14):
        tk = 20.88 + k * 0.088
        place(perc, tk, mech_click(1920.0 + (k % 5) * 115.0, 0.008, 0.14))

    # S6 confirmation harmonic chimes + button press click (24.60s)
    for idx, tc in enumerate([22.40, 22.90, 24.42]):
        place(keys, tc, rhodes_note(hz(81 + idx * 2), 0.7, brightness=2.0), gain=0.14)
    place(perc, 24.60, mech_click(1150.0, 0.014, 0.30))
    place(keys, 24.62, rhodes_note(hz(86), 0.9, brightness=2.1), gain=0.16)
    place(keys, 26.00, rhodes_note(hz(86), 3.6, brightness=1.6), gain=0.15)

    dry = pad * 0.9 + keys * 1.05 + bass * 0.85 + perc * 0.95
    dry = lowpass(dry, 9500.0)
    left = reverb(dry, decay=1.7, wet=0.27, seed=13)
    right = reverb(dry, decay=1.7, wet=0.27, seed=29)
    stereo = np.stack([left * 0.88 + right * 0.12, right * 0.88 + left * 0.12], axis=1)

    fade = np.ones(N)
    fi, fo = int(0.18 * SR), int(1.8 * SR)
    fade[:fi] = np.linspace(0.0, 1.0, fi)
    fade[-fo:] = np.linspace(1.0, 0.0, fo) ** 1.6
    stereo *= fade[:, None]

    peak = np.abs(stereo).max() + 1e-9
    stereo = np.tanh(stereo / peak * 1.1)
    stereo *= 10 ** (-1.5 / 20.0) / (np.abs(stereo).max() + 1e-9)

    out_wav = Path(__file__).parent / "bgm-raw.wav"
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((stereo * 32767.0).astype("<i2").tobytes())
    print("Wrote", out_wav)

if __name__ == "__main__":
    main()
