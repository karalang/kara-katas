// LeetCode #1981 bench: ten 30 x 30 matrices of values from 1 to 70, each
// with a target from 1 to 800, drawn once; then 300 calls of the ★ arm,
// each on the matrix the checksum so far picks.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOST (70 * 70)

// the sums reachable with one value from each row so far, as a list of
// flags up to the largest possible sum, 70 rows of 70; each row's flags
// made from the last row's, every reachable sum plus every value
static int64_t minimize_the_difference(int64_t mat[30][30], int m, int n, int64_t target) {
    bool *reach = calloc(MOST + 1, sizeof(bool));
    reach[0] = true;
    for (int r = 0; r < m; r++) {
        bool *next = calloc(MOST + 1, sizeof(bool));
        for (int s = 0; s <= MOST; s++)
            if (reach[s])
                for (int c = 0; c < n; c++)
                    if (s + mat[r][c] <= MOST) next[s + mat[r][c]] = true;
        free(reach);
        reach = next;
    }
    int64_t best = INT64_MAX;
    for (int s = 0; s <= MOST; s++) {
        if (reach[s]) {
            int64_t d = s - target < 0 ? target - s : s - target;
            if (d < best) best = d;
        }
    }
    free(reach);
    return best;
}

static int64_t seed = 1981;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static int64_t mats[10][30][30];
    int64_t targets[10];
    for (int k = 0; k < 10; k++) {
        for (int r = 0; r < 30; r++)
            for (int c = 0; c < 30; c++) mats[k][r][c] = 1 + next_random() % 70;
        targets[k] = 1 + next_random() % 800;
    }
    int64_t check = 0;
    for (int i = 0; i < 300; i++) {
        int k = check % 10;
        check = (check * 31 + minimize_the_difference(mats[k], 30, 30, targets[k]) + 1) % 1000000007;
    }
    printf("300 calls: checksum %lld\n", (long long)check);
    return 0;
}
