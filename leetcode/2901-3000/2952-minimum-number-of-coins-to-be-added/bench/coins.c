// LeetCode #2952: Minimum Number of Coins to be Added -- C mirror of
// coins.kara (★): greedy over the coins sorted, a coin of reach + 1
// added whenever the next coin leaves a gap.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 20000, ROUNDS = 10, N = 500 };

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t minimum_added_coins(const int64_t *coins, int64_t n, int64_t target) {
    int64_t *sorted = malloc(n * sizeof *sorted);
    memcpy(sorted, coins, n * sizeof *sorted);
    qsort(sorted, n, sizeof *sorted, cmp);
    int64_t reach = 0, added = 0, i = 0;
    while (reach < target) {
        if (i < n && sorted[i] <= reach + 1) {
            reach += sorted[i];
            i++;
        } else {
            reach += reach + 1;
            added++;
        }
    }
    free(sorted);
    return added;
}

static int64_t seed = 2952;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t *coins = malloc((size_t)COUNT * N * sizeof *coins);
    int64_t *targets = malloc(COUNT * sizeof *targets);
    for (int c = 0; c < COUNT; c++) {
        for (int k = 0; k < N; k++) {
            int64_t a = next_random();
            coins[(size_t)c * N + k] = 1 + (a * 32768 + next_random()) % 100000;
        }
        int64_t a = next_random();
        targets[c] = 1 + (a * 32768 + next_random()) % 1000000000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            check = (check * 31 + minimum_added_coins(coins + (size_t)c * N, N, targets[c]) + round) % 1000000007;
        }
    }
    printf("%d purses of 500 coins, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(coins);
    free(targets);
    return 0;
}
