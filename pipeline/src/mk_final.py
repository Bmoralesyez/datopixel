#!/usr/bin/env python3
"""Ensambla el video final: voz Kokoro por plano + cama sonora + subtítulos karaoke (palabra activa en caja roja).
  python3 mk_final.py <pre> <video_sin_audio.mp4> <planos.json> [sfx.json]
  planos.json = [[offset, ventana, texto], ...]  offsets 0,10,...,60 ; ventanas 9.4 (último 4.6); números en palabras.
Salida: <pre>_k_final_subtitulado_ligero.mp4 (≤30 MiB). Imprime 'planos (n, velocidad, duración, inicio)':
velocidad ≤1.1 correcta; ≥1.15 -> acortar el texto y repetir.
Subtítulos: se dibujan con PIL (Poppins Bold) como capas PNG y se superponen con ffmpeg (no hay libass/fuentes fiables)."""
import sys, os, json, subprocess, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kokoro_es as K, audio as A

pre, vid, planos_f = sys.argv[1:4]
sfx = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else []
planos = json.load(open(planos_f)); SR = 24000
BASE = 1.05  # el conversor propio habla ~7% más lento que el espeak original
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"

total = 65.0
voice = np.zeros(int(total * SR)); info = []; words_all = []
for n, (off, win, text) in enumerate(planos, 1):
    sp = BASE
    a = K.synth(text, sp)
    # recorta silencio final
    nz = np.where(np.abs(a) > 0.01)[0]; a = a[:nz[-1] + 1] if len(nz) else a
    d = len(a) / SR
    if d > win:
        sp = BASE * d / win * 1.02; a = K.synth(text, sp); nz = np.where(np.abs(a) > 0.01)[0]; a = a[:nz[-1] + 1]; d = len(a) / SR
    st = off + 0.25
    i = int(st * SR); voice[i:i + len(a)] += a[:len(voice) - i]
    info.append((n, round(sp, 2), round(d, 2), st))
    ws = text.split(); lens = np.array([len(w) + (4 if re.search(r"[.,;:!?]$", w) else 0) for w in ws], float)
    cum = np.concatenate([[0], np.cumsum(lens)]) / lens.sum() * d
    for k, w in enumerate(ws): words_all.append((st + cum[k], st + cum[k + 1], w))
print("planos (n, velocidad, duración, inicio):", info)

A.write("/tmp/_v.wav", np.stack([voice, voice], 1)) if False else None
import wave
with wave.open(f"{pre}_voz.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(voice, -1, 1) * 32767).astype(np.int16).tobytes())
A.make(f"{pre}_cama.wav", total, sfx)
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", f"{pre}_voz.wav", "-af", "loudnorm=I=-22.5:TP=-2:LRA=7", "-ar", "44100", f"{pre}_voz_n.wav"])

# ---- subtítulos karaoke ----
f = ImageFont.truetype(FONT, 78)
chunks = []; cur = []
for w in words_all:
    cur.append(w)
    if len(cur) >= 5 or re.search(r"[.!?]$", w[2]) or (len(cur) >= 3 and re.search(r"[,;:]$", w[2])): chunks.append(cur); cur = []
if cur: chunks.append(cur)
os.makedirs(f"{pre}_subs", exist_ok=True); states = []
def layout(ch):
    ws = [w[2] for w in ch]; mid = (len(ws) + 1) // 2 if len(ws) > 2 else len(ws)
    lines = [list(range(0, mid)), list(range(mid, len(ws)))] if len(ws) > 2 else [list(range(len(ws)))]
    return [l for l in lines if l]
d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
for ci, ch in enumerate(chunks):
    lines = layout(ch)
    for ai in range(len(ch)):
        t0 = ch[ai][0]; t1 = ch[ai + 1][0] if ai + 1 < len(ch) else ch[ai][1]
        if ai == len(ch) - 1: t1 = ch[ai][1] + 0.15
        im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        y = 1480
        for ln in lines:
            sp = d.textlength(" ", font=f); widths = [d.textlength(ch[i][2], font=f) for i in ln]
            x = (1080 - (sum(widths) + sp * (len(ln) - 1))) / 2
            for i, wd in zip(ln, widths):
                if i == ai: d.rounded_rectangle((x - 12, y - 4, x + wd + 12, y + 104), 18, fill=(225, 30, 45, 255))
                d.text((x, y), ch[i][2], font=f, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(20, 12, 30, 255) if i != ai else (225, 30, 45, 255))
                x += wd + sp
            y += 118
        p = f"{pre}_subs/s{len(states):04d}.png"; im.save(p); states.append((t0, t1, p))
# lista concat con duraciones (huecos transparentes)
blank = f"{pre}_subs/blank.png"; Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)).save(blank)
lines = []; t = 0.0
for t0, t1, p in states:
    if t0 > t + 1e-3: lines += [f"file '{os.path.abspath(blank)}'", f"duration {t0 - t:.3f}"]
    lines += [f"file '{os.path.abspath(p)}'", f"duration {max(0.04, t1 - t0):.3f}"]; t = max(t, t1)
lines += [f"file '{os.path.abspath(blank)}'", f"duration {max(0.1, total - t):.3f}", f"file '{os.path.abspath(blank)}'"]
open(f"{pre}_subs/list.txt", "w").write("\n".join(lines))
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{pre}_subs/list.txt", "-vf", "fps=30,format=rgba",
                       "-c:v", "png", f"{pre}_subs.mov"])
out = f"{pre}_k_final_subtitulado_ligero.mp4"
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", f"{pre}_subs.mov", "-i", f"{pre}_voz_n.wav", "-i", f"{pre}_cama.wav",
                       "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=0[v];[2:a][3:a]amix=inputs=2:duration=longest:normalize=0[a]",
                       "-map", "[v]", "-map", "[a]", "-t", str(total), "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
print(out, round(os.path.getsize(out) / 2**20, 1), "MiB")
