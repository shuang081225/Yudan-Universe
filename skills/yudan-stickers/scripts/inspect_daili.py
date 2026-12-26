"""代鲤 · 我不同意、必须严查。镜片取样自当前帧。"""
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

def frame(i, check):
    t = i % 60
    z = t * pi / 30

    def hit(a, b):
        return sum((pulse(t, j + a, j + b) for j in [15, 34]))
    scan = check * (min(1, max(0, (t - 3) / 11, 0)) if t < 45 else max(0, (57 - t) / 12))
    scan = 0.5 - 0.5 * cos(pi * scan)
    lift = 0 if check else hit(-12, 0)
    squash = 0 if check else hit(-3, 5)
    jump = 0 if check else hit(-9, -1)
    bounce = 0 if check else hit(-2, 10) * 13 + hit(10, 15) * 3
    anger = 0 if check else min(1, hit(-10, 9) + 0.45 * pulse(t, 0, 55))
    look = check * (sin(z * 2 - 0.6) * 0.48 + 0.52 * sin(z * 3)) * scan
    x = 72 + look * 9 + (-1 if t < 24 else 1) * lift * 4
    h = 1 + 0.012 * sin(z * 2) + 0.055 * jump - 0.105 * squash - 0.04 * scan
    y = 113 - 113 * h
    w = 1 + 0.085 * squash - 0.036 * jump + 0.035 * scan
    use(new())
    base()
    for s in [-1, 1]:
        f = lift if s == (1 if t < 24 else -1) else 0
        base(x + s * (19 + 10 * f), 112 - 13 * f, s, 1)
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
        arm(s, 1.06 - 1.8 * lift - 0.55 * anger + 0.13 * sin(2 * z))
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
        blink = pulse(t, 50, 56)
        ey = 62 + scan
        hh = 10 - 8 * blink - 2 * anger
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
        m = 6 * anger + 1.5 * sin(2 * z - 0.7)
        p(R, K, 2, 73, (7, 66, 12, 79, 17, 72 - m), (17, 82, 5, 80, 2, 73))
        l(H, 1, 5, 73, 7, 73, 10, 75)
        p(B, K, 0, 29, (24, 26, 40, 42, 35, 64), (33, 71, 28, 73, 23, 71), (28, 67, 27, 59, 23, 55), (16, 50, 11, 45, 8, 39))
        p(W, None, 2, 31, (21, 27, 37, 44, 34, 59), (32, 57, 32, 55, 31, 55), (32, 64, 29, 68, 26, 69), (31, 54, 16, 53, 9, 37))
        l('#e0e3ee', 2, 22, 39, 28, 47, 30, 53)
    base(x, y, w, h)
    p(B, K, -14, 33, (-17, 41, -12, 51, -5, 53), (-6, 50), (-1, 54, 3, 56, 7, 54), (3, 49, 14, 42, 11, 32))
    p(W, None, -12, 34, (-15, 42, -10, 48, -7, 50), (-8, 44), (-5, 51, 1, 53, 4, 53), (1, 47, 9, 44, 9, 33))
    if anger > 0.25:
        e(0, 78, 3, 1 + 4 * anger, D, K)
        e(0, 79 + 2 * anger, 2, 1, H)
    else:
        l(K, 2, -2, 75, 0, 74, 2, 75)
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
    if check:
        u = 22 - 7 * scan + look * 3
        v = 75 - 14 * scan + 2 * sin(z * 3)
        cx = round(x + u)
        cy = round(y + v * h)
        arm(1, 1.22 + 0.18 * scan)
        base(0)
        for n, c in [(10, K), (6, '#934532'), (2, Y)]:
            l(c, n, cx + 9, cy + 11, cx + 22, cy + 27)
        e(cx + 17, cy + 20, 6, 6, S, K, 2)
        e(cx + 16, cy + 19, 4, 4, R)
        e(cx + 15, cy + 17, 2, 1, H)
        r = round(15 + 5 * scan)
        lens = im.crop((cx - 10, cy - 10, cx + 10, cy + 10)).resize((2 * r, 2 * r), 0)
        mask = Image.new('L', lens.size)
        ImageDraw.Draw(mask).ellipse((0, 0, 2 * r - 1, 2 * r - 1), 255)
        for j, c in [(4, K), (2, Y), (0, K)]:
            e(cx, cy, r + j, r + j, c)
        im.paste(lens, (cx - r, cy - r), mask)
        d.arc((cx - r, cy - r, cx + r - 1, cy + r - 1), 0, 360, '#5382a0', 2)
        d.arc((cx - r + 3, cy - r + 3, cx + r - 4, cy + r - 4), 202, 248, W, 3)
        d.arc((cx - r + 3, cy - r + 3, cx + r - 4, cy + r - 4), 24, 56, '#91efff', 2)
        if 18 < t < 30 or 34 < t < 46:
            star(cx + r - 3, cy - r + 4, 4 + 4 * abs(sin(z * 3)))
    else:
        base(0)
        for j, s in [(15, 1), (34, -1)]:
            q = (t - j) / 9
            if 0 <= q < 1:
                for a in range(3):
                    xx = 72 + s * (32 + a * 6 + q * 13)
                    yy = 114 - a * 3 - 9 * sin(pi * q)
                    e(xx, yy, 5 * (1 - q), 4 * (1 - q), W, K)
                star(72 + s * 52, 94 - q * 13, 8 * (1 - q))
        if lift > 0.04:
            s = 1 if t < 24 else -1
            base(x + s * (19 + 10 * lift), 112 - 13 * lift, s, 1)
            e(0, 0, 11, 5 + 3 * lift, S, K, 2)
            e(2, -1, 7, 3 + 2 * lift, R)
            l(H, 1, 2, -3, 6, -3)
            l(D, 1, 5, 2, 5, 4)
        base(0)
        if anger > 0.38:
            base(23, 39 - anger * 6)
            for s in [-1, 1]:
                for b in [-1, 1]:
                    for n, c in [(5, K), (3, '#ff4932')]:
                        l(c, n, 2 * s, 9 * b, 3 * s, 4 * b, 9 * s, 2 * b)
    return im
font = None

def title(i, k, custom=None):
    a = new()
    dd = ImageDraw.Draw(a)
    s = custom or ['我不同意！', '必须严查'][k]
    for j, c in enumerate(s):
        xx = 72 + (j - (len(s) - 1) / 2) * 23 + 3 * (1 - k)
        yy = 130 - round(3 * pulse(i, 12 + j, 22 + j) + 3 * pulse(i, 31 + j, 41 + j))
        dd.text((xx, yy), c, font=font, anchor='mm', fill=Y if j in ([1, 4] if not k else [2, 3]) else W, stroke_width=2, stroke_fill=K)
    a.putalpha(a.getchannel('A').point(lambda x: 255 if x > 100 else 0))
    return a
