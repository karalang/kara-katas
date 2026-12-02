// LeetCode #2921: Maximum Profitable Triplets With Increasing Prices II
// -- the bench's C mirror (see triplets.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define TOP 5000

static int64_t seed = 2921;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void raise_(int64_t *tree, int64_t len, int64_t at, int64_t value) {
    for (int64_t i = at; i < len; i += i & -i)
        if (value > tree[i]) tree[i] = value;
}

static int64_t best_upto(const int64_t *tree, int64_t at) {
    int64_t best = 0;
    for (int64_t i = at; i > 0; i -= i & -i)
        if (tree[i] > best) best = tree[i];
    return best;
}

static int64_t max_profit(const int64_t *prices, const int64_t *profits, int64_t n) {
    int64_t *left = malloc(sizeof(int64_t) * (size_t)n);
    int64_t *below = calloc(TOP + 1, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) {
        left[i] = best_upto(below, prices[i] - 1);
        raise_(below, TOP + 1, prices[i], profits[i]);
    }
    int64_t *above = calloc(TOP + 1, sizeof(int64_t));
    int64_t best = -1;
    for (int64_t i = n - 1; i >= 0; i--) {
        int64_t right = best_upto(above, TOP - prices[i]);
        if (left[i] > 0 && right > 0 && left[i] + profits[i] + right > best) best = left[i] + profits[i] + right;
        raise_(above, TOP + 1, TOP + 1 - prices[i], profits[i]);
    }
    free(left);
    free(below);
    free(above);
    return best;
}

int main(void) {
    enum { COUNT = 10, ROUNDS = 8, N = 50000 };
    int64_t *prices = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *profits = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) prices[(int64_t)c * N + i] = 1 + next_random() % 5000;
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            profits[(int64_t)c * N + i] = 1 + (hi * 32768 + next_random()) % 1000000;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + max_profit(prices + (int64_t)c * N, profits + (int64_t)c * N, N) + round) % 1000000007;
    printf("%d cases of %d items, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(prices);
    free(profits);
    return 0;
}
