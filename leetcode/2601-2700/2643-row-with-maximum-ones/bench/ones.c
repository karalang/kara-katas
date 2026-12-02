// LeetCode #2643: Row With Maximum Ones -- the ★ arm in C, benched: each
// row's ones counted by summing it, a row kept only when its count is
// strictly larger (the grid one array), and the same workload as
// ones.kara.

#include <stdint.h>
#include <stdio.h>

#define N 300

static int64_t seed = 2643;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t mat[N * N];

static void row_and_maximum_ones(int64_t *answer) {
    int64_t best_row = 0, best = -1;
    for (int64_t i = 0; i < N; i++) {
        int64_t ones = 0;
        for (int j = 0; j < N; j++) ones += mat[i * N + j];
        if (ones > best) {
            best_row = i;
            best = ones;
        }
    }
    answer[0] = best_row;
    answer[1] = best;
}

int main(void) {
    for (int i = 0; i < N * N; i++) mat[i] = next_random() % 2;
    int64_t check = 0, a[2];
    for (int64_t pass = 0; pass < 15000; pass++) {
        for (int k = 0; k < 100; k++) {
            int64_t i = next_random() % N;
            int64_t j = next_random() % N;
            mat[i * N + j] = 1 - mat[i * N + j];
        }
        row_and_maximum_ones(a);
        check = (check * 1009 + a[0] * 401 + a[1] + pass) % 1000000007;
    }
    printf("15000 passes over a 300 by 300 grid: checksum %lld\n", (long long)check);
    return 0;
}
