// LeetCode #3098 bench -- the ★ arm's mirror: for each distinct gap d,
// the subsequences of length k with every neighbour at least d apart
// counted by a prefix-summed DP, the power-exactly-d count the
// difference of neighbouring thresholds.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL

static int compare(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long at_least(const long long *sorted, int n, long long k, long long d,
                          long long *ways, long long *longer) {
    for (int i = 0; i < n; i++) ways[i] = 1;
    for (long long step = 1; step < k; step++) {
        int reach = 0;
        long long prefix = 0;
        for (int i = 0; i < n; i++) {
            while (reach < i && sorted[i] - sorted[reach] >= d) {
                prefix = (prefix + ways[reach]) % MOD;
                reach++;
            }
            longer[i] = prefix;
        }
        memcpy(ways, longer, sizeof(long long) * n);
    }
    long long total = 0;
    for (int i = 0; i < n; i++) total = (total + ways[i]) % MOD;
    return total;
}

static long long sum_of_powers(const long long *nums, int n, long long k) {
    long long *sorted = malloc(sizeof(long long) * n);
    memcpy(sorted, nums, sizeof(long long) * n);
    qsort(sorted, n, sizeof(long long), compare);
    long long *gaps = malloc(sizeof(long long) * (n * (n - 1) / 2 + 1));
    int g = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) gaps[g++] = sorted[j] - sorted[i];
    qsort(gaps, g, sizeof(long long), compare);
    int distinct = 0;
    for (int i = 0; i < g; i++)
        if (distinct == 0 || gaps[distinct - 1] != gaps[i]) gaps[distinct++] = gaps[i];
    long long *ways = malloc(sizeof(long long) * n);
    long long *longer = malloc(sizeof(long long) * n);
    long long total = 0, above = 0;
    for (int i = distinct - 1; i >= 0; i--) {
        long long d = gaps[i];
        long long here = at_least(sorted, n, k, d, ways, longer);
        total = (total + d % MOD * ((here - above + MOD) % MOD)) % MOD;
        above = here;
    }
    free(sorted);
    free(gaps);
    free(ways);
    free(longer);
    return total;
}

static long long seed = 3098;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 30, size = 50;
    long long *cases = malloc(sizeof(long long) * count * size);
    for (int c = 0; c < count; c++)
        for (int j = 0; j < size; j++) {
            long long high = next_random();
            long long low = next_random();
            cases[c * size + j] = (high * 32768 + low) % 200000001 - 100000000;
        }
    long long check = 0;
    for (int c = 0; c < count; c++)
        check = (check * 31 + sum_of_powers(cases + c * size, size, 2 + c)) % MOD;
    printf("%d arrays of %d values: checksum %lld\n", count, size, check);
    free(cases);
    return 0;
}
