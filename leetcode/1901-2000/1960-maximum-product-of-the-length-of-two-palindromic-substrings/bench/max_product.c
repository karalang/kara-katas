// LeetCode #1960 bench: ten strings of 10^5 letters built once, five
// from two letters and five from three, then 100 calls of the ★ arm, each
// on the string the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define N 100000

static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }
static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

// Manacher's scan gives `reach[c]`, the odd palindromes centred at `c`;
// the longest ending and starting at each place spread from each centre's
// longest, then the best on each side of each cut multiplied
static int64_t max_product(const char *b, int64_t n) {
    int64_t *reach = malloc(n * sizeof(int64_t));
    int64_t *ending = malloc(n * sizeof(int64_t));
    int64_t *starting = malloc(n * sizeof(int64_t));
    int64_t lo = 0, hi = -1;
    for (int64_t i = 0; i < n; i++) {
        int64_t k = i > hi ? 1 : min64(reach[lo + hi - i], hi - i + 1);
        while (i - k >= 0 && i + k < n && b[i - k] == b[i + k]) k++;
        reach[i] = k;
        if (i + k - 1 > hi) {
            lo = i - k + 1;
            hi = i + k - 1;
        }
    }
    for (int64_t i = 0; i < n; i++) ending[i] = starting[i] = 1;
    for (int64_t c = 0; c < n; c++) {
        int64_t e = c + reach[c] - 1;
        ending[e] = max64(ending[e], 2 * reach[c] - 1);
        int64_t st = c - reach[c] + 1;
        starting[st] = max64(starting[st], 2 * reach[c] - 1);
    }
    for (int64_t i = n - 2; i >= 0; i--) ending[i] = max64(ending[i], ending[i + 1] - 2);
    for (int64_t i = 1; i < n; i++) starting[i] = max64(starting[i], starting[i - 1] - 2);
    for (int64_t i = 1; i < n; i++) ending[i] = max64(ending[i], ending[i - 1]);
    for (int64_t i = n - 2; i >= 0; i--) starting[i] = max64(starting[i], starting[i + 1]);
    int64_t best = 0;
    for (int64_t cut = 0; cut < n - 1; cut++) best = max64(best, ending[cut] * starting[cut + 1]);
    free(reach);
    free(ending);
    free(starting);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1960;
    char *strings[10];
    for (int k = 0; k < 10; k++) {
        strings[k] = malloc(N);
        for (int i = 0; i < N; i++) strings[k][i] = 'a' + next_random(&seed) % (2 + k % 2);
    }
    int64_t check = 0;
    for (int c = 0; c < 100; c++) {
        check = (check * 31 + max_product(strings[check % 10], N)) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    for (int k = 0; k < 10; k++) free(strings[k]);
    return 0;
}
