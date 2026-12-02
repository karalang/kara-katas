// LeetCode #2927: Distribute Candies Among Children III -- the bench's C
// mirror (see candies.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2927;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t distribute_candies(int64_t n, int64_t limit) {
    int64_t ways = 0;
    const int64_t picks[4] = {1, 3, 3, 1};
    for (int64_t k = 0; k < 4; k++) {
        int64_t rest = n - k * (limit + 1);
        if (rest < 0) break;
        int64_t free_ways = (rest + 2) * (rest + 1) / 2;
        if (k % 2 == 0) ways += picks[k] * free_ways;
        else ways -= picks[k] * free_ways;
    }
    return ways;
}

int main(void) {
    enum { COUNT = 200000, ROUNDS = 50 };
    int64_t *ns = malloc(sizeof(int64_t) * COUNT);
    int64_t *limits = malloc(sizeof(int64_t) * COUNT);
    for (int c = 0; c < COUNT; c++) {
        int64_t hi = next_random();
        ns[c] = 1 + (hi * 32768 + next_random()) % 100000000;
        if (c % 2 == 0) {
            hi = next_random();
            limits[c] = 1 + (hi * 32768 + next_random()) % 100000000;
        } else {
            int64_t l = ns[c] / 3 + next_random() % 1000 - 500;
            limits[c] = l > 1 ? l : 1;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + distribute_candies(ns[c], limits[c]) % 1000000007 + round) % 1000000007;
    printf("%d cases, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(ns);
    free(limits);
    return 0;
}
