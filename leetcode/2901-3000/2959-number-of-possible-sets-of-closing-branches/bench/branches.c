// LeetCode #2959: Number of Possible Sets of Closing Branches -- C
// mirror of branches.kara (★): every set of branches kept, as a bitmask,
// and Floyd-Warshall over the roads between kept branches.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

enum { COUNT = 100, ROUNDS = 2, ROADS = 30, N = 10 };

static int64_t number_of_sets(int64_t n, int64_t max_distance, const int64_t (*roads)[3], int64_t m) {
    const int64_t far = INT64_MAX / 4;
    int64_t count = 0;
    for (int64_t mask = 0; mask < (1 << n); mask++) {
        int64_t dist[N][N];
        for (int64_t i = 0; i < n; i++)
            for (int64_t j = 0; j < n; j++) dist[i][j] = i == j ? 0 : far;
        for (int64_t r = 0; r < m; r++) {
            int64_t u = roads[r][0], v = roads[r][1], w = roads[r][2];
            if ((mask >> u & 1) && (mask >> v & 1) && w < dist[u][v]) {
                dist[u][v] = w;
                dist[v][u] = w;
            }
        }
        for (int64_t via = 0; via < n; via++) {
            if (!(mask >> via & 1)) continue;
            for (int64_t i = 0; i < n; i++)
                for (int64_t j = 0; j < n; j++)
                    if (dist[i][via] + dist[via][j] < dist[i][j]) dist[i][j] = dist[i][via] + dist[via][j];
        }
        bool fits = true;
        for (int64_t i = 0; i < n; i++)
            for (int64_t j = 0; j < n; j++)
                if ((mask >> i & 1) && (mask >> j & 1) && dist[i][j] > max_distance) fits = false;
        if (fits) count++;
    }
    return count;
}

static int64_t seed = 2959;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static int64_t roads[COUNT][ROADS][3];
    int64_t limits[COUNT];
    for (int c = 0; c < COUNT; c++) {
        for (int r = 0; r < ROADS; r++) {
            int64_t u = next_random() % 10;
            int64_t v = (u + 1 + next_random() % 9) % 10;
            roads[c][r][0] = u;
            roads[c][r][1] = v;
            roads[c][r][2] = 1 + next_random() % 1000;
        }
        limits[c] = next_random() % 3001;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + number_of_sets(N, limits[c], (const int64_t (*)[3])roads[c], ROADS) + round) % 1000000007;
    printf("%d networks of 10 branches, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    return 0;
}
