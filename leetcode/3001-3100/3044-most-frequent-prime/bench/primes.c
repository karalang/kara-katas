// LeetCode #3044 -- the bench twin of primes.kara in C, the counts kept
// in an open addressing table of (prime, count) cleared for every grid.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SIZE 6
#define TABLE 4096

static int64_t keys[TABLE];
static int64_t counts[TABLE];

static int is_prime(int64_t x) {
    if (x < 2) return 0;
    for (int64_t d = 2; d * d <= x; d++)
        if (x % d == 0) return 0;
    return 1;
}

static void count_prime(int64_t p) {
    uint64_t at = ((uint64_t)p * 0x9E3779B97F4A7C15ull) >> 52;
    while (keys[at] != 0 && keys[at] != p) at = (at + 1) & (TABLE - 1);
    keys[at] = p;
    counts[at]++;
}

static int64_t most_frequent_prime(int64_t mat[SIZE][SIZE], int64_t m, int64_t n) {
    memset(keys, 0, sizeof keys);
    memset(counts, 0, sizeof counts);
    for (int64_t i = 0; i < m; i++)
        for (int64_t j = 0; j < n; j++)
            for (int64_t di = -1; di <= 1; di++)
                for (int64_t dj = -1; dj <= 1; dj++) {
                    if (di == 0 && dj == 0) continue;
                    int64_t value = mat[i][j];
                    int64_t r = i + di, c = j + dj;
                    while (r >= 0 && r < m && c >= 0 && c < n) {
                        value = value * 10 + mat[r][c];
                        if (value > 10 && is_prime(value)) count_prime(value);
                        r += di;
                        c += dj;
                    }
                }
    int64_t best = -1, most = 0;
    for (int k = 0; k < TABLE; k++)
        if (keys[k] != 0 && (counts[k] > most || (counts[k] == most && keys[k] > best))) {
            best = keys[k];
            most = counts[k];
        }
    return best;
}

static int64_t seed = 3044;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    enum { COUNT = 4000, ROUNDS = 5 };
    int64_t (*cases)[SIZE][SIZE] = malloc(sizeof(int64_t) * COUNT * SIZE * SIZE);
    for (int k = 0; k < COUNT; k++)
        for (int i = 0; i < SIZE; i++)
            for (int j = 0; j < SIZE; j++) cases[k][i][j] = 1 + next_random() % 9;
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int k = 0; k < COUNT; k++)
            check = (check * 31 + most_frequent_prime(cases[k], SIZE, SIZE) + 1 + round) % 1000000007;
    printf("%d grids of %d by %d, %d rounds: checksum %lld\n", COUNT, SIZE, SIZE, ROUNDS, (long long)check);
    free(cases);
    return 0;
}
