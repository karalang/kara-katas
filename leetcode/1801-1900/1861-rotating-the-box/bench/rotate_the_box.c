// LeetCode #1861: Rotating the Box -- the bench in C: the ★ arm over 200
// calls on 10 boxes of 500 by 500 places, each a stone, an obstacle or
// empty at random, built once, each call's box drawn from the checksum so
// far. Each call is handed a pointer to the box, not a copy, and returns a
// new box the caller frees.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// the turned box, n rows of m places, as one block
static char *rotate_the_box(const char *grid, int64_t m, int64_t n) {
    char *out = malloc((size_t)(n * m));
    memset(out, '.', (size_t)(n * m));
    for (int64_t i = 0; i < m; i++) {
        int64_t land = n - 1;
        for (int64_t j = n - 1; j >= 0; j--) {
            char c = grid[i * n + j];
            if (c == '*') {
                out[j * m + (m - 1 - i)] = '*';
                land = j - 1;
            } else if (c == '#') {
                out[land * m + (m - 1 - i)] = '#';
                land--;
            }
        }
    }
    return out;
}

static int64_t seed = 1861;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char boxes[10][500 * 500];

int main(void) {
    for (int b = 0; b < 10; b++) {
        int64_t walls = 2 + b;
        for (int k = 0; k < 500 * 500; k++) {
            int64_t r = next_random() % (walls * 2);
            boxes[b][k] = r == 0 ? '*' : r % 2 == 0 ? '#' : '.';
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 200; call++) {
        char *out = rotate_the_box(boxes[(check * 7 + call) % 10], 500, 500);
        int64_t at = (check + call) % 500;
        for (int k = 0; k < 500; k++) check = (check * 31 + out[at * 500 + k]) % 1000000007;
        free(out);
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    return 0;
}
