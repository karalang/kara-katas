// LeetCode #3464 bench -- C: the star arm (perimeter
// coordinates, binary search on d, greedy circular jumps
// on the doubled array) on 50 random cases of 15000
// boundary points on a side-1000000000 square at k = 25,
// points drawn as perimeter coordinates from the LCG
// (three draws combined per coordinate). The checksum
// folds in each answer.
#include <stdio.h>
#include <stdlib.h>

#define N 15000
#define SIDE 1000000000LL
#define K 25

static long long points[N][2];
static long long coords[N];
static long long doubled[2 * N];

static int cmp_asc(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    if (x != y) return x < y ? -1 : 1;
    return 0;
}

static long long lower_bound(long long target, long long lo, long long hi) {
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (doubled[mid] < target) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static int feasible(long long d) {
    if (d <= 0) return 1;
    long long start = 0;
    while (start == 0 || (start < N && coords[start] - coords[0] < d)) {
        long long cur = start;
        int ok = 1;
        for (long long jump = 0; jump < K - 1; jump++) {
            cur = lower_bound(doubled[cur] + d, cur + 1, start + N);
            if (cur >= start + N) {
                ok = 0;
                break;
            }
        }
        if (ok && doubled[cur] + d <= doubled[start] + 4 * SIDE) {
            return 1;
        }
        start++;
    }
    return 0;
}

static long long max_distance(void) {
    for (long long i = 0; i < N; i++) {
        long long x = points[i][0];
        long long y = points[i][1];
        if (y == 0) {
            coords[i] = x;
        } else if (x == SIDE) {
            coords[i] = SIDE + y;
        } else if (y == SIDE) {
            coords[i] = 3 * SIDE - x;
        } else {
            coords[i] = 4 * SIDE - y;
        }
    }
    qsort(coords, N, sizeof coords[0], cmp_asc);
    for (long long i = 0; i < 2 * N; i++) {
        doubled[i] = coords[i % N] + (i < N ? 0 : 4 * SIDE);
    }
    long long lo = 0;
    long long hi = 4 * SIDE / K;
    if (hi > SIDE) hi = SIDE;
    hi++;
    while (hi - lo > 1) {
        long long mid = (lo + hi) / 2;
        if (feasible(mid)) {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static void point_at(long long p, long long *x, long long *y) {
    if (p < SIDE) {
        *x = p;
        *y = 0;
    } else if (p < 2 * SIDE) {
        *x = SIDE;
        *y = p - SIDE;
    } else if (p < 3 * SIDE) {
        *x = 3 * SIDE - p;
        *y = SIDE;
    } else {
        *x = 0;
        *y = 4 * SIDE - p;
    }
}

int main(void) {
    long long seed = 3464;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++) {
            long long a = next_random(&seed);
            long long b = next_random(&seed);
            long long d = next_random(&seed);
            long long p = ((a * 32768 + b) * 32768 + d) % 4000000000LL;
            point_at(p, &points[i][0], &points[i][1]);
        }
        check = (check * 131 + max_distance()) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
