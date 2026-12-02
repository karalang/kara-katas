// LeetCode #2944: Minimum Number of Coins for Fruits -- C mirror of
// coins.kara (★): from the back, each fruit's price plus the cheapest
// next purchase among `i + 1` to `2i + 1`.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t minimum_coins(const int64_t *prices, int64_t n) {
    int64_t *cost = calloc(n + 2, sizeof(int64_t));
    for (int64_t i = n; i >= 1; i--) {
        int64_t hi = 2 * i + 1 < n + 1 ? 2 * i + 1 : n + 1;
        int64_t next = cost[hi];
        for (int64_t j = i + 1; j < hi; j++)
            if (cost[j] < next) next = cost[j];
        cost[i] = prices[i - 1] + next;
    }
    int64_t answer = cost[1];
    free(cost);
    return answer;
}

static int64_t seed = 2944;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 1000, rounds = 5, n = 1000;
    int64_t *prices = malloc(sizeof(int64_t) * n * count);
    for (int64_t k = 0; k < n * count; k++) prices[k] = 1 + next_random() % 100000;
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + minimum_coins(prices + n * c, n) + round) % 1000000007;
    printf("%lld cases of 1000 fruits, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(prices);
    return 0;
}
