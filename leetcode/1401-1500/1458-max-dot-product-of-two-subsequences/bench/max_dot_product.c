// LeetCode #1458 bench in C: the ★ arm (the table of the best dot product
// over each pair of prefixes, filled row by row) on the same 200 pairs of
// 500 values.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 500

static int max_dot_product(const int *nums1, int n, const int *nums2, int m) {
    int *best = malloc(sizeof(int) * (n + 1) * (m + 1));
    for (int k = 0; k < (n + 1) * (m + 1); k++) best[k] = INT32_MIN;
#define AT(i, j) best[(i) * (m + 1) + (j)]
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            int pair = nums1[i - 1] * nums2[j - 1];
            int diag = AT(i - 1, j - 1);
            int with = pair + (diag > 0 ? diag : 0);
            if (AT(i - 1, j) > with) with = AT(i - 1, j);
            if (AT(i, j - 1) > with) with = AT(i, j - 1);
            AT(i, j) = with;
        }
    }
    int out = AT(n, m);
#undef AT
    free(best);
    return out;
}

static int64_t seed = 1458;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int as[200][N], bs[200][N];
    for (int p = 0; p < 200; p++) {
        for (int k = 0; k < N; k++) as[p][k] = (int)(next_random() % 2001 - 1000);
        for (int k = 0; k < N; k++) bs[p][k] = (int)(next_random() % 2001 - 1000);
    }
    int64_t check = 0;
    int a[N];
    for (int p = 0; p < 200; p++) {
        memcpy(a, as[p], sizeof a);
        a[check % N] = (int)(check % 2001 - 1000);
        int64_t best = max_dot_product(a, N, bs[p], N);
        check = (check * 31 + best + 1000000000) % 1000000007;
    }
    printf("200 pairs of 500 values: checksum %lld\n", (long long)check);
    return 0;
}
