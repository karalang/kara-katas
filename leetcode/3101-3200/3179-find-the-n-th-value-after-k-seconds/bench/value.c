// Mirror of value.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long value_after_k_seconds(long long n, long long k) {
    long long *a = malloc(sizeof(long long) * n);
    for (long long i = 0; i < n; i++) a[i] = 1;
    for (long long s = 0; s < k; s++) {
        for (long long i = 1; i < n; i++) {
            a[i] = (a[i] + a[i - 1]) % MOD;
        }
    }
    long long value = a[n - 1];
    free(a);
    return value;
}

int main(void) {
    long long seed = 3179;
    long long ns[48], ks[48];
    for (int t = 0; t < 48; t++) {
        ns[t] = 900 + next_random(&seed) % 101;
        ks[t] = 900 + next_random(&seed) % 101;
    }
    long long total = 0, check = 0;
    for (int t = 0; t < 48; t++) {
        long long value = value_after_k_seconds(ns[t], ks[t]);
        total = (total + value) % MOD;
        check = (check * 31 + value) % MOD;
    }
    printf("48 pairs of n and k from 900 to 1000: value sum %lld, checksum %lld\n", total, check);
    return 0;
}
