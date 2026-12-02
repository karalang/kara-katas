// LeetCode #1921: Eliminate Maximum Number of Monsters -- bench: the ★ arm
// over 20 games of 10^5 monsters built once, 200 calls
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t eliminate_maximum(const int64_t *dist, const int64_t *speed, int64_t n) {
    int64_t *arrival = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) arrival[i] = (dist[i] + speed[i] - 1) / speed[i];
    qsort(arrival, n, sizeof(int64_t), cmp_i64);
    int64_t ans = n;
    for (int64_t i = 0; i < n; i++) {
        if (arrival[i] <= i) { ans = i; break; }
    }
    free(arrival);
    return ans;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static void game(int64_t *seed, int64_t n, int64_t *dist, int64_t *speed) {
    for (int64_t i = 0; i < n; i++) {
        int64_t s = 1 + next_random(seed) % 10;
        speed[i] = s;
        dist[i] = (i + 1) * s + next_random(seed) % s;
    }
    for (int64_t i = n - 1; i >= 1; i--) {
        int64_t j = next_random(seed) % (i + 1);
        int64_t t = speed[i]; speed[i] = speed[j]; speed[j] = t;
        t = dist[i]; dist[i] = dist[j]; dist[j] = t;
    }
    int64_t early = next_random(seed) % n;
    dist[early] = 1 + next_random(seed) % dist[early];
}

int main(void) {
    int64_t seed = 1921, n = 100000;
    int64_t *dist[20], *speed[20];
    for (int k = 0; k < 20; k++) {
        dist[k] = malloc(n * sizeof(int64_t));
        speed[k] = malloc(n * sizeof(int64_t));
        game(&seed, n, dist[k], speed[k]);
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 200; i++) {
        int64_t k = (check + i) % 20;
        check = (check * 31 + eliminate_maximum(dist[k], speed[k], n)) % 1000000007;
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    for (int k = 0; k < 20; k++) { free(dist[k]); free(speed[k]); }
    return 0;
}
