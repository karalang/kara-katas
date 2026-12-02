// LeetCode #3152 -- the ★ arm in C: the adjacent pairs that share a
// parity counted by prefix, and a query asks whether the count over its
// pairs is 0.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define Q 100000

static void is_array_special(const int64_t *nums, int n, int64_t queries[][2], int q, unsigned char *out) {
    int64_t *bad = malloc(sizeof(int64_t) * n);
    bad[0] = 0;
    for (int i = 1; i < n; i++) bad[i] = bad[i - 1] + (nums[i] % 2 == nums[i - 1] % 2 ? 1 : 0);
    for (int k = 0; k < q; k++) out[k] = bad[queries[k][1]] == bad[queries[k][0]];
    free(bad);
}

static int64_t seed = 3152;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t draw(int64_t top) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % top;
}

int main(void) {
    static int64_t nums[4][N];
    static int64_t queries[4][Q][2];
    static unsigned char out[Q];
    static const int64_t breaks[4] = {10, 100, 1000, 10000};
    for (int c = 0; c < 4; c++) {
        for (int i = 0; i < N; i++) {
            int64_t v = 1 + draw(100000);
            if (i > 0 && ((v % 2 != nums[c][i - 1] % 2) != (draw(breaks[c]) != 0))) v = v > 1 ? v - 1 : 2;
            nums[c][i] = v;
        }
        for (int k = 0; k < Q; k++) {
            int64_t from = draw(100000);
            int64_t to = from + draw(1000);
            queries[c][k][0] = from;
            queries[c][k][1] = to < 99999 ? to : 99999;
        }
    }
    int64_t special = 0, check = 0;
    for (int r = 0; r < 25; r++)
        for (int c = 0; c < 4; c++) {
            is_array_special(nums[c], N, queries[c], Q, out);
            for (int k = 0; k < Q; k++)
                if (out[k]) {
                    special++;
                    check = (check * 31 + k) % 1000000007;
                }
        }
    printf("4 arrays of 100000 values with 100000 queries, 25 rounds: %lld special, checksum %lld\n", (long long)special, (long long)check);
    return 0;
}
