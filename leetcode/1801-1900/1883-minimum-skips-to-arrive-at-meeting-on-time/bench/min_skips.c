// LeetCode #1883: Minimum Skips to Arrive at Meeting On Time -- the bench in
// C: the same ★ algorithm and workload as min_skips.kara, the table one
// allocation of (n + 1)^2 entries.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 1883;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t min_skips(const int64_t *dist, int64_t n, int64_t speed, int64_t hours_before) {
    int64_t w = n + 1;
    int64_t *best = malloc(sizeof(int64_t) * w * w);
    for (int64_t k = 0; k < w * w; k++) best[k] = INT64_MAX;
    best[0] = 0;
    for (int64_t i = 0; i < n; i++) {
        for (int64_t j = 0; j < i + 1; j++) {
            int64_t b = best[i * w + j];
            if (b == INT64_MAX) continue;
            int64_t arrive = b + dist[i];
            int64_t rested = i + 1 == n ? arrive : (arrive + speed - 1) / speed * speed;
            if (rested < best[(i + 1) * w + j]) best[(i + 1) * w + j] = rested;
            if (arrive < best[(i + 1) * w + j + 1]) best[(i + 1) * w + j + 1] = arrive;
        }
    }
    int64_t r = -1;
    for (int64_t j = 0; j < n + 1; j++) {
        if (best[n * w + j] <= hours_before * speed) {
            r = j;
            break;
        }
    }
    free(best);
    return r;
}

int main(void) {
    static int64_t dist[20][1000], speed[20], hours[20];
    for (int k = 0; k < 20; k++) {
        int64_t total = 0;
        for (int i = 0; i < 1000; i++) {
            dist[k][i] = 1 + next_random() % 100000;
            total += dist[k][i];
        }
        speed[k] = 1 + next_random() % 1000;
        hours[k] = total / speed[k] + 1 + next_random() % 1000;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 100; call++) {
        int64_t k = (check * 7 + call) % 20;
        int64_t r = min_skips(dist[k], 1000, speed[k], hours[k]);
        check = (check * 31 + r + 2) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}
