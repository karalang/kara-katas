// Mirror of damage.kara's bench (the ★ arm).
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

static long long maximum_total_damage(const long long *power, long long n) {
    long long *sorted = malloc(sizeof(long long) * n);
    memcpy(sorted, power, sizeof(long long) * n);
    qsort(sorted, n, sizeof(long long), cmp_ll);
    long long *damage = malloc(sizeof(long long) * n);
    long long *total = malloc(sizeof(long long) * n);
    long long m = 0;
    for (long long i = 0; i < n; i++) {
        long long p = sorted[i];
        if (m > 0 && damage[m - 1] == p) {
            total[m - 1] += p;
        } else {
            damage[m] = p;
            total[m] = p;
            m++;
        }
    }
    long long *best = calloc(m + 1, sizeof(long long));
    long long j = 0;
    for (long long i = 0; i < m; i++) {
        while (damage[j] < damage[i] - 2) j++;
        long long take = best[j] + total[i];
        best[i + 1] = best[i] > take ? best[i] : take;
    }
    long long answer = best[m];
    free(sorted);
    free(damage);
    free(total);
    free(best);
    return answer;
}

int main(void) {
    enum { A = 12, N = 100000 };
    long long seed = 3186;
    long long *arrays = malloc(sizeof(long long) * A * N);
    for (int t = 0; t < A; t++) {
        long long top = t % 2 == 0 ? 1000000000 : 100000;
        for (long long i = 0; i < N; i++) {
            long long r = next_random(&seed) * 32768;
            r += next_random(&seed);
            arrays[(long long)t * N + i] = 1 + r % top;
        }
    }
    long long total = 0, check = 0;
    for (int round = 0; round < 8; round++) {
        for (int t = 0; t < A; t++) {
            long long damage = maximum_total_damage(arrays + (long long)t * N, N);
            total += damage;
            check = (check * 31 + damage) % 1000000007;
        }
    }
    printf("12 arrays of 100000 spells, 8 rounds: damage sum %lld, checksum %lld\n", total, check);
    free(arrays);
    return 0;
}
