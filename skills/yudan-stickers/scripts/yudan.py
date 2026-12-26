"""鱼蛋 · 从 98 × 98 像素精灵拆出身体和锅，再绘制动作。"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from math import sin, cos, pi, copysign
from pathlib import Path
K = '#201932'
B = '#517acf'
L = '#97d9ff'
D = '#25448a'
W = '#fffefa'
Y = '#ffcd3d'
R = '#ff6a71'
F = '#fef4ec'

def new(w=160, h=160):
    return Image.new('RGBA', (w, h))
src = Image.open(Path(__file__).resolve().parents[1] / 'assets' / 'yudan.png').convert('RGBA')
pan = src.crop((24, 6, 73, 26))
body = new(98, 98)
d = ImageDraw.Draw(body)
d.ellipse((25, 17, 72, 44), D, K, 2)
d.ellipse((29, 19, 69, 42), B)
d.arc((31, 20, 64, 40), 205, 264, L, 2)
body.alpha_composite(src.crop((0, 26, 98, 98)), (0, 26))

def S(t, a, b):
    u = max(0, min(1, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)

def P(t, a, b):
    return sin(pi * (t - a) / (b - a)) ** 2 if a < t < b else 0

def rect(x, y, w, h):
    return (round(x - w), round(y - h), round(x + w), round(y + h))

def sprite(A, obj, x, y, w=1, h=1, rot=0):
    obj = obj.resize((max(1, round(obj.width * w)), max(1, round(obj.height * h))), 0)
    if rot:
        obj = obj.rotate(rot, expand=True)
    A.alpha_composite(obj, (round(x - obj.width / 2), round(y - obj.height / 2)))

def star(d, x, y, r, c=Y):
    if r < 2:
        return
    for rr, col in [(r, K), (r - 1, c), (r * 0.34, W)]:
        d.polygon([(round(x + rr * cos(i * pi / 4) * (0.39 if i % 2 else 1)), round(y + rr * sin(i * pi / 4) * (0.39 if i % 2 else 1))) for i in range(8)], col)

def line(d, p, c, w=2):
    d.line([(round(x), round(y)) for x, y in p], fill=c, width=w, joint='curve')

def face(style, m, peek=0):
    a = body.copy()
    d = ImageDraw.Draw(a)
    if m < 0.05:
        return a
    for side in (-1, 1):
        x = 38 if side == -1 else 59
        if style == 2 and side == 1 and (peek > 0.08):
            d.rectangle((x - 6, 39, x + 6, 49), F)
            h = round(4 * peek)
            d.ellipse(rect(x, 46, 5, h), W, K)
            d.ellipse(rect(x - 1, 46, 2, h), K)
            if h > 1:
                d.point((x - 2, 45), W)
            line(d, [(x - 5, 46 - h), (x + 5, 46 - h)], K, 2)
            continue
        d.rectangle((x - 6, 39, x + 6, 49), F)
        if style == 0:
            r = 4 + 4 * m
            d.ellipse(rect(x, 43, r, r + 1), W, K, 2)
            d.ellipse(rect(x, 43, 3 - 1.6 * m, 4 - 2 * m), D, K)
            d.point((x, 42), W)
            line(d, [(x - 4, 32), (x, 31), (x + 4, 32)], K)
        elif style == 1:
            line(d, [(x - 5, 46 + side * 2), (x + 4, 46 - side * 2)], K, 2)
            d.ellipse(rect(x + side * 4, 49, 2, 2), L, D)
            for j in range(3):
                line(d, [(x - 4 + 3 * j, 37), (x - 4 + 3 * j, 41 - j % 2)], '#8574c4', 1)
        elif style == 2:
            for j in [-1, 1]:
                line(d, [(x - 3, 45 - 3 * j), (x + 3, 45 + 3 * j)], K, 2)
        else:
            line(d, [(x - 5, 47), (x, 41), (x + 5, 47)], K, 3)
            d.ellipse(rect(x + side * 4, 50, 4, 1.5), '#ff978b')
    if style in (0, 3):
        h = round(m * (6 if style == 0 else 5))
        d.ellipse(rect(48, 56 + h * 0.4, 3 if style == 0 else 5, h), '#722443', K, 1)
        if h > 2:
            d.ellipse(rect(48, 57 + h, 2, 1), R)
    elif style == 1:
        line(d, [(46, 57), (48, 55), (51, 57)], K)
    else:
        d.ellipse(rect(49, 56, 3, 3), R, K)
        line(d, [(45, 55), (52, 55)], K, 1)
    return a
font = None
names = ['震惊了', '自闭了', '装死', '好耶']

def caption(k, t, custom=None):
    a = new()
    d = ImageDraw.Draw(a)
    st = custom or ['震惊了！', '自闭了', '装死', '好耶！'][k]
    for j, c in enumerate(st):
        v = [-4 * P(t, 9 + j, 19 + j), 1 * sin(t * pi / 18 + j), -3 * P(t, 37 + j, 44 + j), -4 * P((t - j * 2) % 24, 4, 17)][k]
        x = 80 + (j - (len(st) - 1) / 2) * 26 + 4 * (k in (0, 3))
        d.text((x, 142 + round(v)), c, font=font, anchor='mm', stroke_width=2, stroke_fill=K, fill=[Y, L, '#c2b0ff', Y][k] if j == 1 or c == '！' else W)
    a.putalpha(a.getchannel('A').point(lambda v: 255 if v > 110 else 0))
    return a

def burst(d, x, y, f):
    if not 0 < f < 1:
        return
    for s in (-1, 1):
        for j in range(3):
            u = x + s * (34 + f * (14 + j * 5))
            v = y - 3 - j * 5 - 8 * sin(f * pi)
            d.ellipse(rect(u, v, 5 * (1 - f), 4 * (1 - f)), W, K)

def draw(k, t):
    A = new()
    d = ImageDraw.Draw(A)
    z = t * pi / 36
    if k == 0:
        m = S(t, 8, 12) - S(t, 47, 56)
        jump = P(t, 8, 23)
        cr = P(t, 1, 10) + P(t, 20, 27) * 0.68
        h = 1 + 0.075 * m - 0.16 * cr
        w = 1 - 0.04 * m + 0.1 * cr
        x = 80 + round(m * 1.6 * sin(t * 2.1))
        y = 126 - jump * 9
        sprite(A, face(k, m), x, y - 46 * h, w, h)
        lift = 21 * P(t, 8, 31) + 10 * P(t, 31, 41) + 3 * P(t, 41, 48)
        sprite(A, pan, x, y - 79 * h - lift, w, 1, 11 * sin((t - 8) * 0.27) * lift / 29)
        if m > 0.25:
            for s in [-1, 1]:
                for j in range(3):
                    a = -0.7 + j * 0.44
                    r = 45
                    line(d, [(x + s * r * cos(a), 70 + r * sin(a)), (x + s * (r + 14 * m) * cos(a), 70 + (r + 14 * m) * sin(a))], K, 6)
                    line(d, [(x + s * r * cos(a), 70 + r * sin(a)), (x + s * (r + 14 * m) * cos(a), 70 + (r + 14 * m) * sin(a))], Y, 3)
            for s in [-1, 1]:
                star(d, 80 + s * 47, 28 + 3 * sin(z * 4 + s), 7 * m)
        burst(d, x, 125, (t - 22) / 10)
    elif k == 1:
        m = S(t, 4, 11) - S(t, 60, 69)
        q = S(t, 16, 29) - S(t, 50, 62)
        spread = S(t, 8, 24) - S(t, 53, 67)
        h = 1 - 0.14 * m - 0.73 * q
        w = 1 + 0.07 * m - 0.53 * q
        y = 126
        shake = (S(t, 28, 31) - S(t, 49, 52)) * sin(2 * t)
        sprite(A, face(k, m), 80 + shake, y - 46 * h - 5 * q, w, h)
        b = 126 - 69 * h - 27 * P(t, 5, 22) - 17 * P(t, 50, 64)
        b = min(126, b + 9 * q - 3 * P(t, 30, 35))
        sprite(A, pan, 80 + shake, b - 10 - 5 * spread, 1 + 0.89 * spread, 1 + 0.5 * spread, shake * 1.8)
        for j in range(3):
            r = 2.4 * (S(t, 31 + j * 4, 35 + j * 4) - S(t, 48, 52))
            if r > 0.4:
                d.ellipse(rect(67 + 13 * j, 81 + sin(z * 3 + j), r, r), K)
        burst(d, 80, 125, (t - 28) / 9)
    elif k == 2:
        m = S(t, 7, 15) - S(t, 53, 63)
        a = 90 * m + 5 * P(t, 15, 20)
        p = S(t, 32, 35) - S(t, 43, 45)
        obj = face(k, S(t, 5, 9) - S(t, 56, 63), p)
        sprite(obj, pan, 48.5, 16)
        obj = obj.rotate(-a, expand=True)
        bb = obj.getbbox()
        obj = obj.crop(bb)
        x = 80 - 9 * P(t, 0, 14) + 6 * P(t, 9, 19)
        sprite(A, obj, x, 126 - obj.height / 2 - 5 * P(t, 15, 22))
        burst(d, 84, 125, (t - 15) / 10)
        if p > 0.1:
            star(d, 119, 37, 7 * p)
            line(d, [(107, 45), (105, 38)], Y, 3)
        elif 21 < t < 53:
            for j in range(3):
                f = (t - 21 + 7 * j) % 21 / 21
                d.ellipse(rect(46 - 11 * f, 60 - 22 * f, 2 + 2 * f, 2 + 2 * f), W, K)
    else:
        u = t % 24
        jump = P(u, 3, 21)
        cr = P((u + 5) % 24, 0, 10)
        swing = sin(z * 2)
        h = 0.94 + 0.06 * jump - 0.13 * cr
        w = 1 + 0.09 * cr
        x = 80 + 8 * swing
        y = 126 - 14 * jump
        a = face(k, 1)
        for j in [-1, 1]:
            for yy in range(53, 70):
                for xx in range(0, 19):
                    a.putpixel((xx if j < 0 else 97 - xx, yy), (0, 0, 0, 0))
        sprite(A, a, x, y - 46 * h, w, h, 8 * swing)
        top = y - 72 * h - 6 - 6 * jump
        for j in [-1, 1]:
            X = x + j * 32 * w
            Y0 = y - 45 * h + j * 4 * swing
            end = x + j * 25 - 6 * swing
            ey = top + 7 - j * 3 * swing
            pts = [(X - j * 3, Y0), (X + j * 3, Y0 - 7), (end, ey)]
            for width, c in [(12, K), (8, D), (5, B)]:
                line(d, pts, c, width)
            d.ellipse(rect(end, ey, 5, 5), B, K, 2)
        sprite(A, pan, x - 6 * swing, top, 1.15, 1, 9 * swing)
        for j in range(10):
            f = (t / 36 + j * 0.31) % 1
            xx = 80 + (-1) ** j * (45 + 17 * sin(pi * f)) + 4 * sin(2 * z + j)
            yy = 8 + 113 * f
            if f < 0.04 or f > 0.95:
                continue
            if j % 3 == 0:
                star(d, xx, yy, 8 * sin(pi * f))
            else:
                line(d, [(xx, yy), (xx + 4 * cos(z * 5 + j), yy + 5 * sin(z * 5 + j))], [R, L, Y][j % 3], 3)
    return A
