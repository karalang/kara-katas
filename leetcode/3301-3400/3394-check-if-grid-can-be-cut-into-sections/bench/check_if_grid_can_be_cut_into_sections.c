// LeetCode #3394 bench -- C: the star arm (sort the
// intervals projected onto each axis, sweep for two gaps)
// on 6000 random domino tilings of a 30 x 30 grid from the
// LCG: cells are scanned in order and each empty cell takes
// a domino in a random direction when it fits, the other
// direction when it does not, or a unit square when neither
// does. Most tilings block every pair of cuts, so both axes
// are sorted and swept in full. The checksum folds in each
// answer.
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long lo, hi;
} Interval;

static int cmp_interval(const void *a, const void *b) {
    const Interval *x = a, *y = b;
    if (x->lo != y->lo) return x->lo < y->lo ? -1 : 1;
    if (x->hi != y->hi) return x->hi < y->hi ? -1 : 1;
    return 0;
}

static int can_cut(long long rects[][4], long long m, int lo, int hi) {
    Interval intervals[900];
    for (long long i = 0; i < m; i++) {
        intervals[i].lo = rects[i][lo];
        intervals[i].hi = rects[i][hi];
    }
    qsort(intervals, (size_t)m, sizeof(Interval), cmp_interval);
    if (m == 0) return 0;
    long long furthest = intervals[0].hi;
    long long cuts = 0;
    for (long long i = 1; i < m; i++) {
        if (intervals[i].lo >= furthest) {
            cuts++;
            if (cuts >= 2) return 1;
        }
        if (intervals[i].hi > furthest) furthest = intervals[i].hi;
    }
    return 0;
}

static int check_valid_cuts(long long n, long long rects[][4], long long m) {
    (void)n;
    return can_cut(rects, m, 0, 2) || can_cut(rects, m, 1, 3);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long random_tiling(long long *seed, long long rects[][4]) {
    long long g = 30;
    unsigned char occupied[900] = {0};
    long long m = 0;
    for (long long y = 0; y < g; y++) {
        for (long long x = 0; x < g; x++) {
            if (occupied[y * g + x]) continue;
            int horizontal = next_random(seed) % 2 == 0;
            if (horizontal && x + 1 < g && !occupied[y * g + x + 1]) {
                occupied[y * g + x] = 1;
                occupied[y * g + x + 1] = 1;
                rects[m][0] = x; rects[m][1] = y;
                rects[m][2] = x + 2; rects[m][3] = y + 1; m++;
            } else if (!horizontal && y + 1 < g
                       && !occupied[(y + 1) * g + x]) {
                occupied[y * g + x] = 1;
                occupied[(y + 1) * g + x] = 1;
                rects[m][0] = x; rects[m][1] = y;
                rects[m][2] = x + 1; rects[m][3] = y + 2; m++;
            } else if (x + 1 < g && !occupied[y * g + x + 1]) {
                occupied[y * g + x] = 1;
                occupied[y * g + x + 1] = 1;
                rects[m][0] = x; rects[m][1] = y;
                rects[m][2] = x + 2; rects[m][3] = y + 1; m++;
            } else if (y + 1 < g && !occupied[(y + 1) * g + x]) {
                occupied[y * g + x] = 1;
                occupied[(y + 1) * g + x] = 1;
                rects[m][0] = x; rects[m][1] = y;
                rects[m][2] = x + 1; rects[m][3] = y + 2; m++;
            } else {
                occupied[y * g + x] = 1;
                rects[m][0] = x; rects[m][1] = y;
                rects[m][2] = x + 1; rects[m][3] = y + 1; m++;
            }
        }
    }
    return m;
}

int main(void) {
    long long seed = 3394;
    long long check = 0;
    static long long rects[900][4];
    for (int c = 0; c < 6000; c++) {
        long long m = random_tiling(&seed, rects);
        check = (check * 131 + check_valid_cuts(30, rects, m)) % 1000000007;
    }
    printf("6000 random cases: checksum %lld\n", check);
    return 0;
}
