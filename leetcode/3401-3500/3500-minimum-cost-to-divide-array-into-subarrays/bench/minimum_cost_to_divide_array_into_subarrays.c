// LeetCode #3500 bench -- C: the star arm
// (regrouped DP as a monotone convex hull trick,
// O(n) per case) on 2000 random cases of length
// 1000 (the constraint maximum) with k, nums and
// cost values in 1..=1000 from the LCG (seed
// 3500; k drawn first, then nums, then cost).
// Generation is inside the timed region. The
// checksum folds in each answer.
#include <stdio.h>

#define N 1000

static long long nums[N];
static long long cost[N];
static long long pref[N + 1];
static long long suffix[N + 1];
static long long hull_m[N];
static long long hull_b[N];

static long long eval_line(int idx, long long x) {
    return hull_m[idx] * x + hull_b[idx];
}

static int redundant(long long m1, long long b1, long long m2,
                     long long b2, long long m3, long long b3) {
    return (__int128)(b2 - b1) * (m2 - m3)
        >= (__int128)(b3 - b2) * (m1 - m2);
}

static long long minimum_cost(long long k) {
    pref[0] = 0;
    for (int i = 0; i < N; i++)
        pref[i + 1] = pref[i] + nums[i];
    suffix[N] = 0;
    for (int i = N - 1; i >= 0; i--)
        suffix[i] = suffix[i + 1] + cost[i];
    int head = 0, tail = 0; /* hull is [head, tail) */
    long long dp = 0;
    for (int j = 1; j <= N; j++) {
        int i = j - 1;
        long long m = suffix[i];
        long long b = dp + (k - pref[i]) * suffix[i];
        while (tail - head >= 2
               && redundant(hull_m[tail - 2], hull_b[tail - 2],
                            hull_m[tail - 1], hull_b[tail - 1],
                            m, b))
            tail--;
        hull_m[tail] = m;
        hull_b[tail] = b;
        tail++;
        while (tail - head >= 2
               && eval_line(head, pref[j])
                   >= eval_line(head + 1, pref[j]))
            head++;
        dp = eval_line(head, pref[j]);
    }
    return dp;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3500;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        long long k = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < N; i++)
            nums[i] = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < N; i++)
            cost[i] = 1 + next_random(&seed) % 1000;
        check = (check * 131 + minimum_cost(k)) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}
