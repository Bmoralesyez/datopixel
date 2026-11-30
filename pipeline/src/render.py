#!/usr/bin/env python3
"""Renderiza escenas a mp4.
  python3 render.py <modulo_escenas> scene k      # k=1..6 -> <pre>_s<k>.mp4 ; k=0 -> escena 7 (<pre>_s0.mp4)
  python3 render.py <modulo_escenas> preview k t1,t2,t3   # PNG con fotogramas
  python3 render.py <modulo_escenas> concat       # une 1,2,3,4,5,6,0 -> <pre>_video.mp4 (ORDEN IMPORTANTE)
Los mp4 salen a 30 fps (cada fotograma 15 fps se duplica), 1080x1920, h264 yuv420p."""
import sys, os, importlib, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.getcwd())
mod = importlib.import_module(sys.argv[1]); pre = sys.argv[1].replace("scenes", "")
cmd = sys.argv[2]; FPS = 15

def idx(k): return 6 if k == 0 else k - 1

if cmd == "scene":
    k = int(sys.argv[3]); fn, dur = mod.SCENES[idx(k)]; n = int(dur * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "540x960", "-r", "15", "-i", "-",
                          "-vf", "scale=1080:1920:flags=bicubic,fps=30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", f"{pre}_s{k}.mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print("done", k)
elif cmd == "preview":
    k = int(sys.argv[3]); ts = [float(x) for x in sys.argv[4].split(",")]; fn, _ = mod.SCENES[idx(k)]
    ims = [Image.fromarray(fn(t)) for t in ts]
    sh = Image.new("RGB", (540 * len(ims), 960))
    for i, im in enumerate(ims): sh.paste(im, (540 * i, 0))
    sh.save(f"{pre}_prev_s{k}.png"); print("ok")
elif cmd == "concat":
    with open(f"{pre}_list.txt", "w") as f:
        for k in (1, 2, 3, 4, 5, 6, 0): f.write(f"file '{pre}_s{k}.mp4'\n")
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{pre}_list.txt", "-c", "copy", f"{pre}_video.mp4"])
    print("ok")
