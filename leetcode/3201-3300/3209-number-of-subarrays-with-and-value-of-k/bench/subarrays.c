// Mirror of subarrays.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t seed = 3209;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

typedef struct { int64_t value, starts; } Pair;

// the pair lists grow like the Kara arm's Vec: a fresh list per index
static int64_t count_subarrays(const int64_t *nums, int64_t n, int64_t k) {
    Pair *ending = NULL;
    int64_t len = 0, count = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        Pair *next = malloc((len + 1) * sizeof(Pair));
        int64_t m = 0;
        for (int64_t j = 0; j < len; j++) {
            int64_t v = ending[j].value & x;
            if (m > 0 && next[m - 1].value == v) next[m - 1].starts += ending[j].starts;
            else next[m++] = (Pair){v, ending[j].starts};
        }
        if (m > 0 && next[m - 1].value == x) next[m - 1].starts += 1;
        else next[m++] = (Pair){x, 1};
        for (int64_t j = 0; j < m; j++)
            if (next[j].value == k) count += next[j].starts;
        free(ending);
        ending = next;
        len = m;
    }
    free(ending);
    return count;
}

int main(void) {
    int64_t *arrays[4], ks[4];
    for (int t = 0; t < 4; t++) {
        arrays[t] = malloc(N * sizeof(int64_t));
        for (int i = 0; i < N; i++) arrays[t][i] = 536870911 ^ (1LL << (next_random() % 29));
        int64_t start = next_random() % 99990;
        int64_t k = 536870911;
        for (int64_t i = start; i < start + 4; i++) k &= arrays[t][i];
        ks[t] = k;
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 3; round++) {
        for (int t = 0; t < 4; t++) {
            int64_t count = count_subarrays(arrays[t], N, ks[t]);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    printf("4 arrays of 100000 values, 3 rounds: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < 4; t++) free(arrays[t]);
    return 0;
}
