/* blocks_engine.c: the drawing engine of the building-blocks body (source/blocks_body.py). raster() and the ink idea are
   copied from the Birthday dancer's dancer_raster.c (branch claude/birthday2-chat1, commit 1ae1f6d2b) and changed: every
   part has its own line rule, lines can be drawn on a surface, and cloth and hair are simulated here. */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))

/* P: nt*9 screen x, y, depth a corner. col: nt*3 bytes. part: nt. uv: nt*6, where each corner lies on a painted cloth (u < 0: plain), or NULL;
   ub, vb: that place for every dot. */
void raster(int nt, const float *P, const uint8_t *col, const int *part, int W, int H, float *zb, int *ib, uint8_t *cb, const float *uv, float *ub, float *vb) {
  for (int t = 0; t < nt; t++) {
    const float *p = P + 9 * t;
    float x0 = p[0], y0 = p[1], x1 = p[3], y1 = p[4], x2 = p[6], y2 = p[7];
    float A = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0);
    if (fabsf(A) < 1e-6f || p[2] < .1f || p[5] < .1f || p[8] < .1f) continue;
    float iA = 1.f / A, i0 = 1.f / p[2], i1 = 1.f / p[5], i2 = 1.f / p[8];
    int xa = MAX(0, (int)floorf(MIN(x0, MIN(x1, x2)))), xb = MIN(W - 1, (int)ceilf(MAX(x0, MAX(x1, x2))));
    int ya = MAX(0, (int)floorf(MIN(y0, MIN(y1, y2)))), yb = MIN(H - 1, (int)ceilf(MAX(y0, MAX(y1, y2))));
    for (int y = ya; y <= yb; y++)
      for (int x = xa; x <= xb; x++) {
        float px = x + .5f, py = y + .5f;
        float b = ((px - x0) * (y2 - y0) - (x2 - x0) * (py - y0)) * iA;
        float c = ((x1 - x0) * (py - y0) - (px - x0) * (y1 - y0)) * iA;
        float a = 1.f - b - c;
        if (a < -1e-4f || b < -1e-4f || c < -1e-4f) continue;
        float z = 1.f / (a * i0 + b * i1 + c * i2);
        long k = (long)y * W + x;
        if (z >= zb[k]) continue;
        zb[k] = z; ib[k] = part[t];
        cb[3 * k] = col[3 * t]; cb[3 * k + 1] = col[3 * t + 1]; cb[3 * k + 2] = col[3 * t + 2];
        if (uv) {
          const float *q = uv + 6 * t;
          if (q[0] < 0 || A * 1.f > 1e30f) { ub[k] = -1; continue; }
          ub[k] = z * (a * q[0] * i0 + b * q[2] * i1 + c * q[4] * i2);
          vb[k] = z * (a * q[1] * i0 + b * q[3] * i1 + c * q[5] * i2);
        }
      }
  }
}

/* Ink. group[part]: parts of one group meet without a line; jump[part]: how much nearer (m) a part must be than what is
   behind it before its edge is drawn; own[part] 0: never inked;
   inner[part]: how much of the line is kept where the part meets its own group (fingers against the palm). rs, rw: strong and weak line radius in px. */
void ink(int W, int H, int xa, int ya, int xb, int yb, float *zb, int *ib, uint8_t *cb, const int *group, const int *chain, const float *jump,
         const float *own, const float *inner, float rs, float rw, const uint8_t *col) {
  int w = xb - xa, h = yb - ya;
  if (w <= 0 || h <= 0) return;
  float *E = calloc((size_t)w * h, sizeof(float));
  for (int y = ya; y < yb; y++)
    for (int x = xa; x < xb; x++) {
      long k = (long)y * W + x;
      int p = ib[k];
      if (p <= 0 || own[p] <= 0) continue;
      float e = 0;
      for (int n = 0; n < 4; n++) {
        int X = x + (n == 0) - (n == 1), Y = y + (n == 2) - (n == 3);
        if (X < 0 || Y < 0 || X >= W || Y >= H) continue;
        long q = (long)Y * W + X;
        int pq = ib[q];
        if (pq == 0) { e = rs; break; }
        float dz = zb[q] - zb[k];
        if (dz > jump[p]) e = MAX(e, (dz > 3 * jump[p] || dz > .05f ? rs : rw) * (pq > 0 && group[pq] == group[p] ? inner[p] : 1.f));
        else if (pq > 0 && group[pq] != group[p] && chain[pq] != chain[p] && own[pq] > 0 && (dz > 0 || (dz == 0 && pq < p))) e = MAX(e, rw);
      }
      E[(long)(y - ya) * w + x - xa] = e * own[p];
    }
  for (int y = 0; y < h; y++)
    for (int x = 0; x < w; x++) {
      float r = E[(long)y * w + x];
      if (r <= .2f) continue;
      long k = (long)(y + ya) * W + x + xa;
      float z = zb[k];
      int R = (int)ceilf(r);
      for (int j = -R; j <= R; j++)
        for (int i = -R; i <= R; i++) {
          if (i * i + j * j > r * r) continue;
          int X = x + xa + i, Y = y + ya + j;
          if (X < 0 || Y < 0 || X >= W || Y >= H) continue;
          long q = (long)Y * W + X;
          if (zb[q] < z - .03f) continue;
          cb[3 * q] = col[0]; cb[3 * q + 1] = col[1]; cb[3 * q + 2] = col[2];
          if (ib[q] == 0) ib[q] = -1;
        }
    }
  free(E);
}

/* Lines drawn on a surface: n points (x, y, depth), a new line where brk is 1; rad px each; hidden where something is
   nearer by eps; own colour each point. */
