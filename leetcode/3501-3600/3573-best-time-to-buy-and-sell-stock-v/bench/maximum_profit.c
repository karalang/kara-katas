// LeetCode #3573 bench -- C: the star arm
// (rolling dynamic programming over
// neutral/long/short rows indexed by
// completed transactions, each day's rows
// computed from the previous day's only)
// on 40 cases of n = 1000 prices with k =
// 250, generated in the loop from the LCG
// (seed 3573, continuing across cases):
// each price combines two draws as (hi *
// 32768 + lo) % 1000000000 + 1.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check *
// 131 + got % 1000000007) % 1000000007,
// reducing got first because a profit can
// exceed the modulus. Rows are heap
// arrays swapped by pointer.

#include <stdio.h>
#include <stdlib.h>

static const long long NEG =
    -1000000000000000000LL;

static long long ll_max(long long a,
        long long b) {
    return a > b ? a : b;
}

static long long maximum_profit(
        const long long *prices, long long n,
        long long k) {
    long long *neutral =
        malloc((k + 1) * sizeof(long long));
    long long *long_pos =
        malloc((k + 1) * sizeof(long long));
    long long *short_pos =
        malloc((k + 1) * sizeof(long long));
    long long *next_neutral =
        malloc((k + 1) * sizeof(long long));
    long long *next_long =
        malloc((k + 1) * sizeof(long long));
    long long *next_short =
        malloc((k + 1) * sizeof(long long));
    for (long long t = 0; t <= k; t++) {
        neutral[t] = NEG;
        long_pos[t] = NEG;
        short_pos[t] = NEG;
    }
    neutral[0] = 0;
    for (long long day = 0; day < n; day++) {
        long long p = prices[day];
        for (long long t = 0; t <= k; t++) {
            long long best = neutral[t];
            if (t > 0) {
                best = ll_max(best,
                    long_pos[t - 1] + p);
                best = ll_max(best,
                    short_pos[t - 1] - p);
            }
            next_neutral[t] = best;
            if (t < k) {
                next_long[t] = ll_max(long_pos[t],
                    neutral[t] - p);
                next_short[t] = ll_max(short_pos[t],
                    neutral[t] + p);
            } else {
                next_long[t] = NEG;
                next_short[t] = NEG;
            }
        }
        long long *tmp;
        tmp = neutral;
        neutral = next_neutral;
        next_neutral = tmp;
        tmp = long_pos;
        long_pos = next_long;
        next_long = tmp;
        tmp = short_pos;
        short_pos = next_short;
        next_short = tmp;
    }
    long long ans = 0;
    for (long long t = 0; t <= k; t++) {
        ans = ll_max(ans, neutral[t]);
    }
    free(neutral);
    free(long_pos);
    free(short_pos);
    free(next_neutral);
    free(next_long);
    free(next_short);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3573;
    long long check = 0;
    long long *prices =
        malloc(1000 * sizeof(long long));
    for (int c = 0; c < 40; c++) {
        for (int i = 0; i < 1000; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            prices[i] = (hi * 32768 + lo)
                % 1000000000LL + 1;
        }
        long long got =
            maximum_profit(prices, 1000, 250);
        check = (check * 131
            + got % 1000000007LL) % 1000000007LL;
    }
    free(prices);
    printf("40 cases: checksum %lld\n", check);
    return 0;
}
