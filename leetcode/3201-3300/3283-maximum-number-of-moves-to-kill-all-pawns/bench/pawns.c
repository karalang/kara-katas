// LeetCode #3283 -- the bench, in C, the same as pawns.kara: knight
// distances by breadth-first search from every pawn and the start, then
// the game over the set of pawns taken and the pawn the knight stands on,
// Alice taking the longest and Bob the shortest, remembered in a table.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int64_t SX[8] = {1, 2, 2, 1, -1, -2, -2, -1};
static const int64_t SY[8] = {2, 1, -1, -2, -2, -1, 1, 2};

static void knight_distances(int64_t x, int64_t y, int64_t *distance) {
    int64_t *qx = malloc(2500 * sizeof(int64_t)), *qy = malloc(2500 * sizeof(int64_t));
    size_t head = 0, tail = 0;
    for (int i = 0; i < 2500; i++) distance[i] = -1;
    distance[x * 50 + y] = 0;
    qx[tail] = x; qy[tail] = y; tail++;
    while (head < tail) {
        int64_t cx = qx[head], cy = qy[head];
        head++;
        for (int s = 0; s < 8; s++) {
            int64_t nx = cx + SX[s], ny = cy + SY[s];
            if (nx >= 0 && nx < 50 && ny >= 0 && ny < 50 && distance[nx * 50 + ny] < 0) {
                distance[nx * 50 + ny] = distance[cx * 50 + cy] + 1;
                qx[tail] = nx; qy[tail] = ny; tail++;
            }
        }
    }
    free(qx);
    free(qy);
}

static int64_t play(int64_t mask, int64_t at, int64_t n, const int64_t *gap, int64_t *memo) {
    if (mask == ((int64_t)1 << n) - 1) return 0;
    if (memo[mask * (n + 1) + at] >= 0) return memo[mask * (n + 1) + at];
    int alice = __builtin_popcountll((unsigned long long)mask) % 2 == 0;
    int64_t best = alice ? 0 : INT64_MAX;
    for (int64_t next = 0; next < n; next++) {
        if ((mask >> next & 1) == 0) {
            int64_t total = gap[at * (n + 1) + next] + play(mask | (int64_t)1 << next, next, n, gap, memo);
            if (alice) { if (total > best) best = total; }
            else { if (total < best) best = total; }
        }
    }
    memo[mask * (n + 1) + at] = best;
    return best;
}

static int64_t max_moves(int64_t kx, int64_t ky, const int64_t *px, const int64_t *py, int64_t n) {
    int64_t *xs = malloc((n + 1) * sizeof(int64_t)), *ys = malloc((n + 1) * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) { xs[i] = px[i]; ys[i] = py[i]; }
    xs[n] = kx; ys[n] = ky;
    int64_t *gap = malloc((n + 1) * (n + 1) * sizeof(int64_t));
    int64_t *distance = malloc(2500 * sizeof(int64_t));
    for (int64_t i = 0; i <= n; i++) {
        knight_distances(xs[i], ys[i], distance);
        for (int64_t j = 0; j <= n; j++) gap[i * (n + 1) + j] = distance[xs[j] * 50 + ys[j]];
    }
    size_t cells = ((size_t)1 << n) * (size_t)(n + 1);
    int64_t *memo = malloc(cells * sizeof(int64_t));
    for (size_t i = 0; i < cells; i++) memo[i] = -1;
    int64_t answer = play(0, n, n, gap, memo);
    free(memo); free(distance); free(gap); free(xs); free(ys);
    return answer;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 6 boards of 15 pawns, the constraints' most, with the knight placed
    // at random, all drawn before any is answered
    seed = 3283;
    int64_t kxs[6], kys[6], px[6][15], py[6][15];
    for (int b = 0; b < 6; b++) {
        kxs[b] = next_random() % 50;
        kys[b] = next_random() % 50;
        char taken[2500];
        memset(taken, 0, sizeof taken);
        taken[kxs[b] * 50 + kys[b]] = 1;
        int count = 0;
        while (count < 15) {
            int64_t cell = next_random() % 2500;
            if (!taken[cell]) {
                taken[cell] = 1;
                px[b][count] = cell / 50;
                py[b][count] = cell % 50;
                count++;
            }
        }
    }
    int64_t total = 0, check = 0;
    for (int b = 0; b < 6; b++) {
        int64_t moves = max_moves(kxs[b], kys[b], px[b], py[b], 15);
        total += moves;
        check = (check * 31 + moves) % 1000000007;
    }
    printf("6 boards of 15 pawns: move sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
