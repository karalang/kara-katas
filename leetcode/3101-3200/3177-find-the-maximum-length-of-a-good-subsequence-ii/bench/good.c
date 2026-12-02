// Mirror of good.kara's bench (the ★ arm). The Map of rows by value is an
// open-addressing hash table of keys, each slot naming a row of k + 1
// bests; a row is copied out, updated and written back, as the Kāra
// arm's `cloned` and `insert` do.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long max_ll(long long a, long long b) { return a > b ? a : b; }

static long long maximum_length(const long long *nums, int n, int k) {
    int width = k + 1;
    int cap = 1;
    while (cap < 2 * n) cap <<= 1;
    long long *keys = malloc(sizeof(long long) * cap);
    int *slot_row = malloc(sizeof(int) * cap);
    for (int i = 0; i < cap; i++) slot_row[i] = -1;
    long long *rows = malloc(sizeof(long long) * (size_t)n * width);
    int used = 0;
    long long *overall = calloc(width, sizeof(long long));
    long long *mine = malloc(sizeof(long long) * width);
    for (int i = 0; i < n; i++) {
        long long x = nums[i];
        unsigned long long h = (unsigned long long)x * 0x9E3779B97F4A7C15ULL;
        int s = (int)(h >> 32) & (cap - 1);
        while (slot_row[s] >= 0 && keys[s] != x) s = (s + 1) & (cap - 1);
        if (slot_row[s] >= 0) {
            memcpy(mine, rows + (size_t)slot_row[s] * width, sizeof(long long) * width);
        } else {
            memset(mine, 0, sizeof(long long) * width);
        }
        for (int c = k; c >= 0; c--) {
            mine[c] += 1;
            if (c > 0) mine[c] = max_ll(mine[c], overall[c - 1] + 1);
            overall[c] = max_ll(overall[c], mine[c]);
        }
        if (slot_row[s] < 0) {
            keys[s] = x;
            slot_row[s] = used++;
        }
        memcpy(rows + (size_t)slot_row[s] * width, mine, sizeof(long long) * width);
    }
    long long best = overall[k];
    free(keys);
    free(slot_row);
    free(rows);
    free(overall);
    free(mine);
    return best;
}

int main(void) {
    long long seed = 3177;
    static long long arrays[100][5000];
    for (int t = 0; t < 100; t++) {
        long long spread = 2 + 10 * t;
        for (int i = 0; i < 5000; i++) {
            long long r = next_random(&seed) * 32768;
            r += next_random(&seed);
            arrays[t][i] = r % spread;
        }
    }
    long long total = 0, check = 0;
    for (int t = 0; t < 100; t++) {
        long long best = maximum_length(arrays[t], 5000, 50);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    printf("100 arrays of 5000 values, k = 50: length sum %lld, checksum %lld\n", total, check);
    return 0;
}
