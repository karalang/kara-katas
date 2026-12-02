// LeetCode #3109 bench -- the ★ arm: place by place, the unused
// values smaller than perm[i], counted with a Fenwick tree over the
// values, each weighted by (n - 1 - i)!.
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static long long get_permutation_index(const long long *perm, long n, long long *factorial, long long *tree) {
    factorial[0] = 1;
    for (long i = 1; i <= n; i++) factorial[i] = factorial[i - 1] * i % MOD;
    for (long i = 0; i <= n; i++) tree[i] = 0;
    long long index = 0;
    for (long i = 0; i < n; i++) {
        long long value = perm[i];
        long long used = 0;
        for (long at = value - 1; at > 0; at -= at & -at) used += tree[at];
        long long smaller = value - 1 - used;
        index = (index + smaller * factorial[n - 1 - i]) % MOD;
        for (long at = value; at <= n; at += at & -at) tree[at] += 1;
    }
    return index;
}

static long long seed = 3109;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void shuffled(long long *perm, long n) {
    for (long i = 0; i < n; i++) perm[i] = i + 1;
    for (long i = n - 1; i > 0; i--) {
        long long high = next_random();
        long long low = next_random();
        long j = (high * 32768 + low) % (i + 1);
        long long t = perm[i];
        perm[i] = perm[j];
        perm[j] = t;
    }
}

int main(void) {
    const int count = 8;
    const long n = 200000;
    long long *cases = malloc(sizeof(long long) * count * n);
    for (int c = 0; c < count; c++) shuffled(cases + (long)c * n, n);
    long long *factorial = malloc(sizeof(long long) * (n + 1));
    long long *tree = malloc(sizeof(long long) * (n + 1));
    long long check = 0;
    for (int c = 0; c < count; c++)
        check = (check * 31 + get_permutation_index(cases + (long)c * n, n, factorial, tree)) % 1000000007;
    printf("%d permutations of %ld values: checksum %lld\n", count, n, check);
    free(tree);
    free(factorial);
    free(cases);
    return 0;
}
