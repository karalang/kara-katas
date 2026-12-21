// LeetCode #1453 bench -- C: pair-defined centers, same workload.
#include <stdio.h>
#include <math.h>
static int px[60], py[60];
static long count_inside(double cx, double cy, double r) {
    long count = 0;
    for (int i = 0; i < 60; i++) {
        double dx = px[i] - cx, dy = py[i] - cy;
        if (dx * dx + dy * dy <= r * r + 1e-9) count++;
    }
    return count;
}
static long num_points(double r) {
    long best = 0;
    for (int i = 0; i < 60; i++) {
        long single = count_inside(px[i], py[i], r);
        if (single > best) best = single;
        for (int j = 0; j < 60; j++) {
            if (i == j) continue;
            double dx = px[j] - px[i], dy = py[j] - py[i];
            double dist = sqrt(dx * dx + dy * dy);
            if (dist > 2 * r || dist == 0) continue;
            double h = sqrt(r * r - dist * dist / 4);
            double mx = (px[i] + px[j]) / 2.0, my = (py[i] + py[j]) / 2.0;
            double ox = -dy / dist * h, oy = dx / dist * h;
            long c1 = count_inside(mx + ox, my + oy, r);
            if (c1 > best) best = c1;
            long c2 = count_inside(mx - ox, my - oy, r);
            if (c2 > best) best = c2;
        }
    }
    return best;
}
int main(void) {
    long seed = 1453;
    long check = 0;
    for (int round = 0; round < 100; round++) {
        for (int i = 0; i < 60; i++) {
            seed = (seed * 1103515245L + 12345) % 2147483648L;
            px[i] = (seed / 65536) % 51;
            seed = (seed * 1103515245L + 12345) % 2147483648L;
            py[i] = (seed / 65536) % 51;
        }
        check = (check * 131 + num_points(10)) % 1000000007L;
    }
    printf("100 rounds of 60 points: checksum %ld\n", check);
    return 0;
}
