// LeetCode #2611: Mice and Cheese -- the ★ arm in C, benched: every cheese
// to the second mouse, the k largest gains (by qsort) moved to the first,
// and the same workload as cheese.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int ascending(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t mice_and_cheese(const int64_t *reward1, const int64_t *reward2, int64_t n, int64_t k) {
    int64_t *gains = malloc(n * sizeof(int64_t));
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) {
        total += reward2[i];
        gains[i] = reward1[i] - reward2[i];
    }
    qsort(gains, n, sizeof(int64_t), ascending);
    for (int64_t j = 0; j < k; j++) total += gains[n - 1 - j];
    free(gains);
    return total;
}

static int64_t seed = 2611;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t n = 100000;
    int64_t *reward1 = malloc(n * sizeof(int64_t));
    int64_t *reward2 = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) reward1[i] = next_random() % 1000 + 1;
    for (int64_t i = 0; i < n; i++) reward2[i] = next_random() % 1000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 100; pass++) {
        for (int r = 0; r < 10; r++) {
            int64_t hi = next_random();
            int64_t i = (hi * 32768 + next_random()) % n;
            reward1[i] = next_random() % 1000 + 1;
            reward2[i] = next_random() % 1000 + 1;
        }
        int64_t hi = next_random();
        int64_t k = (hi * 32768 + next_random()) % (n + 1);
        check = (check * 31 + mice_and_cheese(reward1, reward2, n, k) + pass) % 1000000007;
    }
    printf("100 passes over 100000 cheeses: checksum %lld\n", (long long)check);
    free(reward1);
    free(reward2);
    return 0;
}
