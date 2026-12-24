// LeetCode #1924 bench -- C: the star arm (deterministic
// incremental minimum enclosing circle) on 2000 rounds of 2000
// points with coordinates 0..1000 from the LCG, same formulas in
// the same order as the Kara arm.
#include <math.h>
#include <stdio.h>

#define N 2000

typedef struct { double x, y, r; } Circle;

static double dist(double px, double py, double cx, double cy) {
    double dx = px - cx;
    double dy = py - cy;
    return sqrt(dx * dx + dy * dy);
}

static Circle pair_circle(double ax, double ay, double bx, double by) {
    Circle c;
    c.x = (ax + bx) / 2.0;
    c.y = (ay + by) / 2.0;
    c.r = dist(ax, ay, bx, by) / 2.0;
    return c;
}

static Circle circum_circle(double ax, double ay, double bx, double by,
                            double px, double py) {
    double d = 2.0 * (ax * (by - py) + bx * (py - ay) + px * (ay - by));
    Circle c = {0.0, 0.0, -1.0};
    if (fabs(d) < 0.000000000001) {
        return c;
    }
    double a2 = ax * ax + ay * ay;
    double b2 = bx * bx + by * by;
    double p2 = px * px + py * py;
    c.x = (a2 * (by - py) + b2 * (py - ay) + p2 * (ay - by)) / d;
    c.y = (a2 * (px - bx) + b2 * (ax - px) + p2 * (bx - ax)) / d;
    c.r = dist(ax, ay, c.x, c.y);
    return c;
}

static Circle circle3(double ax, double ay, double bx, double by,
                      double px, double py,
                      const double *xs, const double *ys, int upto) {
    Circle circ = circum_circle(ax, ay, bx, by, px, py);
    double ab2 = (ax - bx) * (ax - bx) + (ay - by) * (ay - by);
    double ap2 = (ax - px) * (ax - px) + (ay - py) * (ay - py);
    double bp2 = (bx - px) * (bx - px) + (by - py) * (by - py);
    int obtuse = bp2 > ab2 + ap2 + 0.000000000001
        || ap2 > ab2 + bp2 + 0.000000000001
        || ab2 > ap2 + bp2 + 0.000000000001;
    if (circ.r >= 0.0 && !obtuse) {
        return circ;
    }
    Circle best = {0.0, 0.0, -1.0};
    Circle cand1 = pair_circle(ax, ay, bx, by);
    if (dist(px, py, cand1.x, cand1.y) <= cand1.r + 0.000000001
        && (best.r < 0.0 || cand1.r < best.r)) {
        best = cand1;
    }
    Circle cand2 = pair_circle(ax, ay, px, py);
    if (dist(bx, by, cand2.x, cand2.y) <= cand2.r + 0.000000001
        && (best.r < 0.0 || cand2.r < best.r)) {
        best = cand2;
    }
    Circle cand3 = pair_circle(bx, by, px, py);
    if (dist(ax, ay, cand3.x, cand3.y) <= cand3.r + 0.000000001
        && (best.r < 0.0 || cand3.r < best.r)) {
        best = cand3;
    }
    if (circ.r < 0.0) {
        return best;
    }
    for (int q = 0; q < upto; q++) {
        if (dist(xs[q], ys[q], best.x, best.y) > best.r + 0.000000001) {
            return circ;
        }
    }
    return best;
}

static Circle erect_fence_ii(const double *xs, const double *ys, int n) {
    Circle c = {0.0, 0.0, 0.0};
    if (n == 0) {
        return c;
    }
    for (int i = 0; i < n; i++) {
        if (dist(xs[i], ys[i], c.x, c.y) <= c.r + 0.000000001) {
            continue;
        }
        c.x = xs[i];
        c.y = ys[i];
        c.r = 0.0;
        for (int j = 0; j < i; j++) {
            if (dist(xs[j], ys[j], c.x, c.y) <= c.r + 0.000000001) {
                continue;
            }
            c = pair_circle(xs[i], ys[i], xs[j], ys[j]);
            for (int k = 0; k < j; k++) {
                if (dist(xs[k], ys[k], c.x, c.y) <= c.r + 0.000000001) {
                    continue;
                }
                c = circle3(xs[i], ys[i], xs[j], ys[j], xs[k], ys[k], xs, ys, j);
            }
        }
    }
    return c;
}

int main(void) {
    static double xs[N], ys[N];
    long long seed = 1924;
    long long check = 0;
    for (int round = 0; round < 2000; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            xs[i] = (double)((seed / 65536) % 1001);
            seed = (seed * 1103515245 + 12345) % 2147483648;
            ys[i] = (double)((seed / 65536) % 1001);
        }
        Circle c = erect_fence_ii(xs, ys, N);
        double vs[3] = {c.x, c.y, c.r};
        for (int t = 0; t < 3; t++) {
            check = (check * 131 + (long long)(vs[t] * 1000.0 + 0.5) + 100000) % 1000000007;
        }
    }
    printf("2000 rounds of 2000 points: checksum %lld\n", check);
    return 0;
}
