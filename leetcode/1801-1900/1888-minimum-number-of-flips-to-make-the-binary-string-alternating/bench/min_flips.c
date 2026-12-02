// LeetCode #1888: Minimum Number of Flips to Make the Binary String
// Alternating -- the bench in C: the same ★ algorithm and workload as
// min_flips.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CASES 20

static char *cases[CASES];
static int64_t lens[CASES];

static int64_t min_flips(const char *s, int64_t n) {
    int64_t best = n, diff = 0;
    for (int64_t i = 0; i < 2 * n; i++) {
        int64_t b = s[i % n] - '0';
        if (b != i % 2) diff++;
        if (i >= n) {
            int64_t o = s[(i - n) % n] - '0';
            if (o != (i - n) % 2) diff--;
        }
        if (i >= n - 1) {
            if (diff < best) best = diff;
            if (n - diff < best) best = n - diff;
        }
    }
    return best;
}

static int64_t seed = 1888;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < CASES; c++) {
        int64_t n = 100000 - c % 2;
        cases[c] = malloc(n + 1);
        for (int64_t i = 0; i < n; i++) cases[c][i] = next_random() % 2 == 0 ? '0' : '1';
        cases[c][n] = 0;
        lens[c] = n;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 200; call++) {
        int64_t c = (check * 7 + call) % CASES;
        check = (check * 31 + min_flips(cases[c], lens[c])) % 1000000007;
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    return 0;
}
