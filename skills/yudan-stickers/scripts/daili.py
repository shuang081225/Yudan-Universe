"""代鲤 · 震惊、自闭、装死、好耶。坐标原点随身体部件切换。"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from math import sin, cos, pi, copysign
K = '#351d32'
R = '#f42238'
S = '#b20d30'
H = '#ff6960'
W = '#fffefa'
B = '#c1c6dc'
F = '#fff4d9'
D = '#7a1230'
Y = '#ffcb39'

def new():
    return Image.new('RGBA', (144, 144))

def use(i):
    global im, d
    im = i
    d = ImageDraw.Draw(i)

def pt(x, y):
    return (round(X + x * sx), round(A + y * sy))

def e(x, y, w, h, c, o=None, n=1):
    d.ellipse([pt(x - w * copysign(1, sx), y - h), pt(x + w * copysign(1, sx), y + h)], c, o, n)

def l(c, n, *a):
    d.line([pt(*p) for p in zip(a[::2], a[1::2])], c, n, joint='curve')

def p(c, o, x, y, *args):
    a = [pt(x, y)]
    for v in args:
        if len(v) == 2:
            x, y = v
            a.append(pt(x, y))
            continue
        u, b, h, j, m, k = v
        for i in range(1, 18):
            t = i / 17
            r = 1 - t
            a.append(pt(r ** 3 * x + 3 * r * r * t * u + 3 * r * t * t * h + t ** 3 * m, r ** 3 * y + 3 * r * r * t * b + 3 * r * t * t * j + t ** 3 * k))
        x, y = (m, k)
    d.polygon(a, c)
    if o:
        d.line(a + [a[0]], o, 2, joint='curve')

def star(x, y, r):
    for t, c in [(r, K), (r - 1, Y), (r * 0.45, W)]:
        d.polygon([pt(x + cos(i * pi / 4) * t * (0.39 if i % 2 else 1), y + sin(i * pi / 4) * t * (0.39 if i % 2 else 1)) for i in range(8)], c)

def base(x=72, y=0, w=1, h=1):
    global X, A, sx, sy
    X, A, sx, sy = (x, y, w, h)

def pulse(t, a, b):
    return sin(pi * (t - a) / (b - a)) ** 2 if a < t < b else 0

def ease(t, a, b):
    v = min(1, max(0, (t - a) / (b - a)))
    return v * v * (3 - 2 * v)

def frame(i, k):
    t = i % 60
    z = t * pi / 30
    active = [ease(t, 6, 10) - ease(t, 38, 46), ease(t, 2, 9) - ease(t, 50, 58), ease(t, 5, 9) - ease(t, 48, 55), 1][k]
    check = lift = scan = anger = look = bounce = 0
    beat = t % 20
    leap = pulse(beat, 3, 18)
    step = sin(z * 2)
    hide = ease(t, 14, 24) - ease(t, 41, 52) if k == 1 else 0
    squash = [pulse(t, 0, 8) + pulse(t, 18, 25), active * 0.88, 0, pulse((beat + 4) % 20, 0, 8)][k]
    h = 1 + 0.014 * sin(z * 2) - 0.13 * squash
    w = 1 + 0.085 * squash
    x = 72
    y = 113 * (1 - h)
    if k == 0:
        x += active * 1.6 * sin(t * 2)
        y -= 3 * pulse(t, 7, 19)
    if k == 3:
        h = 0.84 + 0.06 * leap - 0.115 * squash
        w = 0.96 + 0.095 * squash
        y = 113 * (1 - h) - 9 * leap
        x += 9 * step
    use(new())
    base()
    for s in [-1, 1]:
        f = lift if s == (1 if t < 24 else -1) else 0
        base(x + s * (19 + 10 * f), y + 112 * h, s, 1)
        e(0, 0, 11 + 2 * squash, 5 + 2 * f, S, K, 2)
        e(3, -1, 6, 3, R)
        l(H, 1, 3, -3, 6, -3)
        l(D, 1, 5, 2, 5, 4)
    base(x, y, w, h)
    tail = sin(2 * z) * 4
    p(S, K, 29, 86, (43, 81 + tail, 51, 87 + tail, 47, 96 + tail), (44, 98 + tail, 41, 97, 39, 96), (48, 106, 44, 113, 39, 111), (31, 109, 28, 98, 29, 86))
    e(0, 39, 19, 10, W, K, 2)
    e(0, 73, 39, 39, S, K, 2)
    e(0, 76, 36, 35, '#ecc6af')
    e(0, 73, 34, 35, F)
    e(-4, 70, 29, 34, '#fff9e9')

    def arm(s, angle):
        base(x + s * 33 * w, y + 73 * h, s, 1)
        a = angle
        for j in range(3):
            c = [K, S, R][j]
            for k in range(17):
                r = 6 - j * 0.95 - 0.007 * k * k
                e(k * cos(a), k * sin(a), r, r, c)
        e(14 * cos(a), 14 * sin(a) - 2, 2, 1, H)
    for s in [-1, 1]:
        if check and s == 1:
            continue
        arm(s, 1.06 + 0.13 * sin(2 * z) + [-2.17 * active, 0.35 * active, -0.7 * active, -2.56 + 0.39 * s * step][k])
    for s in [-1, 1]:
        base(x, y, s * w, h)
        tip = 3 * sin(2 * z - 0.9) + 4 * squash
        p(B, K, 20, 40, (44, 46, 32, 75, 37, 82 + tip), (32, 83 + tip, 30, 81, 29, 79), (29, 84, 31, 86 + tip, 32, 87 + tip), (18, 90 + tip, 22, 70, 22, 66))
        p(W, None, 23, 51, (37, 56, 26, 73, 35, 80 + tip), (28, 78, 29, 73, 27, 73), (24, 78, 27, 84, 29, 86 + tip), (20, 85, 26, 66, 23, 51))
        p(W, K, 30, 54, (35, 46, 41, 51, 46, 56), (46, 64, 36, 65, 30, 54))
        p(R, None, 33, 53, (36, 49, 41, 52, 45, 56), (43, 59), (40, 57), (38, 59))
        e(39, 54, 2, 1, H)
        e(21, 70, 7 + anger, 3, '#ffac99')
        for j in [18, 21, 24]:
            l('#f57876', 1, j, 71, j + 1, 69)
        blink = pulse(t, 51, 57) if k == 0 else 0
        ey = 62
        hh = 10 - 8 * blink
        if active < 0.12 or (k == 2 and s == 1 and (26 < t < 37)):
            if active > 0.12:
                hh = 2 + 7 * (ease(t, 26, 29) - ease(t, 34, 37))
                look = -0.6
            e(15, ey, 8, hh, W, K, 2)
            xx = 14 + s * look * 3
            if hh > 3:
                e(xx, ey, 6, hh, D, K)
                e(xx, ey + hh * 0.46, 5, hh * 0.5, R)
                e(xx, ey - 1, 3, hh * 0.58, K)
                e(xx, ey + hh * 0.7, 3, 1.5, H)
                e(xx - 2 * s, ey - hh * 0.51, 2, 2, W)
                e(xx + 3 * s, ey + 1, 1, 1, W)
            l(K, 3, 6, ey - hh + 3 + anger * 2, 17, ey - hh, 23, ey - hh, 26, ey - hh - 2)
            l(K, 2, 7, 54 + anger * 2, 21, 47 - anger)
        elif k == 0:
            e(13, 61, 8 + 3 * active, 10 + active, W, K, 2)
            e(13, 61, 5 - 2.5 * active, 7 - 3.5 * active, D, K)
            e(12, 59, 1, 1, W)
            l(K, 2, 11, 47, 17, 46, 21, 48)
        elif k == 1:
            l(K, 3, 7, 65, 17, 62, 22, 60)
            e(20, 66, 2, 3, '#85d5fd', K)
            for j in [10, 14, 18]:
                l('#746099', 2, j, 54, j, 59 - j % 3)
        elif k == 2:
            l(K, 3, 9, 56, 20, 67)
            l(K, 3, 9, 67, 20, 56)
        else:
            l(K, 3, 7, 65, 14, 57, 16, 57, 23, 64)
            e(19, 69, 5, 2, '#ff8875')
        m = [6, -6, -3, 5][k] * active + 2 * sin(2 * z - 0.7)
        p(R, K, 2, 73, (7, 66, 12, 79, 17, 72 - m), (17, 82, 5, 80, 2, 73))
        l(H, 1, 5, 73, 7, 73, 10, 75)
        p(B, K, 0, 29, (24, 26, 40, 42, 35, 64), (33, 71, 28, 73, 23, 71), (28, 67, 27, 59, 23, 55), (16, 50, 11, 45, 8, 39))
        p(W, None, 2, 31, (21, 27, 37, 44, 34, 59), (32, 57, 32, 55, 31, 55), (32, 64, 29, 68, 26, 69), (31, 54, 16, 53, 9, 37))
        l('#e0e3ee', 2, 22, 39, 28, 47, 30, 53)
    base(x, y, w, h)
    p(B, K, -14, 33, (-17, 41, -12, 51, -5, 53), (-6, 50), (-1, 54, 3, 56, 7, 54), (3, 49, 14, 42, 11, 32))
    p(W, None, -12, 34, (-15, 42, -10, 48, -7, 50), (-8, 44), (-5, 51, 1, 53, 4, 53), (1, 47, 9, 44, 9, 33))
    if active > 0.15 and k != 1:
        e(0, 81, [4, 0, 3, 6][k], max(2, 6 * active), D, K)
        e(0, 84, 3, 2, H)
    else:
        l(K, 2, -2, 76, 0, 74, 2, 76)
    if k == 1:
        tiny = im.getbbox()
        o = im.crop(tiny)
        o = o.resize((round(o.width * (1 - 0.48 * hide)), round(o.height * (1 - 0.79 * hide))), 0)
        use(new())
        im.alpha_composite(o, (72 - o.width // 2, 118 - o.height - round(6 * hide)))
    base(0)
    if k == 0:
        bounce = 8 * pulse(t, 6, 23) + 5 * pulse(t, 23, 33)
        if active > 0.45:
            for s in [-1, 1]:
                for j in [-1, 0, 1]:
                    for width, c in [(5, K), (3, Y)]:
                        l(c, width, 72 + s * 49, 65 + j * 6, 72 + s * 61, 65 + j * 13)
                star(72 + s * 39, 24 + 3 * sin(4 * z), 6)
    if k == 3:
        bounce = 4 + leap * 2
        for j in range(10):
            r = (t / 30 + 0.37 * j) % 1
            if r < 0.06 or r > 0.95:
                continue
            xx = 72 + (-1) ** j * (49 + 13 * sin(pi * r)) + 3 * sin(3 * z + j)
            yy = 10 + 100 * r
            if j % 3 == 0:
                star(xx, yy, 7 * sin(pi * r))
            else:
                l([Y, '#5bd8ff', H][j % 3], 3, xx, yy, xx + 4 * cos(j + 5 * z), yy + 4 * sin(j + 5 * z))
        for s in [-1, 1]:
            for width, c in [(11, K), (7, R)]:
                l(c, width, x + s * 33 * w, y + 59 * h, x + s * 31, y + 45 * h, x + s * 23, y + 34 * h - bounce)
    if k == 1:
        grow = ease(t, 8, 21) - ease(t, 44, 55)
        rim = (y + 34 * h) * (1 - hide) + 114 * hide - 15 * pulse(t, 3, 17) - 10 * pulse(t, 44, 56)
        base(x + hide * sin(5 * z), rim, 1 + 0.83 * grow, 1 + 0.44 * grow)
    else:
        base(x + sin(z * 3) * bounce * 0.29, y + 34 * h - bounce)
    p('#677397', K, -23, 0, (-21, -13, -18, -19, -13, -19), (13, -19), (20, -19, 22, -7, 23, 0))
    p('#a6bad5', None, -19, -2, (-18, -10, -15, -17, -12, -17), (13, -17), (19, -16, 20, -6, 20, -2))
    p('#49516e', None, -17, -2, (-15, -12), (-11, -16), (-5, -16), (-8, -2))
    p('#eef6fa', None, -5, -2, (-2, -16), (12, -16), (15, -2))
    l(W, 5, 6, -14, 7, -4)
    l('#7c91b4', 2, 15, -13, 18, -4)
    l(W, 1, -13, -17, 13, -17)
    p('#7d86a0', K, -26, -3, (25, -3), (26, 0), (24, 2), (-24, 2), (-26, 0))
    l(W, 2, -23, -2, 23, -2)
    base(0)
    if k == 1:
        for j in range(3):
            r = 2.5 * (ease(t, 24 + 4 * j, 28 + 4 * j) - ease(t, 40, 44))
            if r > 0.25:
                e(60 + j * 12, 74 + sin(3 * z + j), r, r, K)
    if k == 2:
        angle = 90 * (ease(t, 5, 13) - ease(t, 44, 55)) + 4 * pulse(t, 13, 19)
        a = im.rotate(-angle, expand=True)
        a = a.crop(a.getbbox())
        use(new())
        im.alpha_composite(a, (72 - a.width // 2, 118 - a.height - round(6 * pulse(t, 13, 20))))
        if 26 < t < 37:
            star(107, 42, 4 + 4 * pulse(t, 26, 37))
        if 13 < t < 21:
            f = (t - 13) / 8
            for s in [-1, 1]:
                for j in range(3):
                    e(72 + s * (42 + 14 * f + 4 * j), 111 - j * 4 - 6 * sin(pi * f), 5 * (1 - f), 4 * (1 - f), W, K)
    return im
font = None

def title(i, k, custom=None):
    a = new()
    dd = ImageDraw.Draw(a)
    s = custom or ['震惊了！', '自闭了', '装死', '好耶！'][k]
    for j, c in enumerate(s):
        xx = 72 + (j - (len(s) - 1) / 2) * 23 + 3 * (k in (0, 3))
        yy = 130 - round(3 * pulse(i, 12 + j, 22 + j) + 3 * pulse(i, 31 + j, 41 + j))
        dd.text((xx, yy), c, font=font, anchor='mm', fill=Y if j in [1, 3] else W, stroke_width=2, stroke_fill=K)
    a.putalpha(a.getchannel('A').point(lambda x: 255 if x > 100 else 0))
    return a
