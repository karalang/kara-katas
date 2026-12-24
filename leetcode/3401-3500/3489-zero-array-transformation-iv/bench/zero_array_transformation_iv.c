// LeetCode #3489 bench -- C: the star arm (one
// subset-sum bitset per index, bits |= bits << val
// per covering query, first prefix whose target
// bits are all set) on 200 random instances of
// n = 10 values in 900..=1000 with q = 1000 queries
// (l in 0..2, r in 7..9, val in 1..=10;
// wide ranges so edge indices are covered often
// enough to reach values near 1000) from the LCG
// (seed 3489).
// Generation is inside the timed region. The
// checksum folds in each answer (plus one, for -1).
#include <stdio.h>
#include <string.h>

#define N 10
#define Q 1000
#define WORDS 16

static long long nums[N];
static long long queries[Q][3];
static unsigned long long bits[N][WORDS];
static int words[N];

static int all_reached(void) {
    for (int i = 0; i < N; i++) {
        if (((bits[i][nums[i] / 64] >> (nums[i] % 64)) & 1ULL) == 0)
            return 0;
    }
    return 1;
}

static long long min_zero_array(void) {
    memset(bits, 0, sizeof bits);
    for (int i = 0; i < N; i++) {
        words[i] = (int)((nums[i] + 64) / 64);
        bits[i][0] = 1ULL;
    }
    if (all_reached()) return 0;
    for (int qi = 0; qi < Q; qi++) {
        long long l = queries[qi][0];
        long long r = queries[qi][1];
        long long val = queries[qi][2];
        for (long long i = l; i <= r; i++) {
            for (int w = words[i] - 1; w >= 0; w--) {
                unsigned long long shifted = bits[i][w] << val;
                if (w > 0)
                    shifted |= bits[i][w - 1] >> (64 - val);
                bits[i][w] |= shifted;
            }
            long long excess = (long long)words[i] * 64 - (nums[i] + 1);
            if (excess > 0)
                bits[i][words[i] - 1] &= (1ULL << (64 - excess)) - 1ULL;
        }
        if (all_reached()) return qi + 1;
    }
    return -1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3489;
    long long check = 0;
    for (int c = 0; c < 200; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = 900 + next_random(&seed) % 101;
        for (int i = 0; i < Q; i++) {
            long long l = next_random(&seed) % 3;
            long long r = 7 + next_random(&seed) % 3;
            long long val = 1 + next_random(&seed) % 10;
            queries[i][0] = l;
            queries[i][1] = r;
            queries[i][2] = val;
        }
        check = (check * 131 + min_zero_array() + 1) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
