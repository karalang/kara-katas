// LeetCode #3159 -- the ★ arm in C: the indices that hold x listed once,
// in order, and the q-th occurrence read as entry q - 1, or -1 when the
// list is shorter.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define Q 100000

static void occurrences_of_element(const int64_t *nums, int n, const int64_t *queries, int q, int64_t x, int64_t *out) {
    int64_t *at = malloc(sizeof(int64_t) * n);
    int64_t len = 0;
    for (int i = 0; i < n; i++)
        if (nums[i] == x) at[len++] = i;
    for (int k = 0; k < q; k++) out[k] = queries[k] <= len ? at[queries[k] - 1] : -1;
    free(at);
}

static int64_t seed = 3159;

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
    static int64_t nums[4][N], queries[4][Q], out[Q];
    static const int64_t tops[4] = {2, 10, 100, 10000};
    static const int64_t reaches[4] = {100000, 11000, 1100, 100};
    for (int c = 0; c < 4; c++) {
        for (int i = 0; i < N; i++) nums[c][i] = 1 + draw(tops[c]);
        for (int k = 0; k < Q; k++) queries[c][k] = 1 + draw(reaches[c]);
    }
    int64_t found = 0, check = 0;
    for (int r = 0; r < 60; r++) {
        for (int c = 0; c < 4; c++) {
            occurrences_of_element(nums[c], N, queries[c], Q, 1, out);
            for (int k = 0; k < Q; k++) {
                if (out[k] >= 0) found++;
                check = (check * 31 + out[k] + 1) % 1000000007;
            }
        }
    }
    printf("4 arrays of 100000 values with 100000 queries, 60 rounds: %lld found, checksum %lld\n", (long long)found, (long long)check);
    return 0;
}
