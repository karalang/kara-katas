// Mirror of reward.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long max_total_reward(const long long *given, int n) {
    long long *values = malloc(sizeof(long long) * n);
    memcpy(values, given, sizeof(long long) * n);
    qsort(values, n, sizeof(long long), cmp_ll);
    long long largest = values[n - 1];
    char *reachable = calloc(2 * largest, 1);
    reachable[0] = 1;
    for (int i = 0; i < n; i++) {
        long long v = values[i];
        for (long long total = v - 1; total >= 0; total--) {
            if (reachable[total]) reachable[total + v] = 1;
        }
    }
    long long best = 0;
    for (long long t = 2 * largest - 1; t >= 0; t--) {
        if (reachable[t]) {
            best = t;
            break;
        }
    }
    free(values);
    free(reachable);
    return best;
}

int main(void) {
    long long seed = 3180;
    static long long arrays[64][2000];
    for (int a = 0; a < 64; a++) {
        for (int i = 0; i < 2000; i++) arrays[a][i] = 1 + next_random(&seed) % 2000;
    }
    long long total = 0, check = 0;
    for (int a = 0; a < 64; a++) {
        long long reward = max_total_reward(arrays[a], 2000);
        total += reward;
        check = (check * 31 + reward) % 1000000007;
    }
    printf("64 arrays of 2000 values: reward sum %lld, checksum %lld\n", total, check);
    return 0;
}
