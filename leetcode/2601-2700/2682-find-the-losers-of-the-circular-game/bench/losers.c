// LeetCode #2682: Find the Losers of the Circular Game -- benchmark. The
// ★ arm's game: the ball followed round the circle, each friend who gets
// it marked, until it reaches one already marked. The same workload as
// losers.kara; each game allocates its marks and its list of losers.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t *circular_game_losers(int64_t n, int64_t k, int64_t *count) {
    bool *got = calloc(n, sizeof(bool));
    int64_t at = 0, turn = 1;
    while (!got[at]) {
        got[at] = true;
        at = (at + turn * k) % n;
        turn++;
    }
    int64_t *losers = malloc(sizeof(int64_t) * n);
    int64_t c = 0;
    for (int64_t f = 0; f < n; f++) {
        if (!got[f]) {
            losers[c++] = f + 1;
        }
    }
    free(got);
    *count = c;
    return losers;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 2682;
    int64_t check = 0;
    for (int64_t n = 1; n <= 3000; n++) {
        for (int j = 0; j < 30; j++) {
            int64_t k = next_random(&seed) % n + 1;
            int64_t count;
            int64_t *losers = circular_game_losers(n, k, &count);
            int64_t sum = 0;
            for (int64_t i = 0; i < count; i++) {
                sum += losers[i];
            }
            free(losers);
            check = (check * 1009 + count * 7 + sum) % 1000000007;
        }
    }
    printf("90000 games of up to 3000 friends: checksum %lld\n", (long long)check);
    return 0;
}
