// LeetCode #2658: Maximum Number of Fish in a Grid -- the ★ arm in C,
// benched: each lake swept by a depth-first search with an explicit
// stack, the largest catch kept, and the same workload as fish.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define SIZE 1000

static int64_t seed = 2658;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t cell(void) {
    if (next_random() % 10 < 6) return next_random() % 10 + 1;
    return 0;
}

static int64_t grid[SIZE][SIZE];

static int64_t find_max_fish(int64_t m, int64_t n) {
    char *seen = calloc(m * n, 1);
    int64_t *stack = malloc(m * n * 2 * sizeof(int64_t));
    static const int64_t di[4] = {-1, 1, 0, 0};
    static const int64_t dj[4] = {0, 0, -1, 1};
    int64_t best = 0;
    for (int64_t r = 0; r < m; r++) {
        for (int64_t c = 0; c < n; c++) {
            if (grid[r][c] == 0 || seen[r * n + c]) continue;
            seen[r * n + c] = 1;
            int64_t top = 0;
            stack[top++] = r;
            stack[top++] = c;
            int64_t total = 0;
            while (top > 0) {
                int64_t j = stack[--top];
                int64_t i = stack[--top];
                total += grid[i][j];
                for (int d = 0; d < 4; d++) {
                    int64_t a = i + di[d];
                    int64_t b = j + dj[d];
                    if (a >= 0 && a < m && b >= 0 && b < n && grid[a][b] > 0 && !seen[a * n + b]) {
                        seen[a * n + b] = 1;
                        stack[top++] = a;
                        stack[top++] = b;
                    }
                }
            }
            if (total > best) best = total;
        }
    }
    free(seen);
    free(stack);
    return best;
}

int main(void) {
    for (int i = 0; i < SIZE; i++)
        for (int j = 0; j < SIZE; j++) grid[i][j] = cell();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 20; pass++) {
        for (int k = 0; k < 1000; k++) {
            int64_t i = next_random() % SIZE;
            int64_t j = next_random() % SIZE;
            grid[i][j] = cell();
        }
        int64_t answer = find_max_fish(SIZE, SIZE);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    printf("20 passes over a 1000 by 1000 grid: checksum %lld\n", (long long)check);
    return 0;
}
