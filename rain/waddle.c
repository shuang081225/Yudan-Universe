#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define W 640
#define H 360
#define TAU 6.283185307
typedef unsigned char B;
B bg[H][800][3], o[H][W][3], k[200][190][4];
double t, p, g, step;
double frac(double a) { return a - floor(a); }
double sat(double a) { return fmax(0, fmin(1, a)); }
double rnd() { return rand() / (RAND_MAX + 1.); }
void dot(int x, int y, int c, double a) {
  if (x < 0 || x >= W || y < 0 || y >= H)
    return;
  for (int h = 2; h >= 0; h--, c >>= 8)
    o[y][x][h] = o[y][x][h] * (1 - a) + (c & 255) * a + .5;
}
void line(int x, int y, int u, int v, int c, double a) {
  int n = 1 + abs(x - u) + abs(y - v);
  for (int i = 0; i <= n; i++)
    dot(x + (u - x) * i / n, y + (v - y) * i / n, c, a);
}
void ring(int x, int y, double r, double a) {
  for (int i = 0; i < 40; i++)
    if (i % 10 > 1)
      dot(x + r * cos(i * .157), y + r * .24 * sin(i * .157), 0xc2edff, a);
}
void rain(int n, int front) {
  for (int m = 0; m < n; m++) {
    double y = frac(rnd() + t * (front ? 20 : 13)) * 400 - 20;
    double x =
        frac(rnd() - y * .00056 - t * 1 + .017 * sin(p * 3 + y * .004)) * 680 -
        10;
    double d = rnd();
    int l = front ? 8 + d * 16 : 3 + d * 9;
    line(x, y, x - l * (.18 + g * .11), y + l, 0xc7edff,
         (front ? .07 : .035) + d * .12);
  }
}
void tile(int x, int y, int i, int j, double a) {
  if (i < 0 || i >= 190 || j < 0 || j >= 200)
    return;
  B *q = k[j][i];
  if (q[3] < 100)
    return;
  dot(x, y,
      ((int)(q[0] * .81 + 6) << 16) + ((int)(q[1] * .87 + 7) << 8) +
          (int)(q[2] * .89 + 16),
      a);
}
double top(double x) { return 80 * (1 - sqrt(fmax(0, 1 - x * x / 17424.))); }
double edge(double x) { return 77 + 4 * cos(x * .097); }
void umbrella(int X, int Y) {
  for (int i = -132; i <= 132; i++) {
    int v = top(i), h = edge(i);
    for (int j = v; j <= h; j++) {
      double r = i / sqrt(fmax(.01, 1 - pow(1 - j / 80., 2)));
      dot(X + i, Y + j, 0xbfeaff,
          .16 + .065 * cos(r * .097) + .14 * exp(-j * .08));
    }
    dot(X + i, Y + v, 0xd6faff, .95);
    dot(X + i, Y + v + 1, 0xbad8f5, .7);
    dot(X + i, Y + h, 0x263855, .9);
    dot(X + i, Y + h - 1, 0xe4faff, .9);
  }
  for (int m = -3; m <= 3; m++) {
    double a = m * 43;
    for (int j = 1; j < edge(a); j++) {
      int x = X + a * sqrt(1 - pow(1 - j / 80., 2));
      dot(x, Y + j, 0x253a58, .66);
      dot(x + 1, Y + j, 0xe6f8ff, .7);
    }
    line(X + a, Y + edge(a), X + a, Y + edge(a) + 3, 0x162b48, 1);
  }
  for (int i = -2; i <= 2; i++)
    line(X + i, Y - 6, X + i, Y + 1, 0x253851, 1);
  for (int i = 0; i < 190; i++) {
    double u = frac(rnd() + t * (1 + i % 6)), x = 2 * rnd() - 1;
    int y = 5 + u * u * 71, h = X + x * 130 * sqrt(1 - pow(1 - y / 80., 2));
    dot(h, Y + y, 0xf3ffff, .86);
    dot(h, Y + y + 1, 0x425470, .55);
    if (i % 5 == 0)
      dot(h + 1, Y + y, 0xeaffff, .8);
  }
  for (int i = 0; i < 20; i++) {
    double u = frac(rnd() + t * 19);
    int x = X + 220 * rnd() - 110, y = Y + top(x - X);
    line(x, y, x - u * 4, y - 5 * sin(u * 3.14), 0xf3fcff, .75 * (1 - u));
  }
  for (int i = -1; i <= 1; i += 2) {
    double u = frac(13 * t + i * .21);
    int x = X + 130 * i - 15 * u * u, y = Y + 79 + u * u * 187;
    line(x, y, x + 1, y - 2 - 6 * u, 0xdafaff, .88);
    dot(x + 1, y, 0xffffff, .85);
  }
}
// Flat feet stay planted during the first half of each stride.
void foot(int X, int side) {
  double u = frac(12 * t + side * .5), up = fmax(0, -sin(TAU * u)),
         s = side ? 1 : -1;
  int x = X + 96 + s * 12 +
          round(u < .5 ? 16 - 64 * u : -16 * cos((u - .5) * TAU)),
      y = 304 + s - round(5 * up);
  for (int i = -18; i <= 18; i++) {
    int top = round(14 * sqrt(1 - i * i / 324.)), bottom = abs(i) > 15 ? 2 : 0;
    for (int j = bottom; j < top; j++) {
      int c = (j == bottom || j >= top - 2 || abs(i) > 16) ? 0x101733
              : (i == 8 || i == 13) && j < 4               ? 0x192c59
              : j < 3                                      ? 0x253968
              : i > 3 && j < 9                             ? 0x4565a0
                                                           : 0x2e4e85;
      dot(x + i, y - j, c, 1);
      dot(x + i, 307 + j, c, .19);
    }
  }
  if (u < .17) {
    ring(x, 304 + s, 4 + u * 102, .6 - u * 3);
    for (int h = 0; h < 6; h++)
      dot(x + u * 130 * cos(4 * h), 304 + s - 5 * sin(18 * u) * fabs(cos(h)),
          0xb7d9ed, .77 - u * 4);
  }
}
int main() {
  fread(bg, 1, sizeof bg, fopen("lane", "rb"));
  fread(k, 1, sizeof k, fopen("kid", "rb"));
  for (int n = 0; n < 480; n++) {
    srand(409);
    t = n / 480.;
    p = t * TAU;
    step = 12 * p;
    g = .5 + .33 * sin(3 * p) + .17 * sin(5 * p + .3);
    int X = 201 + round(6 * sin(p)),
        Y = 123 + round(1.6 * cos(2 * step) + .4 * sin(4 * p));
    for (int y = 0; y < H; y++)
      for (int x = 0; x < W; x++) {
        int i = (x + (int)round(t * 768) - X + 250) % 768;
        double w = sat((i - 736) / 32.);
        for (int j = 0; j < 3; j++)
          o[y][x][j] = bg[y][i + 32][j] * (1 - w) + bg[y][i][j] * w;
      }
    for (int i = 0; i < 270; i++) {
      int x = frac(rnd() - t) * 640, y = 259 + 100 * rnd();
      double u = frac(13 * t + rnd());
      ring(x, y, (2 + 9 * u) * (y - 180) / 145., .34 * (1 - u));
    }
    rain(690, 0);
    for (int i = -90; i <= 90; i++)
      for (int j = -10; j <= 10; j++)
        dot(X + 90 + i, 302 + j, 0x112338,
            .66 * fmax(0, 1 - i * i / 8100. - j * j / 100.));
    foot(X, 0);
    foot(X, 1);
    // Rotate around the lower belly. The umbrella follows the moving fin.
    double r = -.112 * sin(step - .14), C = cos(r), S = sin(r);
    int A = X + 94 - round(3 * sin(step)), D = Y + 161;
    for (int j = -190; j <= 20; j++)
      for (int i = -125; i < 126; i++) {
        int a = round(94 + i * C + j * S), b = round(161 - i * S + j * C);
        double bag = sat((65. - a) / 25) * sat((b - 60.) / 20),
               hair = sat((b - 79.) / 43) * sat((135. - b) / 10) *
                      sat((100. - a) / 12) * sat((a - 51.) / 8);
        a += round(hair * (3 + 5 * g + 3 * sin(7 * p - .095 * b)) +
                   bag * 2 * sin(step));
        b += round(bag * 3 * sin(2 * step - 1) +
                   hair * 2 * sin(5 * p - .12 * b));
        if (b >= 170 && a >= 62 && a < 125) {
          int end = 175 - (a - 94) * (a - 94) / 180;
          if (b > end)
            continue;
          if (b >= end - 1) {
            dot(A + i, D + j, 0x192447, 1);
            continue;
          }
          b = 169;
        } else if (b >= 176)
          continue;
        tile(A + i, D + j, a, b, 1);
        if (D + j > 218)
          tile(A + i + 4 * sin(.55 * j + 8 * p), 307 + (299 - D - j) * .84, a,
               b, .16);
      }
    int L = A + round(60 * C + 45 * S), M = D + round(60 * S - 45 * C);
    int U = L + 10 - round(4 * g + 14 * sin(step - .58)),
        V = Y - 62 + round(2 * sin(2 * step - .8) + 4 * sin(step - .55));
    for (int i = -2; i <= 2; i++)
      line(U + i, V + 3, L + i, M, i == 0 ? 0xe1eeff : 0x24354e, 1);
    for (int i = -6; i <= 6; i++) {
      int y = M + sqrt(36 - i * i);
      line(L + i, y, L + i, y + 3, 0xe7a835, 1);
    }
    umbrella(U, V);
    rain(150, 1);
    fwrite(o, 1, sizeof o, stdout);
  }
}
