/*
 * Bench for LeetCode #3619: the
 * star arm on 50 queries, each a
 * 250x400 grid (100000 cells,
 * the constraint ceiling)
 * generated in the loop from the
 * LCG seeded 3619 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state /
 * 65536 -- continuing across
 * queries. Each cell draws once:
 * water when draw % 5 < 2,
 * otherwise 1 + (draw / 5) %
 * 1000000, so about three fifths
 * of the grid is land in large
 * islands with values across the
 * whole constraint range. Then k
 * is one more draw, 1 + draw %
 * 97. Generation is inside the
 * timed region for every
 * implementation. The sink folds
 * every answer as check = (check
 * * 131 + ans + 1) % 1000000007
 * and prints "50 cases: checksum
 * N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

static i64 count_islands(const i64 *grid,
        i64 m, i64 n, i64 k,
        unsigned char *seen, i64 *stack) {
    static const i64 dirs[4][2] = {
        {-1, 0}, {1, 0}, {0, -1}, {0, 1}};
    memset(seen, 0, (size_t)(m * n));
    i64 ans = 0;
    for (i64 i = 0; i < m; i++) {
        for (i64 j = 0; j < n; j++) {
            if (grid[i * n + j] <= 0
                    || seen[i * n + j]) {
                continue;
            }
            i64 sum_mod = 0;
            i64 top = 0;
            stack[top++] = i * n + j;
            seen[i * n + j] = 1;
            while (top > 0) {
                i64 cur = stack[--top];
                i64 x = cur / n;
                i64 y = cur % n;
                sum_mod = (sum_mod
                    + grid[cur] % k) % k;
                for (int d = 0; d < 4; d++) {
                    i64 a = x + dirs[d][0];
                    i64 b = y + dirs[d][1];
                    if (a >= 0 && a < m
                            && b >= 0 && b < n
                            && grid[a * n + b] > 0
                            && !seen[a * n + b]) {
                        seen[a * n + b] = 1;
                        stack[top++] = a * n + b;
                    }
                }
            }
            if (sum_mod == 0) {
                ans += 1;
            }
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *grid = malloc(100000 * sizeof(i64));
    unsigned char *seen = malloc(100000);
    i64 *stack = malloc(100000 * sizeof(i64));
    i64 state = 3619;
    i64 check = 0;
    for (int q = 0; q < 50; q++) {
        for (i64 idx = 0; idx < 100000; idx++) {
            i64 r = next_random(&state);
            if (r % 5 < 2) {
                grid[idx] = 0;
            } else {
                grid[idx] = 1 + (r / 5) % 1000000;
            }
        }
        i64 k = 1 + next_random(&state) % 97;
        check = (check * 131
            + count_islands(grid, 250, 400, k,
                seen, stack) + 1)
            % 1000000007LL;
    }
    printf("50 cases: checksum %lld\n",
        (long long)check);
    free(grid);
    free(seen);
    free(stack);
    return 0;
}
