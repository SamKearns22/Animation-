/* dancer_raster.c: the dancer kit's drawing engine (source/dancer.py): solid shapes to flat colour with a depth for
   every pixel, then one ink line wherever a nearer thing ends. Compiled by dancer.py the first time it is used. */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))

/* P: nt*9 (x,y,z a corner), UV nt*6, NL nt*3 (light), mat, part: nt. mats: nm*8 floats r,g,b, sr,sg,sb, threshold, tex(-1).
   tex: list of (offset,w,h) ints, texd RGBA bytes. zb depth, ib part, cb rgb. */
void raster(int nt, const float *P, const float *UV, const float *NL, const int *mat, const int *part, const float *mats,
            const int *texi, const uint8_t *texd, int W, int H, float *zb, int *ib, uint8_t *cb) {
  for (int t = 0; t < nt; t++) {
    const float *p = P + 9 * t;
    float x0 = p[0], y0 = p[1], x1 = p[3], y1 = p[4], x2 = p[6], y2 = p[7];
    float A = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0);
    if (fabsf(A) < 1e-6f || p[2] < .2f || p[5] < .2f || p[8] < .2f) continue;
    float iA = 1.f / A, i0 = 1.f / p[2], i1 = 1.f / p[5], i2 = 1.f / p[8];
    int xa = MAX(0, (int)floorf(MIN(x0, MIN(x1, x2)))), xb = MIN(W - 1, (int)ceilf(MAX(x0, MAX(x1, x2))));
    int ya = MAX(0, (int)floorf(MIN(y0, MIN(y1, y2)))), yb = MIN(H - 1, (int)ceilf(MAX(y0, MAX(y1, y2))));
    const float *m = mats + 8 * mat[t], *uv = UV + 6 * t, *nl = NL + 3 * t;
    int tx = (int)m[7];
    for (int y = ya; y <= yb; y++)
      for (int x = xa; x <= xb; x++) {
        float px = x + .5f, py = y + .5f;
        float b = ((px - x0) * (y2 - y0) - (x2 - x0) * (py - y0)) * iA;
        float c = ((x1 - x0) * (py - y0) - (px - x0) * (y1 - y0)) * iA;
        float a = 1.f - b - c;
        if (a < -1e-4f || b < -1e-4f || c < -1e-4f) continue;
        float w0 = a * i0, w1 = b * i1, w2 = c * i2, z = 1.f / (w0 + w1 + w2);
        long k = (long)y * W + x;
        if (z >= zb[k]) continue;
        float L = (w0 * nl[0] + w1 * nl[1] + w2 * nl[2]) * z;
        float r, g, bl;
        if (tx >= 0) {
          float u = (w0 * uv[0] + w1 * uv[2] + w2 * uv[4]) * z, v = (w0 * uv[1] + w1 * uv[3] + w2 * uv[5]) * z;
          const int *ti = texi + 3 * tx;
          int tw = ti[1], th = ti[2];
          float fx = MIN(MAX(u, 0.f), 1.f) * (tw - 1), fy = MIN(MAX(v, 0.f), 1.f) * (th - 1);
          int ix = MIN((int)fx, tw - 2), iy = MIN((int)fy, th - 2);
          fx -= ix; fy -= iy;
          const uint8_t *q = texd + ti[0] + 4 * ((long)iy * tw + ix);
          float c4[4];
          for (int n = 0; n < 4; n++)
            c4[n] = (q[n] * (1 - fx) + q[4 + n] * fx) * (1 - fy) + (q[4 * tw + n] * (1 - fx) + q[4 * tw + 4 + n] * fx) * fy;
          if (c4[3] < 128) continue;
          float s = L < m[6] ? m[3] / MAX(m[0], 1.f) : 1.f;
          r = c4[0] * s; g = c4[1] * s; bl = c4[2] * s;
        } else {
          const float *s = L < m[6] ? m + 3 : m;
          r = s[0]; g = s[1]; bl = s[2];
        }
        zb[k] = z; ib[k] = part[t];
        cb[3 * k] = (uint8_t)r; cb[3 * k + 1] = (uint8_t)g; cb[3 * k + 2] = (uint8_t)bl;
      }
  }
}

