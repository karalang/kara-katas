// LeetCode #3096 bench -- the ★ arm's mirror: the run's total of +1 and
// -1, then Alice's running score against the total minus it.
#include <stdio.h>
#include <stdlib.h>

static long long minimum_levels(const long long *possible, long n) {
    long long total = 0;
    for (long i = 0; i < n; i++) total += 2 * possible[i] - 1;
    long long alice = 0;
    for (long i = 0; i < n - 1; i++) {
        alice += 2 * possible[i] - 1;
        if (alice > total - alice) return i + 1;
    }
    return -1;
}

static long long seed = 3096;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int runs = 20;
    const long n = 1000000;
    long long **cases = malloc(sizeof(long long *) * runs);
    for (int r = 0; r < runs; r++) {
        // possible with chance 40 to 78 in 100, rising with the run
        long long chance = 40 + 2 * r;
        cases[r] = malloc(sizeof(long long) * n);
        for (long j = 0; j < n; j++) cases[r][j] = next_random() % 100 < chance ? 1 : 0;
    }
    long long check = 0;
    for (int r = 0; r < runs; r++) check = (check * 31 + minimum_levels(cases[r], n) + 1) % 1000000007;
    printf("%d runs of %ld levels: checksum %lld\n", runs, n, check);
    for (int r = 0; r < runs; r++) free(cases[r]);
    free(cases);
    return 0;
}
