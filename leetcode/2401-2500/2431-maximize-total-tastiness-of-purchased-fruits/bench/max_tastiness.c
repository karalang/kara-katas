/* LeetCode #2431 bench -- C: the star arm (in-place
   budget-by-coupons knapsack) on 100 random cases from the
   LCG: 40 fruits each, price and tastiness 1..30, budget 150,
   5 coupons. The arrays live in fixed stack buffers where the
   others allocate vectors per case. */
#include <stdio.h>
#include <string.h>

static long long max_tastiness(const long long *price, const long long *tastiness,
                               long long n, long long max_amount, long long max_coupons) {
    long long width = max_coupons + 1;
    long long dp[151 * 6];
    memset(dp, 0, sizeof(dp));
    for (long long i = 0; i < n; i++) {
        long long p = price[i];
        long long half = p / 2;
        long long t = tastiness[i];
        for (long long a = max_amount; a >= half; a--) {
            for (long long c = max_coupons; c >= 0; c--) {
                long long best = dp[a * width + c];
                if (a >= p && t + dp[(a - p) * width + c] > best) {
                    best = t + dp[(a - p) * width + c];
                }
                if (c > 0 && t + dp[(a - half) * width + c - 1] > best) {
                    best = t + dp[(a - half) * width + c - 1];
                }
                dp[a * width + c] = best;
            }
        }
    }
    return dp[max_amount * width + max_coupons];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2431;
    long long check = 0;
    for (int cs = 0; cs < 100; cs++) {
        long long price[40];
        long long tastiness[40];
        for (int i = 0; i < 40; i++) {
            price[i] = 1 + next_random(&seed) % 30;
            tastiness[i] = 1 + next_random(&seed) % 30;
        }
        long long got = max_tastiness(price, tastiness, 40, 150, 5);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}
