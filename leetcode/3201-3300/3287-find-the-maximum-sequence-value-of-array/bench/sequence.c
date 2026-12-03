// LeetCode #3287 -- the bench, in C, the same as sequence.kara:
// before[i][j][v], some j of the first i values OR to v; after[i][j][v],
// some j of the values from i on do; the answer is the largest v xor w
// over every split i. Each table is one flat allocation, a split's
// layer copied from its neighbour with memcpy, as the others clone it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t max_value(const int64_t *nums, int n, int k) {
    size_t layer = (size_t)(k + 1) * 128;
    unsigned char *before = calloc((size_t)(n + 1) * layer, 1);
    unsigned char *after = calloc((size_t)(n + 1) * layer, 1);
#define B(i, j, v) before[(size_t)(i) * layer + (size_t)(j) * 128 + (v)]
#define A(i, j, v) after[(size_t)(i) * layer + (size_t)(j) * 128 + (v)]
    B(0, 0, 0) = 1;
    for (int i = 0; i < n; i++) {
        memcpy(&B(i + 1, 0, 0), &B(i, 0, 0), layer);
        for (int j = 0; j < k; j++)
            for (int v = 0; v < 128; v++)
                if (B(i, j, v)) B(i + 1, j + 1, v | nums[i]) = 1;
    }
    A(n, 0, 0) = 1;
    for (int i = n - 1; i >= 0; i--) {
        memcpy(&A(i, 0, 0), &A(i + 1, 0, 0), layer);
        for (int j = 0; j < k; j++)
            for (int v = 0; v < 128; v++)
                if (A(i + 1, j, v)) A(i, j + 1, v | nums[i]) = 1;
    }
    int64_t best = 0;
    for (int i = k; i <= n - k; i++)
        for (int v = 0; v < 128; v++)
            if (B(i, k, v))
                for (int w = 0; w < 128; w++)
                    if (A(i, k, w) && (v ^ w) > best) best = v ^ w;
    free(before);
    free(after);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 6 arrays of 400 values below 2^7, the constraints' most, all drawn
    // before any is answered; asked with k = 200, 175, 150, 125, 100 and
    // 75
    int64_t seed = 3287;
    static int64_t arrays[6][400];
    for (int a = 0; a < 6; a++)
        for (int i = 0; i < 400; i++) arrays[a][i] = next_random(&seed) % 128;
    static const int ks[6] = {200, 175, 150, 125, 100, 75};
    int64_t total = 0, check = 0;
    for (int a = 0; a < 6; a++) {
        int64_t value = max_value(arrays[a], 400, ks[a]);
        total += value;
        check = (check * 31 + value) % 1000000007;
    }
    printf("6 arrays of 400 values: value sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
