#!/usr/bin/env python3
"""Cama sonora lo-fi (música + efectos) a -31 LUFS. Reconstruido el 30/11/2026 (el original se perdió).
  python3 audio.py salida.wav [duracion=65] [seed=1]
Música: pad cálido, bajo redondo, piano eléctrico suave (Am7–Fmaj7–Cmaj7–G7, 4 acordes por bloque de 10 s),
percusión muy ligera desde el segundo 8; corte seco cada 10 s con swell previo y golpe grave suave.
Efectos opcionales: lista sfx=[(t, 'ping'|'chime'|'whoosh')] en mix()."""
import sys, subprocess, wave
import numpy as np
SR = 44100
CH = [(57, [57, 60, 64, 67]), (53, [53, 57, 60, 64]), (48, [48, 52, 55, 59]), (55, [55, 59, 62, 65])]  # (bajo, acorde)

def f(m): return 440.0 * 2 ** ((m - 69) / 12.0)

def env(n, a, r):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr)
    return e

def tone(freq, dur, kind="sine", a=0.01, r=0.2, harm=((1, 1.0),)):
    n = int(dur * SR); t = np.arange(n) / SR
    y = sum(h * np.sin(2 * np.pi * freq * k * t) for k, h in harm)
    return y * env(n, a, r)

def add(buf, x, t0, g=1.0):
    i = int(t0 * SR)
    if i >= len(buf): return
    x = x[:len(buf) - i]; buf[i:i + len(x)] += x * g

def ping(freq=1318, dur=0.6): return tone(freq, dur, a=0.005, r=dur * 0.9, harm=((1, 1.0), (2, 0.25)))
def chime(): return ping(1760, 1.0) * 0.7 + ping(2349, 0.8) * 0.4
def whoosh(dur=0.8):
    n = int(dur * SR); x = np.random.RandomState(5).randn(n); k = 400
    x = np.convolve(x, np.ones(k) / k, mode="same"); return x * np.sin(np.linspace(0, np.pi, n)) * 3

def mix(total=65.0, sfx=(), seed=1):
    rng = np.random.RandomState(seed); N = int(total * SR); L = np.zeros(N); R = np.zeros(N)
    beat = 60.0 / 80.0
    for blk in range(int(np.ceil(total / 10.0))):
        t0 = blk * 10.0
        for c in range(4):
            tc = t0 + c * 2.5
            bass, notes = CH[c]
            pad = sum(tone(f(n), 2.6, a=0.6, r=0.8, harm=((1, 1.0), (2, 0.3), (3, 0.1))) for n in notes) * 0.09
            add(L, pad, tc); add(R, pad, tc + 0.003)
            add(L, tone(f(bass - 12), 2.4, a=0.02, r=0.5, harm=((1, 1.0), (2, 0.2))) * 0.22, tc); add(R, tone(f(bass - 12), 2.4, a=0.02, r=0.5, harm=((1, 1.0), (2, 0.2))) * 0.22, tc)
            for k in range(5):
                nt = notes[[0, 2, 1, 3, 2][k]] + 12
                e = tone(f(nt), 1.2, a=0.005, r=1.0, harm=((1, 1.0), (2, 0.35), (3, 0.12)))
                add(L, e * 0.07, tc + k * beat * 0.5 * 1.0 + 0.0); add(R, e * 0.07, tc + k * beat * 0.5 + 0.012)
        if blk >= 0:
            for k in range(int(10.0 / beat)):
                tk = t0 + k * beat
                if k * beat >= 8.0 - 0.0 or blk > 0:
                    n = int(0.05 * SR); hat = rng.randn(n) * np.linspace(1, 0, n) ** 3 * 0.05
                    add(L, hat, tk + beat / 2); add(R, hat, tk + beat / 2)
                    if k % 2 == 0:
                        kk = tone(60, 0.2, a=0.002, r=0.18) * 0.18; add(L, kk, tk); add(R, kk, tk)
        # swell previo y golpe de corte
        if blk > 0:
            tt = t0
            sw = whoosh(1.0) * 0.06; add(L, sw, tt - 1.0); add(R, sw, tt - 1.0)
            hit = tone(55, 0.7, a=0.003, r=0.6) * 0.35; add(L, hit, tt); add(R, hit, tt)
    for t, kind in sfx:
        x = {"ping": ping, "chime": chime, "whoosh": whoosh}[kind]() * 0.25; add(L, x, t); add(R, x, t)
    # fundido final
    fade = np.ones(N); nf = int(1.5 * SR); fade[-nf:] = np.linspace(1, 0, nf)
    return np.stack([L * fade, R * fade], 1)

def write(path, a):
    a = a / max(1e-9, np.abs(a).max()) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())

def make(out, total=65.0, sfx=(), lufs=-31.0, seed=1):
    tmp = out + ".raw.wav"; write(tmp, mix(total, sfx, seed))
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", f"loudnorm=I={lufs}:TP=-3:LRA=7", "-ar", "44100", out])

if __name__ == "__main__":
    make(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 65.0)
    print("ok")
