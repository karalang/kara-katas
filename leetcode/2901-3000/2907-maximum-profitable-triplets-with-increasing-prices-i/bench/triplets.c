// LeetCode #2907: Maximum Profitable Triplets With Increasing Prices I --
// the bench's C mirror (see triplets.kara).
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 2907;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t max_profit(const int64_t *prices, const int64_t *profits, int64_t n) {
    int64_t best = -1;
    for (int64_t j = 1; j < n - 1; j++) {
        int64_t left = 0, right = 0;
        for (int64_t i = 0; i < j; i++)
            if (prices[i] < prices[j] && profits[i] > left) left = profits[i];
        for (int64_t k = j + 1; k < n; k++)
            if (prices[k] > prices[j] && profits[k] > right) right = profits[k];
        if (left > 0 && right > 0 && left + profits[j] + right > best) best = left + profits[j] + right;
    }
    return best;
}

int main(void) {
    enum { COUNT = 16, ROUNDS = 2, N = 2000 };
    static int64_t prices[COUNT][N], profits[COUNT][N];
    for (int c = 0; c < COUNT; c++) {
        int64_t top = 1 + next_random() % 1000000;
        for (int i = 0; i < N; i++) {
            int64_t a = next_random();
            prices[c][i] = 1 + (a * 32768 + next_random()) % top;
        }
        for (int i = 0; i < N; i++) {
            int64_t a = next_random();
            profits[c][i] = 1 + (a * 32768 + next_random()) % 1000000;
        }
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t best = max_profit(prices[c], profits[c], N);
            total += best;
            check = (check * 31 + best + 1 + round) % 1000000007;
        }
    printf("%d cases of %d, %d rounds: profits total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    return 0;
}
