// LeetCode #3502 bench -- C: the star arm (one
// pass carrying the running minimum into the
// answer array) on 20000 random cost arrays of
// length 100 (the constraint maximum) with
// values in 1..=100 from the LCG (seed 3502).
// Generation is inside the timed region. The
// checksum folds in every answer element.
#include <stdio.h>

#define N 100

static long long cost[N];
static long long ans[N];

static void min_cost(void) {
    long long best = cost[0];
    for (int i = 0; i < N; i++) {
        if (cost[i] < best)
            best = cost[i];
        ans[i] = best;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3502;
    long long check = 0;
    for (int c = 0; c < 20000; c++) {
        for (int i = 0; i < N; i++)
            cost[i] = 1 + next_random(&seed) % 100;
        min_cost();
        for (int i = 0; i < N; i++)
            check = (check * 131 + ans[i]) % 1000000007;
    }
    printf("20000 random cases: checksum %lld\n", check);
    return 0;
}
