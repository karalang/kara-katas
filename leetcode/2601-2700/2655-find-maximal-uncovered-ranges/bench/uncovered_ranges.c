/* LeetCode #2655 bench -- C: the star arm (qsort the
 * ranges, sweep once keeping the rightmost covered
 * cell) on 24 random cases from the LCG at seed 2655,
 * each with n = 1000000 and 100000 ranges whose left end
 * is drawn over the whole line and whose length is
 * 0..999, clamped at n - 1; each case folds n, the
 * range count, the answer's length and every answer
 * endpoint into the checksum. The answer blocks are
 * folded as the sweep emits them, so no answer array is
 * materialised; the count is folded first via a first
 * counting pass over the sorted ranges. */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 1000000
#define M 100000

static int ranges[M][2];

static int cmp_range(const void *a, const void *b) {
    const int *x = a, *y = b;
    if (x[0] != y[0]) return x[0] < y[0] ? -1 : 1;
    if (x[1] != y[1]) return x[1] < y[1] ? -1 : 1;
    return 0;
}

static int64_t seed = 2655;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t fold(int64_t check, int64_t got) {
    return (check * 131 + got) % 1000000007;
}

int main(void) {
    int64_t check = 0;
    for (int t = 0; t < 24; t++) {
        for (int i = 0; i < M; i++) {
            int l = (int)(next_random() % N);
            int r = l + (int)(next_random() % 1000);
            if (r > N - 1) r = N - 1;
            ranges[i][0] = l;
            ranges[i][1] = r;
        }
        qsort(ranges, M, sizeof ranges[0], cmp_range);
        int count = 0;
        int last = -1;
        for (int i = 0; i < M; i++) {
            if (last + 1 < ranges[i][0]) count++;
            if (ranges[i][1] > last) last = ranges[i][1];
        }
        if (last + 1 < N) count++;
        check = fold(fold(fold(check, N), M), count);
        last = -1;
        for (int i = 0; i < M; i++) {
            if (last + 1 < ranges[i][0]) {
                check = fold(fold(check, last + 1), ranges[i][0] - 1);
            }
            if (ranges[i][1] > last) last = ranges[i][1];
        }
        if (last + 1 < N) {
            check = fold(fold(check, last + 1), N - 1);
        }
    }
    printf("24 random cases: checksum %lld\n", (long long)check);
    return 0;
}
