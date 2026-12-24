// LeetCode #3398 bench -- C: the star arm (binary
// search the answer; a run of length L costs L / (k + 1)
// flips for k > 1, and k = 1 costs the smaller alternating
// mismatch count) on 200 random binary strings from the
// LCG: 20000..25000 bits, one eighth of them '1' so runs
// are long, with numOps = n / 20. The checksum folds in
// each answer. Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long flips_needed(const unsigned char *bits, long long n,
                              long long k, long long cap) {
    if (k == 1) {
        long long mismatches = 0;
        for (long long i = 0; i < n; i++) {
            if (bits[i] != i % 2) {
                mismatches++;
            }
        }
        long long other = n - mismatches;
        return mismatches < other ? mismatches : other;
    }
    long long total = 0;
    long long run = 0;
    long long prev = -1;
    for (long long i = 0; i < n; i++) {
        long long bit = bits[i];
        if (bit == prev) {
            run++;
        } else {
            total += run / (k + 1);
            if (total > cap) {
                return total;
            }
            prev = bit;
            run = 1;
        }
    }
    return total + run / (k + 1);
}

static long long min_length(const unsigned char *bits, long long n,
                            long long num_ops) {
    if (n == 0) {
        return 0;
    }
    long long lo = 1;
    long long hi = n;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (flips_needed(bits, n, mid, num_ops) <= num_ops) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    return lo;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3398;
    long long check = 0;
    unsigned char *bits = malloc(25000);
    for (int c = 0; c < 200; c++) {
        long long n = 20000 + next_random(&seed) % 5001;
        for (long long i = 0; i < n; i++) {
            bits[i] = next_random(&seed) % 8 == 0 ? 1 : 0;
        }
        check = (check * 131 + min_length(bits, n, n / 20)) % 1000000007;
    }
    free(bits);
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