/* A flat card (a head) at depth zc, bulging towards us by R: spr sw*sh RGBA, placed at x0,y0; cx,cy,rx,ry the bulge. */
void card(const uint8_t *spr, int sw, int sh, int x0, int y0, float zc, float R, float cx, float cy, float rx, float ry,
          int id, int neck, int W, int H, float *zb, int *ib, uint8_t *cb) {
  for (int y = MAX(0, -y0); y < sh && y + y0 < H; y++)
    for (int x = MAX(0, -x0); x < sw && x + x0 < W; x++) {
      const uint8_t *q = spr + 4 * ((long)y * sw + x);
      if (q[3] < 128) continue;
      float dx = (x + x0 - cx) / rx, dy = (y + y0 - cy) / ry, d = 1 - dx * dx - dy * dy;
      float z = zc - (d > 0 ? R * sqrtf(d) : 0);
      long k = (long)(y + y0) * W + x + x0;
      if (z >= zb[k] && !(ib[k] == neck && z - zb[k] < .16f)) continue;     /* the chin always covers its own neck */
      zb[k] = z; ib[k] = id;
      cb[3 * k] = q[0]; cb[3 * k + 1] = q[1]; cb[3 * k + 2] = q[2];
    }
}

/* Ink. cls[part]: line class: 0 no ink of its own; group[part]: parts of one group meet without a line unless the
   depth jumps. rs/rw: radius in px at 1 m (divided by the depth) of the strong (outer) and weak (inner) lines. */
void ink(int W, int H, int xa, int ya, int xb, int yb, float *zb, int *ib, uint8_t *cb, const int *cls, const int *group, const int *chain,
         float jump, float rs, float rw, const uint8_t *col, int inkid) {
  int w = xb - xa, h = yb - ya;
  if (w <= 0 || h <= 0) return;
  uint8_t *E = calloc((size_t)w * h, 1);
  for (int y = ya; y < yb; y++)
    for (int x = xa; x < xb; x++) {
      long k = (long)y * W + x;
      int p = ib[k];
      if (p <= 0 || !cls[p]) continue;
      int e = 0;
      for (int n = 0; n < 4; n++) {
        int X = x + (n == 0) - (n == 1), Y = y + (n == 2) - (n == 3);
        if (X < 0 || Y < 0 || X >= W || Y >= H) continue;
        long q = (long)Y * W + X;
        int pq = ib[q];
        if (pq == 0) { e = 2; break; }
        float dz = zb[q] - zb[k];
        if (dz > jump) { e = 2; break; }
        if (pq > 0 && group[pq] != group[p] && chain[pq] != chain[p] && (dz > 0 || (dz == 0 && pq < p) || !cls[pq]) && dz > -jump) e = 1;
      }
      E[(long)(y - ya) * w + x - xa] = e;
    }
  for (int y = 0; y < h; y++)
    for (int x = 0; x < w; x++) {
      int e = E[(long)y * w + x];
      if (!e) continue;
      long k = (long)(y + ya) * W + x + xa;
      float z = zb[k];
      if (ib[k] == inkid) continue;
      float r = (e == 2 ? rs : rw) / z;
      int R = (int)ceilf(r);
      for (int j = -R; j <= R; j++)
        for (int i = -R; i <= R; i++) {
          if (i * i + j * j > r * r) continue;
          int X = x + xa + i, Y = y + ya + j;
          if (X < 0 || Y < 0 || X >= W || Y >= H) continue;
          long q = (long)Y * W + X;
          if (zb[q] < z - jump * .5f) continue;                  /* never over something nearer */
          cb[3 * q] = col[0]; cb[3 * q + 1] = col[1]; cb[3 * q + 2] = col[2];
          if (ib[q] == 0) { ib[q] = -1; }
        }
    }
  free(E);
}
