// LeetCode #3142 -- the ★ arm in C: every cell checked against the one
// below it, which must be equal, and the one to its right, which must
// differ.
#include <stdint.h>
#include <stdio.h>

static int satisfies_conditions(int64_t grid[10][10], int m, int n) {
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (i + 1 < m && grid[i][j] != grid[i + 1][j]) return 0;
            if (j + 1 < n && grid[i][j] == grid[i][j + 1]) return 0;
        }
    }
    return 1;
}

static int64_t seed = 3142;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t grids[2000][10][10];
    for (int g = 0; g < 2000; g++) {
        int64_t first[10];
        for (int j = 0; j < 10; j++) {
            int64_t digit = next_random() % 10;
            if (j > 0 && digit == first[j - 1]) digit = (digit + 1) % 10;
            first[j] = digit;
        }
        for (int i = 0; i < 10; i++)
            for (int j = 0; j < 10; j++) grids[g][i][j] = first[j];
        if (next_random() % 4 == 0) grids[g][9][9] = (grids[g][9][9] + 1) % 10;
    }
    int64_t held = 0, check = 0;
    for (int r = 0; r < 200; r++) {
        for (int g = 0; g < 2000; g++) {
            if (satisfies_conditions(grids[g], 10, 10)) {
                held++;
                check = (check * 31 + g) % 1000000007;
            }
        }
    }
    printf("2000 grids of 10 by 10, 200 rounds: %lld satisfy, checksum %lld\n", (long long)held, (long long)check);
    return 0;
}