void strokes(int n, const float *p, const uint8_t *brk, const float *rad, const uint8_t *col, float eps, int W, int H,
             const float *zb, const int *ib, uint8_t *cb) {
  for (int i = 1; i < n; i++) {
    if (brk[i]) continue;
    const float *a = p + 3 * (i - 1), *b = p + 3 * i;
    float L = hypotf(b[0] - a[0], b[1] - a[1]);
    int m = MAX(1, (int)ceilf(L * 1.5f));
    for (int s = 0; s <= m; s++) {
      float u = (float)s / m, x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u, z = a[2] + (b[2] - a[2]) * u;
      float r = rad[i - 1] + (rad[i] - rad[i - 1]) * u;
      int cx = (int)x, cy = (int)y;
      if (cx < 0 || cy < 0 || cx >= W || cy >= H || zb[(long)cy * W + cx] < z - eps) continue;
      int R = (int)ceilf(r);
      for (int j = -R; j <= R; j++)
        for (int k = -R; k <= R; k++) {
          float dx = cx + k + .5f - x, dy = cy + j + .5f - y;
          if (dx * dx + dy * dy > r * r) continue;
          int X = cx + k, Y = cy + j;
          if (X < 0 || Y < 0 || X >= W || Y >= H) continue;
          long q = (long)Y * W + X;
          if (ib[q] <= 0 || zb[q] < z - eps || zb[q] > z + .12f) continue;
          cb[3 * q] = col[3 * i]; cb[3 * q + 1] = col[3 * i + 1]; cb[3 * q + 2] = col[3 * i + 2];
        }
    }
  }
}

/* Cloth and hair: n points joined by links. Pinned points go from pin0 to pin1 over the step; the body (ncap rounded
   (fall, hang: see below); rods, each from cap0 to cap1: ax ay az bx by bz r) pushes points out; the floor holds them up. soft: links' own give. */
void cloth(int n, double *x, double *o, const int *pin, const double *pin0, const double *pin1, int nl, const int *lk, const double *rest,
           const double *soft, int ncap, const double *cap0, const double *cap1, int steps, double dt, double drag, double g, double floor_y,
           double marg, int iters, const int *skip, const double *fall, const double *hang0, const double *hang1) {
  double *c = malloc(sizeof(double) * 7 * MAX(1, ncap));
  for (int s = 1; s <= steps; s++) {
    double u = (double)s / steps;
    for (int i = 0; i < 7 * ncap; i++) c[i] = cap0[i] + (cap1[i] - cap0[i]) * u;
    for (int i = 0; i < n; i++) {
      double *X = x + 3 * i, *O = o + 3 * i;
      if (pin[i]) {
        for (int k = 0; k < 3; k++) { O[k] = X[k]; X[k] = pin0[3 * i + k] + (pin1[3 * i + k] - pin0[3 * i + k]) * u; }
        continue;
      }
      for (int k = 0; k < 3; k++) {
        double v = (X[k] - O[k]) * (1 - drag * dt);
        double lim = 12 * dt; if (v > lim) v = lim; if (v < -lim) v = -lim;
        O[k] = X[k]; X[k] += v + (k == 1 ? -g * dt * dt : 0);
      }
    }
    for (int it = 0; it < iters; it++) {
      for (int l = 0; l < nl; l++) {
        int a = lk[2 * l], b = lk[2 * l + 1];
        double *A = x + 3 * a, *B = x + 3 * b, d[3], q = 0;
        for (int k = 0; k < 3; k++) { d[k] = B[k] - A[k]; q += d[k] * d[k]; }
        q = sqrt(q) + 1e-12;
        if (soft[l] < 0 && q < rest[l]) continue;                 /* a string: it only pulls */
        double e = (1 - rest[l] / q) * fabs(soft[l]);
        double wa = pin[a] ? 0 : 1, wb = pin[b] ? 0 : 1, wt = wa + wb;
        if (wt == 0) continue;
        for (int k = 0; k < 3; k++) { A[k] += d[k] * e * wa / wt; B[k] -= d[k] * e * wb / wt; }
      }
      for (int i = 0; i < n; i++) {
        if (pin[i]) continue;
        double *X = x + 3 * i;
        for (int j = 0; j < ncap; j++) {
          if (skip[i] >> j & 1) continue;
          const double *q = c + 7 * j;
          double ab[3], ap[3], L = 0, t = 0, r = q[6] + marg, D = 0, v[3];
          for (int k = 0; k < 3; k++) { ab[k] = q[3 + k] - q[k]; ap[k] = X[k] - q[k]; L += ab[k] * ab[k]; t += ab[k] * ap[k]; }
          t = L > 1e-12 ? MIN(1, MAX(0, t / L)) : 0;
          for (int k = 0; k < 3; k++) { v[k] = ap[k] - ab[k] * t; D += v[k] * v[k]; }
          if (D >= r * r) continue;
          D = sqrt(D) + 1e-9;
          for (int k = 0; k < 3; k++) X[k] = q[k] + ab[k] * t + v[k] * r / D;
        }
        if (fall[i] > 0) {                                        /* a skirt has weight: each point stays at least this far below the waist */
          double e = 0, h[6];
          for (int k = 0; k < 6; k++) h[k] = hang0[k] + (hang1[k] - hang0[k]) * u;
          for (int k = 0; k < 3; k++) e += (X[k] - h[k]) * h[3 + k];
          if (e > -fall[i]) for (int k = 0; k < 3; k++) X[k] -= (e + fall[i]) * h[3 + k];
        }
        if (X[1] < floor_y + marg) { X[1] = floor_y + marg; for (int k = 0; k < 3; k += 2) x[3 * i + k] -= (x[3 * i + k] - o[3 * i + k]) * .4; }
      }
    }
  }
  free(c);
}
