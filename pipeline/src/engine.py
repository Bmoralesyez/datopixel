#!/usr/bin/env python3
"""Motor 3D low-poly (rasterizador por software en numpy), reconstruido el 30/11/2026.
Estilo: sombreado plano por cara, resolución interna 540x960, 15 FPS, escalado a 1080x1920.
API (compatible en espíritu con el motor perdido engine4.py):
  Mesh: uv_sphere(lat,lon), cylinder(r,h,seg,r1), box(sx,sy,sz) (medios lados), plane_grid(w,d,n)
        mesh.transformed(M=None, pos=(0,0,0), scale=1.0)
  Raster(img=None): .mesh(mesh, color=(r,g,b)0-1, emissive=(r,g,b), spec=0.0) ; .billboard(pos,size,col0_255,soft=True,alpha=1)
  set_cam(pos,tgt,roll=0,fov=52) ; set_light(dir,amb,diff) ; finish(R,bloom=0.2) -> uint8 [960,540,3]
  Utilidades: rotmat(axis,ang), sstep(a,b,x), lerp(a,b,t), gradient_bg(top,bottom), starfield(seed)
Cámara por defecto mira hacia -z; +x es derecha; +y arriba. Vista vertical (aspecto 9:16)."""
import math
import numpy as np

W, H = 540, 960
X = np.array([1.0, 0, 0]); Y = np.array([0, 1.0, 0]); Z = np.array([0, 0, 1.0])
CAM = {"pos": np.array([0, 0, 11.0]), "tgt": np.zeros(3), "roll": 0.0, "fov": 52.0}
LIGHT = {"dir": np.array([0.4, 0.8, 0.5]), "amb": 0.45, "diff": 0.75}


def lerp(a, b, t): return a + (b - a) * t
def sstep(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))) if b != a else 1.0
    return t * t * (3 - 2 * t)


def rotmat(axis, ang):
    a = np.asarray(axis, float); a = a / (np.linalg.norm(a) + 1e-12); c, s = math.cos(ang), math.sin(ang); x, y, z = a
    return np.array([[c + x*x*(1-c), x*y*(1-c) - z*s, x*z*(1-c) + y*s],
                     [y*x*(1-c) + z*s, c + y*y*(1-c), y*z*(1-c) - x*s],
                     [z*x*(1-c) - y*s, z*y*(1-c) + x*s, c + z*z*(1-c)]])


def set_cam(pos, tgt, roll=0.0, fov=52.0):
    CAM.update(pos=np.array(pos, float), tgt=np.array(tgt, float), roll=roll, fov=fov)

def set_light(d, amb=0.45, diff=0.75):
    LIGHT.update(dir=np.array(d, float) / np.linalg.norm(d), amb=amb, diff=diff)


class Mesh:
    def __init__(self, V, F): self.V = np.asarray(V, float); self.F = np.asarray(F, int)
    def transformed(self, M=None, pos=(0, 0, 0), scale=1.0):
        V = self.V * scale
        if M is not None: V = V @ np.asarray(M).T
        return Mesh(V + np.asarray(pos, float), self.F)


