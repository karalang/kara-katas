// LeetCode #1473: Paint House III -- bench, C mirror of min_cost.kara.
// The table's rows are one malloc'ed block each house, as the Kāra and
// Rust arms build a new table each house.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int32_t min_cost(const int32_t *houses, int32_t cost[][20], int m, int n, int target) {
    const int32_t never = 1000000000;
    int w = n + 1;
    int32_t *best = malloc(sizeof(int32_t) * (target + 1) * w);
    for (int j = 0; j < (target + 1) * w; j++) best[j] = never;
    for (int c = 1; c <= n; c++) {
        if (houses[0] == 0)
            best[1 * w + c] = cost[0][c - 1];
        else if (houses[0] == c)
            best[1 * w + c] = 0;
    }
    for (int i = 1; i < m; i++) {
        int32_t *next = malloc(sizeof(int32_t) * (target + 1) * w);
        for (int j = 0; j < (target + 1) * w; j++) next[j] = never;
        for (int k = 1; k <= target; k++) {
            for (int c = 1; c <= n; c++) {
                if (houses[i] != 0 && houses[i] != c) continue;
                int32_t least = best[k * w + c];
                for (int p = 1; p <= n; p++)
                    if (p != c && best[(k - 1) * w + p] < least) least = best[(k - 1) * w + p];
                if (least < never) next[k * w + c] = least + (houses[i] == 0 ? cost[i][c - 1] : 0);
            }
        }
        free(best);
        best = next;
    }
    int32_t answer = never;
    for (int c = 1; c <= n; c++)
        if (best[target * w + c] < answer) answer = best[target * w + c];
    free(best);
    return answer == never ? -1 : answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1473;
    int32_t houses[100];
    static int32_t cost[100][20];
    for (int i = 0; i < 100; i++) {
        houses[i] = next_random(&seed) % 10 == 0 ? (int32_t)(1 + next_random(&seed) % 20) : 0;
        for (int c = 0; c < 20; c++) cost[i][c] = (int32_t)(1 + next_random(&seed) % 10000);
    }
    int64_t check = 0;
    for (int pass = 0; pass < 400; pass++) {
        cost[check % 100][(check / 100) % 20] = (int32_t)(1 + (check / 7) % 10000);
        int target = (int)(10 + (check + pass) % 30);
        int32_t got = min_cost(houses, cost, 100, 20, target);
        check = (check * 31 + got + 2) % 1000000007;
    }
    printf("400 passes over 100 houses and 20 colors: checksum %lld\n", (long long)check);
    return 0;
}
