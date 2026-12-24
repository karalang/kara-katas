// LeetCode #3513 bench -- C: the star arm
// (the closed form in n alone: n for n <= 2,
// else the smallest power of two above n, via
// __builtin_clzll) on 200000 cases whose
// lengths n are drawn from 1..=100000 from the
// LCG (seed 3513; each length combining two
// LCG outputs, since one output spans only
// 0..32767). The permutation 1..=n is implied
// by n and no array is constructed, so the
// bench measures the closed form over n
// values plus generation and the checksum
// fold, which are comparable shares.
// Generation is inside the timed region. The
// checksum folds in each answer.
#include <stdio.h>

static long long unique_xor_triplets(long long n) {
    if (n <= 2)
        return n;
    return 1LL << (64 - __builtin_clzll((unsigned long long)n));
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long next_n(long long *seed) {
    return 1 + (next_random(seed) * 32768
                + next_random(seed)) % 100000;
}

int main(void) {
    long long seed = 3513;
    long long check = 0;
    for (int c = 0; c < 200000; c++) {
        long long got = unique_xor_triplets(next_n(&seed));
        check = (check * 131 + got) % 1000000007;
    }
    printf("200000 random cases: checksum %lld\n", check);
    return 0;
}
