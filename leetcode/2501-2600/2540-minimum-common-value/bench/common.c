// LeetCode #2540 bench, C: the ★ arm (two pointers, the smaller value
// passed) over 40 pairs of sorted arrays of 100001 values, 10 passes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100001
#define CASES 40

static int64_t seed = 2540;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int cmp64(const void *x, const void *y) {
    int64_t a = *(const int64_t *)x, b = *(const int64_t *)y;
    return (a > b) - (a < b);
}

static int64_t get_common(const int64_t *a, int64_t n, const int64_t *b, int64_t m) {
    int64_t i = 0, j = 0;
    while (i < n && j < m) {
        if (a[i] == b[j]) return a[i];
        if (a[i] < b[j]) {
            i++;
        } else {
            j++;
        }
    }
    return -1;
}

int main(void) {
    static int64_t as[CASES][N], bs[CASES][N];
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < N - 1; i++) {
            as[c][i] = wide_random() % 500000000 * 2 + 2;
            bs[c][i] = wide_random() % 500000000 * 2 + 1;
        }
        int64_t shared = wide_random() % 1000000000 + 1;
        as[c][N - 1] = shared;
        bs[c][N - 1] = shared;
        qsort(as[c], N, sizeof(int64_t), cmp64);
        qsort(bs[c], N, sizeof(int64_t), cmp64);
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % CASES;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t c = (start + i) % CASES;
            check = (check * 131 + get_common(as[c], N, bs[c], N) + pass) % 1000000007;
        }
    }
    printf("10 passes over 40 pairs of 100001 values: checksum %lld\n", (long long)check);
    return 0;
}
