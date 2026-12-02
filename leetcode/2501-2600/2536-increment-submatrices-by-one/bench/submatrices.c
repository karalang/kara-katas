// LeetCode #2536 bench, C: the ★ arm (a difference matrix, then its
// prefix sums) over 20 cases of n = 500 and 10000 queries, 30 passes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 500
#define Q 10000
#define CASES 20

static int64_t seed = 2536;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

// mat is n x n, diff (n + 1) x (n + 1), both row-major
static void range_add_queries(int64_t n, const int64_t (*queries)[4], int64_t q, int64_t *diff, int64_t *mat) {
    int64_t w = n + 1;
    for (int64_t i = 0; i < w * w; i++) diff[i] = 0;
    for (int64_t k = 0; k < q; k++) {
        int64_t r1 = queries[k][0], c1 = queries[k][1], r2 = queries[k][2], c2 = queries[k][3];
        diff[r1 * w + c1] += 1;
        diff[r1 * w + c2 + 1] -= 1;
        diff[(r2 + 1) * w + c1] -= 1;
        diff[(r2 + 1) * w + c2 + 1] += 1;
    }
    for (int64_t i = 0; i < n; i++) {
        for (int64_t j = 0; j < n; j++) {
            int64_t above = i > 0 ? mat[(i - 1) * n + j] : 0;
            int64_t left = j > 0 ? mat[i * n + j - 1] : 0;
            int64_t corner = i > 0 && j > 0 ? mat[(i - 1) * n + j - 1] : 0;
            mat[i * n + j] = diff[i * w + j] + above + left - corner;
        }
    }
}

int main(void) {
    static int64_t cases[CASES][Q][4];
    for (int c = 0; c < CASES; c++) {
        for (int k = 0; k < Q; k++) {
            int64_t a = next_random() % N, b = next_random() % N, x = next_random() % N, y = next_random() % N;
            cases[c][k][0] = min64(a, b);
            cases[c][k][1] = min64(x, y);
            cases[c][k][2] = max64(a, b);
            cases[c][k][3] = max64(x, y);
        }
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 30; pass++) {
        int64_t start = check % CASES;
        for (int64_t k = 0; k < CASES; k++) {
            // a fresh matrix per call, as the other languages allocate one
            int64_t *diff = malloc(sizeof(int64_t) * (N + 1) * (N + 1));
            int64_t *mat = malloc(sizeof(int64_t) * N * N);
            range_add_queries(N, (const int64_t (*)[4])cases[(start + k) % CASES], Q, diff, mat);
            int64_t sum = 0;
            for (int64_t i = 0; i < N * N; i++) sum = (sum * 31 + mat[i]) % 1000000007;
            check = (check * 131 + sum + pass) % 1000000007;
            free(diff);
            free(mat);
        }
    }
    printf("30 passes over 20 cases of n = 500 and 10000 queries: checksum %lld\n", (long long)check);
    return 0;
}
