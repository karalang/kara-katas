// LeetCode #1928: Minimum Cost to Reach Destination in Time -- bench: the ★
// arm over 20 maps of 1000 cities and 1000 roads built once, 100 calls

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CITIES 1000
#define ROADS 1000

static int64_t min_cost(int64_t max_time, const int64_t (*edges)[3], int64_t m, const int64_t *fees, int64_t n) {
    const int64_t none = INT64_MAX;
    int64_t *cost = malloc(sizeof(int64_t) * (size_t)((max_time + 1) * n));
    for (int64_t i = 0; i < (max_time + 1) * n; i++) cost[i] = none;
    cost[0] = fees[0];
    for (int64_t t = 1; t <= max_time; t++) {
        int64_t *row = cost + t * n;
        for (int64_t j = 0; j < m; j++) {
            int64_t x = edges[j][0], y = edges[j][1], time = edges[j][2];
            if (time <= t) {
                int64_t *back = cost + (t - time) * n;
                if (back[x] != none && back[x] + fees[y] < row[y]) row[y] = back[x] + fees[y];
                if (back[y] != none && back[y] + fees[x] < row[x]) row[x] = back[y] + fees[x];
            }
        }
    }
    int64_t best = none;
    for (int64_t t = 0; t <= max_time; t++)
        if (cost[t * n + n - 1] < best) best = cost[t * n + n - 1];
    free(cost);
    return best == none ? -1 : best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t maps[20][ROADS][3];
static int64_t fees[20][CITIES];

int main(void) {
    int64_t seed = 1928;
    for (int k = 0; k < 20; k++) {
        for (int64_t v = 1; v < CITIES; v++) {
            int64_t u = next_random(&seed) % v;
            maps[k][v - 1][0] = v;
            maps[k][v - 1][1] = u;
            maps[k][v - 1][2] = 1 + next_random(&seed) % 10;
        }
        int64_t x = next_random(&seed) % CITIES;
        int64_t y = (x + 1 + next_random(&seed) % (CITIES - 1)) % CITIES;
        maps[k][ROADS - 1][0] = x;
        maps[k][ROADS - 1][1] = y;
        maps[k][ROADS - 1][2] = 1 + next_random(&seed) % 10;
        for (int v = 0; v < CITIES; v++) fees[k][v] = 1 + next_random(&seed) % 1000;
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 100; i++) {
        int64_t k = (check + i) % 20;
        int64_t max_time = 500 + (check + 7 * i) % 501;
        int64_t got = min_cost(max_time, (const int64_t (*)[3])maps[k], ROADS, fees[k], CITIES);
        check = (check * 31 + got + 2) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}
