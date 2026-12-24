// LeetCode #1956 bench -- C: the star arm (bounding-box cells, k-th
// smallest distance by sorting a reused buffer) on 20 rounds of 50
// points with coordinates in 1..100 from the LCG, k drawn from 1..50
// after each round's points.
#include <stdio.h>
#include <stdlib.h>

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long min_days_k_variants(long long points[][2], long long n, long long k) {
    long long min_x = points[0][0];
    long long max_x = points[0][0];
    long long min_y = points[0][1];
    long long max_y = points[0][1];
    for (long long i = 1; i < n; i++) {
        if (points[i][0] < min_x) min_x = points[i][0];
        if (points[i][0] > max_x) max_x = points[i][0];
        if (points[i][1] < min_y) min_y = points[i][1];
        if (points[i][1] > max_y) max_y = points[i][1];
    }
    long long dist[50];
    long long best = 1000000;
    for (long long x = min_x; x <= max_x; x++) {
        for (long long y = min_y; y <= max_y; y++) {
            for (long long i = 0; i < n; i++) {
                dist[i] = llabs(x - points[i][0]) + llabs(y - points[i][1]);
            }
            qsort(dist, (size_t)n, sizeof(long long), cmp_ll);
            if (dist[k - 1] < best) best = dist[k - 1];
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 1956;
    long long check = 0;
    for (int round = 0; round < 20; round++) {
        long long points[50][2];
        for (int i = 0; i < 50; i++) {
            points[i][0] = 1 + next_random(&seed) % 100;
            points[i][1] = 1 + next_random(&seed) % 100;
        }
        long long k = 1 + next_random(&seed) % 50;
        long long got = min_days_k_variants(points, 50, k);
        check = (check * 131 + got) % 1000000007;
    }
    printf("20 rounds of 50 points: checksum %lld\n", check);
    return 0;
}
