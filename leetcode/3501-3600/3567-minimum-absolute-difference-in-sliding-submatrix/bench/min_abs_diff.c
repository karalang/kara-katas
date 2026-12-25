// LeetCode #3567 bench -- C: the star
// arm (a sorted set per window, then
// an adjacent-gap scan stopping at a
// gap of 1) on 4 grids of 64x64 at k
// = 12 generated in the loop from the
// LCG (seed 3567), entries
// -100000..=100000. The grids are
// deliberately beyond the constraint
// size (30x30) so the compiled
// mirrors run for a few hundred
// milliseconds; at 30x30 the whole
// workload would be over in
// single-digit milliseconds. Each of
// the 53x53 windows per grid inserts
// 144 values into its set. Generation
// is inside the timed region. The
// checksum folds every answer cell in
// row-major order: check = (check *
// 131 + got) % 1000000007. C has no
// sorted set in the standard library,
// so the set is a sorted array: each
// value is binary-searched in and, if
// absent, inserted by shifting the
// tail -- the same
// distinct-values-in-ascending-order
// structure the star arm walks, with
// array insertion in place of tree
// insertion.
#include <stdio.h>
#include <string.h>

static long long grid[64][64];
static long long vals[144];

static long long window_best(long long top,
                             long long left,
                             long long k) {
    long long len = 0;
    for (long long di = 0; di < k; di++) {
        for (long long dj = 0; dj < k; dj++) {
            long long v = grid[top + di][left + dj];
            long long lo = 0, hi = len;
            while (lo < hi) {
                long long mid = (lo + hi) / 2;
                if (vals[mid] < v)
                    lo = mid + 1;
                else
                    hi = mid;
            }
            if (lo < len && vals[lo] == v)
                continue;
            memmove(&vals[lo + 1], &vals[lo],
                    (len - lo) * sizeof(long long));
            vals[lo] = v;
            len++;
        }
    }
    long long best = 0;
    for (long long t = 1; t < len; t++) {
        long long gap = vals[t] - vals[t - 1];
        if (best == 0 || gap < best)
            best = gap;
        if (best == 1)
            break;
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3567;
    long long check = 0;
    for (long long idx = 0; idx < 4; idx++) {
        for (long long i = 0; i < 64; i++)
            for (long long j = 0; j < 64; j++)
                grid[i][j] =
                    next_random(&seed) % 200001
                    - 100000;
        for (long long i = 0; i + 12 <= 64; i++)
            for (long long j = 0; j + 12 <= 64; j++) {
                long long got =
                    window_best(i, j, 12);
                check = (check * 131 + got)
                    % 1000000007;
            }
    }
    printf("4 cases: checksum %lld\n", check);
    return 0;
}
