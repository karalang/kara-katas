// LeetCode #3447 bench -- C: the star arm (sieve
// over group sizes: each distinct element value
// claims its still-unclaimed multiples, in index
// order) on 16 random cases from the LCG: 40000
// groups of 1..100000 and 40000 elements of
// 2..100000 (never 1, so the sieve never exits
// early). The checksum folds in each assigned
// index + 1. Generation is inside the timed
// region.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3447;
    long long check = 0;
    long long *groups = malloc(40000 * sizeof(long long));
    long long *elements = malloc(40000 * sizeof(long long));
    long long *best = malloc(100001 * sizeof(long long));
    char *seen = malloc(100001);
    for (int c = 0; c < 16; c++) {
        long long biggest = 0;
        for (long long i = 0; i < 40000; i++) {
            groups[i] = 1 + next_random(&seed) % 100000;
            if (groups[i] > biggest) biggest = groups[i];
        }
        for (long long j = 0; j < 40000; j++) {
            elements[j] = 2 + next_random(&seed) % 99999;
        }
        for (long long y = 0; y <= biggest; y++) best[y] = -1;
        memset(seen, 0, (size_t)(biggest + 1));
        long long first_positive = -1;
        for (long long j = 0; j < 40000; j++) {
            long long x = elements[j];
            if (x >= 1) {
                if (first_positive < 0) first_positive = j;
                if (x <= biggest && !seen[x]) {
                    seen[x] = 1;
                    for (long long y = x; y <= biggest; y += x) {
                        if (best[y] < 0) best[y] = j;
                    }
                    if (x == 1) break;
                }
            }
        }
        best[0] = first_positive;
        for (long long i = 0; i < 40000; i++) {
            long long got = best[groups[i] < 0 ? -groups[i] : groups[i]];
            check = (check * 131 + got + 1) % 1000000007LL;
        }
    }
    free(groups);
    free(elements);
    free(best);
    free(seen);
    printf("16 queries: checksum %lld\n", check);
    return 0;
}
