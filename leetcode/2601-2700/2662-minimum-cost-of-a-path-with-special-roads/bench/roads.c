// LeetCode #2662: Minimum Cost of a Path With Special Roads -- the ★ arm
// in C, benched: Dijkstra over the road ends, the nearest unsettled one
// picked by a scan, the same workload as roads.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t iabs(int64_t v) { return v < 0 ? -v : v; }

static int64_t walk(int64_t ax, int64_t ay, int64_t bx, int64_t by) {
    return iabs(ax - bx) + iabs(ay - by);
}

static int64_t minimum_cost(const int64_t *start, const int64_t *target, int64_t (*roads)[5], int64_t k) {
    int64_t *dist = malloc(sizeof(int64_t) * k);
    char *settled = calloc(k, 1);
    for (int64_t i = 0; i < k; i++) dist[i] = walk(start[0], start[1], roads[i][0], roads[i][1]) + roads[i][4];
    int64_t best = walk(start[0], start[1], target[0], target[1]);
    for (int64_t step = 0; step < k; step++) {
        int64_t u = -1;
        for (int64_t i = 0; i < k; i++)
            if (!settled[i] && (u == -1 || dist[i] < dist[u])) u = i;
        settled[u] = 1;
        int64_t ux = roads[u][2], uy = roads[u][3];
        int64_t home = dist[u] + walk(ux, uy, target[0], target[1]);
        if (home < best) best = home;
        for (int64_t j = 0; j < k; j++) {
            if (!settled[j]) {
                int64_t through = dist[u] + walk(ux, uy, roads[j][0], roads[j][1]) + roads[j][4];
                if (through < dist[j]) dist[j] = through;
            }
        }
    }
    free(dist);
    free(settled);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t between(int64_t *seed, int64_t lo, int64_t hi) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return lo + (a * 32768 + b) % (hi - lo + 1);
}

static void draw(int64_t *seed, int64_t span, int64_t *r) {
    for (int q = 0; q < 5; q++) r[q] = between(seed, 1, span);
}

int main(void) {
    int64_t span = 100000, k = 1000, seed = 2662;
    int64_t (*roads)[5] = malloc(sizeof(int64_t[5]) * k);
    for (int64_t i = 0; i < k; i++) draw(&seed, span, roads[i]);
    int64_t start[2] = {1, 1}, target[2] = {span, span};
    int64_t check = 0;
    for (int64_t pass = 0; pass < 100; pass++) {
        for (int q = 0; q < 20; q++) {
            int64_t i = between(&seed, 0, k - 1);
            draw(&seed, span, roads[i]);
        }
        int64_t answer = minimum_cost(start, target, roads, k);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    printf("100 passes over 1000 roads: checksum %lld\n", (long long)check);
    free(roads);
    return 0;
}
