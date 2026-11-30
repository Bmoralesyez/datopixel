from scenes_base import *
GREY = (0.62, 0.64, 0.7); FEA = (0.95, 0.93, 0.85)

def hammer(R, c, s=1.0, rot=0.0):
    s *= 1.9
    M = rotmat(Z, rot)
    box(R, c, (0.07 * s, 0.38 * s, 0.07 * s), (0.55, 0.38, 0.22), M=M)
    box(R, (c[0] + math.sin(rot) * -0.38 * s * 0, c[1] + 0.4 * s * math.cos(rot), c[2]), (0.3 * s, 0.12 * s, 0.12 * s), GREY, M=M)

def feather(R, c, s=1.0, rot=0.0):
    s *= 1.9
    M = rotmat(Z, rot)
    box(R, c, (0.04 * s, 0.34 * s, 0.015 * s), FEA, M=M)
    box(R, (c[0] + 0.07 * s, c[1] + 0.08 * s, c[2]), (0.1 * s, 0.22 * s, 0.01 * s), (1, 1, 1), M=M)

def fall(t, t0, y0, y1, g):
    if t < t0: return y0
    return max(y1, y0 - 0.5 * g * (t - t0) ** 2)

def scene1(t):
    lg(); set_cam((0, 0, 11), (0, 0, 0)); R = sky((6, 6, 20), (22, 16, 44)); moon_ground(R, -3.4)
    astronaut(R, (-1.3, -1.6, 0), 1.3, sstep(0.5, 2.0, t))
    y = fall(t, 5.0, -0.2, -3.0, 1.3)
    hammer(R, (0.3, y, 0.2), 1.0); feather(R, (0.75, y, 0.2), 1.0)
    return finish(R, bloom=0.12)

def scene2(t):
    lg(); set_cam((0, 0, 11), (0, 0, 0)); R = sky()
    R.billboard((-1.5, 0.0, -2), 7.0, (60, 120, 220), True, 0.28)
    box(R, (0, 0, -0.5), (0.03, 4.2, 0.1), (0.8, 0.8, 0.9))
    for xc in (-1.5, 1.5): box(R, (xc, -3.5, 0), (1.3, 0.1, 0.4), (0.4, 0.42, 0.5))
    c = t % 7.0
    for i in range(16):
        a = i * 2.3; R.billboard((-1.5 + 1.1 * math.sin(a + t * 0.8), -3 + ((i * 0.43 + t * 0.4) % 6.0), 0.5), 0.16, (190, 220, 255), True, 0.5)
    hy = fall(c, 0.8, 3.0, -2.9, 9.0); fy = max(-2.9, 3.0 - 0.7 * max(0, c - 0.8))
    hammer(R, (-2.0, hy, 0.2)); feather(R, (-1.0 + 0.25 * math.sin(c * 4), fy, 0.2), 1.0, 0.4 * math.sin(c * 4))
    my = fall(c, 0.8, 3.0, -2.9, 1.5)
    hammer(R, (1.0, my, 0.2)); feather(R, (2.0, my, 0.2))
    return finish(R, bloom=0.1)

def scene3(t):
    lg(); set_cam((0, 0, 11), (0, 0, 0)); R = sky()
    f = sstep(1.0, 4.5, t)
    box(R, (0, -3.3, 0), (2.4, 0.06, 0.2), (0.6, 0.62, 0.7))
    h1 = max(0.02, 6.0 * f); h2 = max(0.02, 0.2 * f)
    box(R, (-1.2, -3.3 + h1 / 2, 0), (0.5, h1 / 2, 0.3), GREY, em=(0.05, 0.05, 0.08))
    box(R, (1.2, -3.3 + h2 / 2, 0), (0.5, h2 / 2, 0.3), FEA, em=(0.1, 0.1, 0.1))
    hammer(R, (-1.2, -3.3 + h1 + 0.9, 0), 0.9); feather(R, (1.2, -3.3 + h2 + 0.6, 0), 0.8)
    return finish(R, bloom=0.12)

def scene4(t):
    lg(); set_cam((0, 0, 11), (0, 0, 0)); R = sky((6, 6, 20), (22, 16, 44)); moon_ground(R, -3.4)
    for k in range(7): box(R, (-2.4, -2.8 + k * 0.8, 0), (0.12 if k % 2 == 0 else 0.07, 0.03, 0.05), (0.9, 0.9, 0.5))
    y = fall(t, 1.5, 2.2, -3.0, 1.6); landed = t > 1.5 + math.sqrt(2 * 5.2 / 1.6)
    hammer(R, (-0.6, y, 0.2), 1.1); feather(R, (0.6, y, 0.2), 1.1)
    if landed:
        tl = t - (1.5 + math.sqrt(2 * 5.2 / 1.6)); a = max(0, 1 - tl / 1.5)
        for k in range(8):
            ang = k * 0.8; R.billboard((-0.0 + math.cos(ang) * (0.4 + tl * 1.2), -3.0 + abs(math.sin(ang)) * tl * 0.6, 0.5), 0.5 + tl * 0.3, (200, 200, 210), True, 0.6 * a)
    return finish(R, bloom=0.12)

def scene5(t):
    lg(); set_cam((0, 0, 11), (0, 0, 0)); R = sky((6, 6, 20), (22, 16, 44)); moon_ground(R, -3.4)
    c = t % 6.0; y = fall(c, 1.0, 3.2, -3.0, 2.2)
    ball(R, (-1.9, y, 0.2), 0.25, (0.9, 0.3, 0.3)); ball(R, (-1.0, y, 0.2), 0.45, (0.3, 0.6, 0.95))
    box(R, (0.0, y, 0.2), (0.3, 0.3, 0.3), (0.3, 0.8, 0.4)); hammer(R, (1.0, y, 0.2), 0.9); feather(R, (1.9, y, 0.2), 0.9)
    return finish(R, bloom=0.12)

def scene6(t):
    lg(); set_cam((0, 0, 11), (0, 0, 0)); R = sky()
    R.billboard((-1.5, 0.0, -2), 7.0, (60, 120, 220), True, 0.2)
    box(R, (0, 0, -0.5), (0.03, 4.2, 0.1), (0.8, 0.8, 0.9))
    for xc in (-1.5, 1.5): box(R, (xc, -3.5, 0), (1.3, 0.1, 0.4), (0.4, 0.42, 0.5))
    c = t % 8.0
    ball(R, (-1.5, fall(c, 0.5, 3.0, -3.2, 9.8 * 0.6), 0.2), 0.35, (0.3, 0.6, 0.95))
    ball(R, (1.5, fall(c, 0.5, 3.0, -3.2, 9.8 * 0.6 / 6), 0.2), 0.35, (0.3, 0.6, 0.95))
    return finish(R, bloom=0.12)

SCENES = [(scene1, 10.0), (scene2, 10.0), (scene3, 10.0), (scene4, 10.0), (scene5, 10.0), (scene6, 10.0), (scene7, 5.0)]
