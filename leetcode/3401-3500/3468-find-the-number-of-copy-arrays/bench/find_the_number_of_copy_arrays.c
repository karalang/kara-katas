// LeetCode #3468 bench -- C: the star arm (the feasible
// shifts are the intersection of the per-bound shift
// intervals, folded to its two ends) on 10 random cases
// of n = 100000 (the constraint maximum) from the LCG.
// Each case draws a slack base in 0..49999, then per
// position an original value near 5 * 10^8 and a bound
// around it with slack base + 0..99 on each side, so
// the answer is about twice the base. The bounds are
// kept in two flat arrays, blo and bhi, rather than an
// array of pairs. The checksum folds in each answer.
#include <stdio.h>

#define N 100000

static long long count_arrays(const long long *original,
                              const long long *blo,
                              const long long *bhi) {
    long long lo = -1000000000000LL;
    long long hi = 1000000000000LL;
    for (int i = 0; i < N; i++) {
        if (blo[i] - original[i] > lo) lo = blo[i] - original[i];
        if (bhi[i] - original[i] < hi) hi = bhi[i] - original[i];
    }
    long long answer = hi - lo + 1;
    return answer > 0 ? answer : 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long original[N];
    static long long blo[N];
    static long long bhi[N];
    long long seed = 3468;
    long long check = 0;
    for (int c = 0; c < 10; c++) {
        long long base = next_random(&seed) % 50000;
        for (int i = 0; i < N; i++) {
            long long x = 500000000 + next_random(&seed) % 1000000;
            original[i] = x;
            long long a = base + next_random(&seed) % 100;
            long long d = base + next_random(&seed) % 100;
            blo[i] = x - a;
            bhi[i] = x + d;
        }
        check = (check * 131 + count_arrays(original, blo, bhi)) % 1000000007;
    }
    printf("10 random cases: checksum %lld\n", check);
    return 0;
}
