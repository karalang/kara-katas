// LeetCode #3429 bench -- C: the star arm (DP
// over equidistant pairs, 6 ordered colour-pair
// states) on 50 cost tables from the LCG, each
// n = 10000 houses by 3 colours with costs in
// 0..100000, inside the constraint box
// (n <= 10^5). The table is one flat array,
// cost[i * 3 + j], where the Kara arm's signature
// is a Vec of row Vecs. The checksum folds in each
// answer. Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long min_cost(long long n, const long long *cost) {
    static const int left[6] = {0, 0, 1, 1, 2, 2};
    static const int right[6] = {1, 2, 0, 2, 0, 1};
    long long m = n / 2;
    long long dp[6];
    for (int s = 0; s < 6; s++) {
        dp[s] = cost[left[s]] + cost[(n - 1) * 3 + right[s]];
    }
    for (long long i = 1; i < m; i++) {
        long long next[6];
        for (int q = 0; q < 6; q++) {
            long long best = 0;
            int have_best = 0;
            for (int p = 0; p < 6; p++) {
                if (left[p] != left[q] && right[p] != right[q]) {
                    if (!have_best || dp[p] < best) {
                        best = dp[p];
                    }
                    have_best = 1;
                }
            }
            next[q] = best + cost[i * 3 + left[q]]
                + cost[(n - 1 - i) * 3 + right[q]];
        }
        for (int s = 0; s < 6; s++) {
            dp[s] = next[s];
        }
    }
    long long ans = dp[0];
    for (int s = 1; s < 6; s++) {
        if (dp[s] < ans) {
            ans = dp[s];
        }
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3429;
    long long check = 0;
    long long *cost = malloc(10000 * 3 * sizeof(long long));
    for (int q = 0; q < 50; q++) {
        for (int i = 0; i < 10000 * 3; i++) {
            cost[i] = next_random(&seed) % 100001;
        }
        long long got = min_cost(10000, cost);
        check = (check * 131 + got) % 1000000007;
    }
    free(cost);
    printf("50 queries: checksum %lld\n", check);
    return 0;
}