def box(sx, sy, sz):
    V = [[x * sx, y * sy, z * sz] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    F = [[0, 2, 3], [0, 3, 1], [4, 5, 7], [4, 7, 6], [0, 1, 5], [0, 5, 4], [2, 6, 7], [2, 7, 3], [0, 4, 6], [0, 6, 2], [1, 3, 7], [1, 7, 5]]
    return Mesh(V, F)

def uv_sphere(lat=10, lon=14):
    V = [[0, 1, 0]]
    for i in range(1, lat):
        a = math.pi * i / lat
        for j in range(lon):
            b = 2 * math.pi * j / lon; V.append([math.sin(a) * math.cos(b), math.cos(a), math.sin(a) * math.sin(b)])
    V.append([0, -1, 0]); F = []
    for j in range(lon): F.append([0, 1 + (j + 1) % lon, 1 + j])
    for i in range(lat - 2):
        for j in range(lon):
            a = 1 + i * lon + j; b = 1 + i * lon + (j + 1) % lon; c = a + lon; d = b + lon
            F += [[a, b, d], [a, d, c]]
    last = len(V) - 1
    for j in range(lon): F.append([last, 1 + (lat - 2) * lon + j, 1 + (lat - 2) * lon + (j + 1) % lon])
    return Mesh(V, F)

def cylinder(r=1.0, h=1.0, seg=12, r1=None):
    r1 = r if r1 is None else r1; V = []; F = []
    for k in range(seg):
        a = 2 * math.pi * k / seg; V += [[r * math.cos(a), -h, r * math.sin(a)], [r1 * math.cos(a), h, r1 * math.sin(a)]]
    V += [[0, -h, 0], [0, h, 0]]; bc, tc = 2 * seg, 2 * seg + 1
    for k in range(seg):
        a = 2 * k; b = 2 * ((k + 1) % seg)
        F += [[a, b, b + 1], [a, b + 1, a + 1], [bc, b, a], [tc, a + 1, b + 1]]
    return Mesh(V, F)

def plane_grid(w=4.0, d=4.0, n=4):
    V = []; F = []
    for i in range(n + 1):
        for j in range(n + 1): V.append([-w + 2 * w * j / n, 0, -d + 2 * d * i / n])
    for i in range(n):
        for j in range(n):
            a = i * (n + 1) + j; F += [[a, a + n + 1, a + 1], [a + 1, a + n + 1, a + n + 2]]
    return Mesh(V, F)


def gradient_bg(top=(8, 8, 28), bottom=(30, 20, 60)):
    t = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - t) + np.array(bottom)[None, None, :] * t) * np.ones((H, W, 1))

def starfield(img, seed=3, n=140):
    rng = np.random.RandomState(seed)
    for _ in range(n):
        x, y = rng.randint(0, W), rng.randint(0, H); v = rng.randint(120, 255)
        img[y, x] = [v, v, min(255, v + 20)]
        if rng.rand() < 0.2 and x + 1 < W: img[y, x + 1] = [v * .6, v * .6, v * .7]
    return img


