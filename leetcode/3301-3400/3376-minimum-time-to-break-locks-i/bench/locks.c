// LeetCode #3376 -- the bench in C, the ★ arm: breaking a lock of strength
// s with factor x takes ceil(s / x) minutes, and the factor after j locks
// is 1 + j k; a table over the subsets of locks broken, each holding the
// least time to break them, malloced and freed each call.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t find_minimum_time(const int64_t *strength, int64_t n, int64_t k) {
    int64_t full = (int64_t)1 << n;
    int64_t *best = malloc(full * sizeof(int64_t));
    for (int64_t m = 0; m < full; m++) best[m] = INT64_MAX;
    best[0] = 0;
    for (int64_t mask = 0; mask < full; mask++) {
        if (best[mask] == INT64_MAX) continue;
        int64_t x = 1 + __builtin_popcountll((unsigned long long)mask) * k;
        for (int64_t i = 0; i < n; i++) {
            if ((mask & ((int64_t)1 << i)) == 0) {
                int64_t next = mask | ((int64_t)1 << i);
                int64_t time = best[mask] + (strength[i] + x - 1) / x;
                if (time < best[next]) best[next] = time;
            }
        }
    }
    int64_t answer = best[full - 1];
    free(best);
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t strength_draw(int64_t *seed) {
    // two draws a strength, since a draw is less than 32768
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return 1 + (a * 32768 + b) % 1000000;
}

int main(void) {
    // 8 locks, the constraints' most, strengths up to 10^6, drawn once;
    // then 20000 rounds, the r-th drawing one strength anew and answering
    // with k = 1 + r % 10
    int64_t seed = 3376;
    int64_t strength[8];
    for (int i = 0; i < 8; i++) strength[i] = strength_draw(&seed);
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 20000; r++) {
        strength[r % 8] = strength_draw(&seed);
        int64_t got = find_minimum_time(strength, 8, 1 + r % 10);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("20000 rounds over 8 locks: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
