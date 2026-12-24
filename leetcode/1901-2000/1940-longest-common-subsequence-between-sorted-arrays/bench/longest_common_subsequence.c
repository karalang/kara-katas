// LeetCode #1940 bench -- C: the star arm (k-way pointers) on
// 30 rounds of 8 sorted arrays over the candidates 0..20000: every
// 10th value is planted in all 8 arrays and each other candidate is
// kept when its LCG draw is even, so each array holds about 11000
// values and the common subsequence holds the 2000 planted values
// plus whatever filler all 8 arrays happened to keep. Each round's
// result (length, then elements) folds into the checksum.
#include <stdio.h>

#define K 8
#define RANGE 20000

static long long arrays[K][RANGE];
static long long lens[K];
static long long result[RANGE];

static long long longest_common_subsequence(void) {
    long long ptr[K] = {0};
    long long out = 0;
    for (;;) {
        long long top = 0;
        int started = 0;
        for (int i = 0; i < K; i++) {
            if (ptr[i] >= lens[i]) return out;
            long long head = arrays[i][ptr[i]];
            if (!started || head > top) top = head;
            started = 1;
        }
        int all_equal = 1;
        for (int i = 0; i < K; i++) {
            if (arrays[i][ptr[i]] < top) {
                ptr[i]++;
                all_equal = 0;
            }
        }
        if (all_equal) {
            result[out++] = top;
            for (int i = 0; i < K; i++) ptr[i]++;
        }
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 1940;
    long long check = 0;
    for (int round = 0; round < 30; round++) {
        for (int i = 0; i < K; i++) {
            long long n = 0;
            for (long long v = 0; v < RANGE; v++) {
                long long r = next_random(&seed);
                if (v % 10 == 0 || r % 2 == 0) arrays[i][n++] = v;
            }
            lens[i] = n;
        }
        long long got = longest_common_subsequence();
        check = (check * 131 + got) % 1000000007;
        for (long long i = 0; i < got; i++) {
            check = (check * 131 + result[i]) % 1000000007;
        }
    }
    printf("30 rounds of 8 sorted arrays over 0..20000: checksum %lld\n", check);
    return 0;
}
