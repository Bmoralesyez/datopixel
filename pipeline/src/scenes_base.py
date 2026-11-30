#!/usr/bin/env python3
"""Helpers comunes para escribir escenas (cabecera de todos los <pre>scenes.py).
Uso en un archivo de escenas:
    from scenes_base import *
    def scene1(t): lg(); set_cam((0,0,11),(0,0,0)); R = sky(); box(R,(0,0,0),(1,.5,.5),(1,.8,.2)); return finish(R, bloom=.15)
    SCENES = [(scene1,10.0), ..., (scene7,5.0)]   # 6 planos de 10 s + cierre de 5 s (65 s)
Convenciones: medios lados en box; colores 0–1; billboard con color 0–255; mantener objetos dentro de x∈[-2.2,2.2]
a distancia 11 (vista vertical, medio ancho ≈ ±3.0). Sin texto dentro de la animación."""
import math
import numpy as np
from engine import *  # noqa
from engine import Raster, Mesh, uv_sphere, cylinder, box as _box, set_cam, set_light, finish, rotmat, sstep, lerp, X, Y, Z, gradient_bg, starfield

CYL = cylinder(1.0, 1.0, 14); CONE = cylinder(1.0, 1.0, 14, r1=0.001); SPH = uv_sphere(10, 14); BOX = _box(1, 1, 1)


def lg(): set_light((0.4, 0.8, 0.5), 0.45, 0.75)

def sky(top=(8, 8, 28), bottom=(30, 20, 60), seed=3):
    return Raster(starfield(gradient_bg(top, bottom), seed))

def box(R, c, h, col, em=None, M=None):
    h = (max(h[0], 1e-3), max(h[1], 1e-3), max(h[2], 1e-3))
    R.mesh(BOX.transformed(M, c) if False else _box(*h).transformed(M, c), color=col, emissive=em or (0, 0, 0))

def ball(R, c, r, col, em=None):
    R.mesh(SPH.transformed(None, c, r), color=col, emissive=em or (0, 0, 0))

def cyl(R, c, r, h, col, em=None, M=None):
    R.mesh(CYL.transformed(M, c, 1.0) if False else cylinder(r, h, 14).transformed(M, c), color=col, emissive=em or (0, 0, 0))

def cone(R, c, r, h, col, em=None, M=None):
    R.mesh(cylinder(r, h, 14, 0.001).transformed(M, c), color=col, emissive=em or (0, 0, 0))

def hazy(R, pos, size, col, alpha=0.4):
    R.billboard(pos, size, col, True, alpha)

def astronaut(R, c, s=1.0, arm_up=0.0):
    """Astronauta low-poly (blanco, visor dorado). arm_up 0..1 levanta el brazo derecho (hacia +x)."""
    x, y, z = c
    box(R, (x, y, z), (0.32 * s, 0.45 * s, 0.22 * s), (0.92, 0.92, 0.95))
    ball(R, (x, y + 0.72 * s, z), 0.26 * s, (0.92, 0.92, 0.95))
    box(R, (x + 0.05 * s, y + 0.74 * s, z + 0.2 * s), (0.2 * s, 0.13 * s, 0.1 * s), (0.9, 0.7, 0.2), em=(0.15, 0.1, 0.0))
    box(R, (x - 0.12 * s, y - 0.75 * s, z), (0.12 * s, 0.32 * s, 0.14 * s), (0.85, 0.85, 0.9))
    box(R, (x + 0.12 * s, y - 0.75 * s, z), (0.12 * s, 0.32 * s, 0.14 * s), (0.85, 0.85, 0.9))
    box(R, (x - 0.45 * s, y + 0.05 * s, z), (0.1 * s, 0.3 * s, 0.1 * s), (0.85, 0.85, 0.9))
    ax = lerp(0.45, 0.7, arm_up); ay = lerp(0.0, 0.35, arm_up)
    box(R, (x + ax * s, y + ay * s, z), (0.1 * s if arm_up < .5 else 0.3 * s, 0.3 * s if arm_up < .5 else 0.1 * s, 0.1 * s), (0.85, 0.85, 0.9))

def moon_ground(R, y=-3.6):
    box(R, (0, y - 0.6, 0), (3.2, 0.6, 1.0), (0.55, 0.55, 0.58))
    for i, (cx, r) in enumerate(((-1.8, 0.35), (0.9, 0.5), (2.0, 0.28))):
        ball(R, (cx, y + 0.0, 0.4), r, (0.42, 0.42, 0.46))

def logo(R, t, s=1.0):
    """Isotipo DatoPixel: signo de interrogación voxel naranja/rojo con bola azul."""
    rows = ["01110", "10001", "00001", "00010", "00100", "00000", "00100"]
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == "1" and r < 5:
                k = (r + c) / 8.0
                col = (lerp(0.95, 0.75, k), lerp(0.55, 0.22, k), 0.12)
                box(R, ((c - 2) * 0.62 * s, (3 - r) * 0.62 * s + 0.8, 0.0), (0.3 * s, 0.3 * s, 0.3 * s), col, em=(0.1, 0.04, 0.0))
    ball(R, (0.0, (3 - 6) * 0.62 * s + 0.8, 0.0), 0.34 * s, (0.2, 0.45, 1.0), em=(0.05, 0.15, 0.4))

def scene7(t):
    """Cierre de 5 s: logo con ondas y fundido (idéntico en todos los videos)."""
    lg(); set_cam((0, 0, 11), (0, 0, 0))
    R = sky()
    a = sstep(0.2, 1.5, t); fade = 1 - sstep(4.2, 5.0, t)
    for k in range(3):
        f = ((t * 0.5) + k / 3.0) % 1.0
        R.billboard((0, 0.5, -1.0), 1.0 + 7.0 * f, (80, 140, 255), True, 0.35 * (1 - f) * a * fade)
    logo(R, t, s=0.75 * (0.6 + 0.4 * a))
    img = finish(R, bloom=0.2)
    return (img * fade).astype(np.uint8)
