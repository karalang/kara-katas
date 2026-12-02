// LeetCode #1879: Minimum XOR Sum of Two Arrays -- the bench in C: the same
// ★ algorithm and workload as minimum_xor_sum.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 1879;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t minimum_xor_sum(const int64_t *nums1, const int64_t *nums2, int n) {
    int full = 1 << n;
    int64_t *best = malloc(full * sizeof(int64_t));
    for (int mask = 0; mask < full; mask++) best[mask] = INT64_MAX;
    best[0] = 0;
    for (int mask = 1; mask < full; mask++) {
        int i = __builtin_popcount(mask) - 1;
        for (int j = 0; j < n; j++) {
            if (mask & (1 << j)) {
                int64_t sum = best[mask ^ (1 << j)] + (nums1[i] ^ nums2[j]);
                if (sum < best[mask]) best[mask] = sum;
            }
        }
    }
    int64_t answer = best[full - 1];
    free(best);
    return answer;
}

int main(void) {
    static int64_t lefts[50][14], rights[50][14];
    for (int k = 0; k < 50; k++)
        for (int i = 0; i < 14; i++) {
            lefts[k][i] = next_random() % 10000001;
            rights[k][i] = next_random() % 10000001;
        }
    int64_t check = 0;
    for (int64_t call = 0; call < 400; call++) {
        int64_t k = (check * 7 + call) % 50;
        check = (check * 31 + minimum_xor_sum(lefts[k], rights[k], 14)) % 1000000007;
    }
    printf("400 calls: checksum %lld\n", (long long)check);
    return 0;
}