class Raster:
    def __init__(self, img=None):
        self.img = (np.array(img, float) if img is not None else gradient_bg()).copy()
        self.z = np.full((H, W), 1e9)
        f = 1.0 / math.tan(math.radians(CAM["fov"]) / 2)
        fw = (CAM["tgt"] - CAM["pos"]); self.fw = fw / np.linalg.norm(fw)
        up = np.array([0, 1.0, 0]); r = np.cross(self.fw, up)
        if np.linalg.norm(r) < 1e-6: r = np.array([1.0, 0, 0])
        r /= np.linalg.norm(r); u = np.cross(r, self.fw)
        c, s = math.cos(CAM["roll"]), math.sin(CAM["roll"])
        self.r = r * c + u * s; self.u = -r * s + u * c; self.f = f
        self.sx = W / 2.0; self.sy = H / 2.0

    def _proj(self, P):
        d = P - CAM["pos"]; xc = d @ self.r; yc = d @ self.u; zc = d @ self.fw
        zc_safe = np.maximum(zc, 1e-3)
        px = self.sx + (xc / zc_safe) * self.f * (H / 2.0)
        py = self.sy - (yc / zc_safe) * self.f * (H / 2.0)
        return px, py, zc

    def mesh(self, m, tex=None, color=(0.8, 0.8, 0.8), emissive=(0, 0, 0), spec=0.0):
        V, F = m.V, m.F
        px, py, zc = self._proj(V)
        col = np.array(color, float); em = np.array(emissive if emissive is not None else (0, 0, 0), float)
        L = LIGHT["dir"]
        for tri in F:
            a, b, c = tri
            if zc[a] < 0.2 or zc[b] < 0.2 or zc[c] < 0.2: continue
            n = np.cross(V[b] - V[a], V[c] - V[a]); ln = np.linalg.norm(n)
            if ln < 1e-12: continue
            n /= ln
            cen = (V[a] + V[b] + V[c]) / 3
            if n @ (CAM["pos"] - cen) < 0: continue  # cara trasera
            lam = max(0.0, n @ L); shade = LIGHT["amb"] + LIGHT["diff"] * lam
            rgb = np.clip(col * shade + em + spec * (lam ** 8), 0, 1.6) * 255
            x0 = int(max(0, math.floor(min(px[a], px[b], px[c])))); x1 = int(min(W - 1, math.ceil(max(px[a], px[b], px[c]))))
            y0 = int(max(0, math.floor(min(py[a], py[b], py[c])))); y1 = int(min(H - 1, math.ceil(max(py[a], py[b], py[c]))))
            if x1 < x0 or y1 < y0: continue
            xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            den = (py[b] - py[c]) * (px[a] - px[c]) + (px[c] - px[b]) * (py[a] - py[c])
            if abs(den) < 1e-9: continue
            w0 = ((py[b] - py[c]) * (xs - px[c]) + (px[c] - px[b]) * (ys - py[c])) / den
            w1 = ((py[c] - py[a]) * (xs - px[c]) + (px[a] - px[c]) * (ys - py[c])) / den
            w2 = 1 - w0 - w1
            inside = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
            if not inside.any(): continue
            zz = w0 * zc[a] + w1 * zc[b] + w2 * zc[c]
            zb = self.z[y0:y1 + 1, x0:x1 + 1]
            ok = inside & (zz < zb)
            if not ok.any(): continue
            zb[ok] = zz[ok]
            self.img[y0:y1 + 1, x0:x1 + 1][ok] = rgb

    def billboard(self, pos, size, col=(255, 255, 255), soft=True, alpha=1.0):
        p = np.asarray(pos, float)[None, :]
        px, py, zc = self._proj(p)
        if zc[0] < 0.2: return
        rad = size * 0.5 * self.f * (H / 2.0) / zc[0]
        if rad < 0.4: return
        x0 = int(max(0, px[0] - rad - 1)); x1 = int(min(W - 1, px[0] + rad + 1))
        y0 = int(max(0, py[0] - rad - 1)); y1 = int(min(H - 1, py[0] + rad + 1))
        if x1 < x0 or y1 < y0: return
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        d = np.sqrt((xs - px[0]) ** 2 + (ys - py[0]) ** 2) / rad
        a = np.clip(1 - d, 0, 1) ** (1.6 if soft else 0.0001) if soft else (d <= 1).astype(float)
        a = a * alpha
        vis = zc[0] < self.z[y0:y1 + 1, x0:x1 + 1] + 0.05
        a = a * vis
        reg = self.img[y0:y1 + 1, x0:x1 + 1]
        reg[:] = reg * (1 - a[..., None]) + np.array(col, float)[None, None, :] * a[..., None]


def _blur(a, k):
    out = a.copy()
    for _ in range(2):
        c = np.cumsum(np.pad(out, ((0, 0), (k + 1, k), (0, 0)), mode='edge'), axis=1)
        out = (c[:, 2 * k + 1:] - c[:, :-2 * k - 1]) / (2 * k + 1)
        c = np.cumsum(np.pad(out, ((k + 1, k), (0, 0), (0, 0)), mode='edge'), axis=0)
        out = (c[2 * k + 1:] - c[:-2 * k - 1]) / (2 * k + 1)
    return out


def finish(R, bloom=0.15):
    img = R.img
    if bloom > 0:
        bright = np.clip(img - 170, 0, None)
        small = bright[::4, ::4]
        b = _blur(small, 3)
        b = np.kron(b, np.ones((4, 4, 1)))[:H, :W]
        img = img + b * bloom * 3.0
    return np.clip(img, 0, 255).astype(np.uint8)
