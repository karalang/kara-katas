// LeetCode #3449 bench -- C: the star arm
// (binary search on the answer, greedy left-to-
// right feasibility sweep) on 6 random cases from
// the LCG: 40000..50000 games, points
// 500000..1000000, m = 10^9. The checksum folds
// in each case's answer. Generation is inside
// the timed region.

#include <stdio.h>
#include <stdlib.h>

static int feasible(const long long *points, long long n, long long m,
                    long long x) {
    if (x <= 0) return 1;
    long long moves = 0;
    long long pre = 0;
    for (long long i = 0; i < n; i++) {
        long long need = (x + points[i] - 1) / points[i];
        long long k = need - pre;
        if (i + 1 < n && k < 1) k = 1;
        if (k > 0) {
            moves += 2 * k - 1;
            if (moves > m) return 0;
            pre = k - 1;
        } else {
            pre = 0;
        }
    }
    return moves <= m;
}

static long long maximize_the_minimum_game_score(const long long *points, long long n, long long m) {
    long long biggest = 0;
    for (long long i = 0; i < n; i++)
        if (points[i] > biggest) biggest = points[i];
    long long lo = 0, hi = m * biggest;
    while (lo < hi) {
        long long mid = lo + (hi - lo + 1) / 2;
        if (feasible(points, n, m, mid))
            lo = mid;
        else
            hi = mid - 1;
    }
    return lo;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3449;
    long long check = 0;
    long long *points = malloc(50000 * sizeof(long long));
    for (int c = 0; c < 6; c++) {
        long long n = 40000 + next_random(&seed) % 10001;
        for (long long i = 0; i < n; i++)
            points[i] = 500000 + next_random(&seed) % 500001;
        check = (check * 131 + maximize_the_minimum_game_score(points, n, 1000000000LL)) %
                1000000007LL;
    }
    free(points);
    printf("6 queries: checksum %lld\n", check);
    return 0;
}
