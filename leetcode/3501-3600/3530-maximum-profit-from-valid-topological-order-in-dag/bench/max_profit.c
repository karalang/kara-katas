// LeetCode #3530 bench -- C: the star arm
// (forward bitmask DP over subsets) on 20
// cases of n = 20 nodes, scores in
// 1..=100000 and an edge i -> j for i < j
// whenever the LCG draw (seed 3530) is
// 0 mod 16, so about a dozen edges per
// case and tens of thousands of reachable
// order ideals in each 2^20 table.
// Generation is inside the timed region.
// The checksum folds in each case's
// answer. The DP table is one static
// array reused across cases, refilled
// with the -1 sentinel each time.
#include <stdio.h>

#define N 20
#define SIZE (1 << N)
#define MAX_EDGES (N * (N - 1) / 2)

static long long dp[SIZE];
static long long score[N];
static int edges[MAX_EDGES][2];
static int edge_count;

static long long max_profit(void) {
    long long pre[N];
    for (int v = 0; v < N; v++)
        pre[v] = 0;
    for (int e = 0; e < edge_count; e++)
        pre[edges[e][1]] |= 1LL << edges[e][0];
    for (int mask = 0; mask < SIZE; mask++)
        dp[mask] = -1;
    dp[0] = 0;
    for (int mask = 0; mask < SIZE; mask++) {
        long long cur = dp[mask];
        if (cur < 0)
            continue;
        long long pos =
            __builtin_popcount((unsigned)mask) + 1;
        for (int v = 0; v < N; v++) {
            long long bit = 1LL << v;
            if ((mask & bit) == 0
                && (pre[v] & mask) == pre[v]) {
                int next = mask | (int)bit;
                long long cand =
                    cur + score[v] * pos;
                if (cand > dp[next])
                    dp[next] = cand;
            }
        }
    }
    return dp[SIZE - 1];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold_check(long long check,
                            long long got) {
    return (check * 131 + got % 1000000007)
           % 1000000007;
}

int main(void) {
    long long seed = 3530;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < N; i++)
            score[i] =
                1 + next_random(&seed) % 100000;
        edge_count = 0;
        for (int i = 0; i < N; i++)
            for (int j = i + 1; j < N; j++)
                if (next_random(&seed) % 16 == 0) {
                    edges[edge_count][0] = i;
                    edges[edge_count][1] = j;
                    edge_count++;
                }
        check = fold_check(check, max_profit());
    }
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
