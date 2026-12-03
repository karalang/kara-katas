// LeetCode #3286 -- the bench, in C, the same as walk.kara: 0-1
// breadth-first search for the least health lost reaching each cell,
// safe cells pushed to the front of the deque and unsafe ones to the
// back. The deque is a ring buffer, the cost table allocated per call.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 50

static int find_safe_walk(const int64_t grid[N][N], int64_t health) {
    int64_t *cost = malloc(sizeof(int64_t) * N * N);
    for (int i = 0; i < N * N; i++) cost[i] = INT64_MAX;
    int cap = 4 * N * N + 8;
    int *ring = malloc(sizeof(int) * cap);
    int head = 0, size = 0;
    cost[0] = grid[0][0];
    ring[0] = 0;
    size = 1;
    static const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};
    while (size > 0) {
        int cell = ring[head];
        head = (head + 1) % cap;
        size--;
        int r = cell / N, c = cell % N;
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= N || nc < 0 || nc >= N) continue;
            int64_t through = cost[cell] + grid[nr][nc];
            if (through < cost[nr * N + nc]) {
                cost[nr * N + nc] = through;
                if (grid[nr][nc] == 0) {
                    head = (head - 1 + cap) % cap;
                    ring[head] = nr * N + nc;
                } else {
                    ring[(head + size) % cap] = nr * N + nc;
                }
                size++;
            }
        }
    }
    int ok = cost[N * N - 1] < health;
    free(cost);
    free(ring);
    return ok;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 600 grids of 50 by 50, the constraints' most, with 30 to 59 in 100
    // cells unsafe, all drawn before any is answered; each asked with
    // health 10, 15, 20 and 25
    int64_t seed = 3286;
    static int64_t grids[600][N][N];
    for (int g = 0; g < 600; g++) {
        int64_t percent = 30 + g % 30;
        for (int r = 0; r < N; r++)
            for (int c = 0; c < N; c++) grids[g][r][c] = next_random(&seed) % 100 < percent ? 1 : 0;
    }
    static const int64_t healths[4] = {10, 15, 20, 25};
    int64_t safe = 0, check = 0;
    for (int g = 0; g < 600; g++) {
        for (int h = 0; h < 4; h++) {
            int ok = find_safe_walk((const int64_t(*)[N])grids[g], healths[h]);
            if (ok) safe++;
            check = (check * 3 + (ok ? 2 : 1)) % 1000000007;
        }
    }
    printf("600 grids of 50 by 50, 4 healths: %lld safe, checksum %lld\n", (long long)safe, (long long)check);
    return 0;
}
