// LeetCode #3399 bench -- C: the star arm (binary search
// the limit; a run of length L needs L / (m + 1) flips
// for m >= 2, and m == 1 costs the cheaper alternating
// pattern; runs collected in one scan) on 200 binary
// strings of 20000 chars from the LCG, each next char
// flipping with probability 1/3 so
// runs average 3 long, numOps 0..1999. The checksum folds
// in each answer. Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static int feasible(const long long *runs, long long nruns,
                    long long alt_flips, long long num_ops,
                    long long limit) {
    if (limit == 1) {
        return alt_flips <= num_ops;
    }
    long long needed = 0;
    for (long long i = 0; i < nruns; i++) {
        needed += runs[i] / (limit + 1);
        if (needed > num_ops) {
            return 0;
        }
    }
    return 1;
}

static long long min_length(const char *s, long long n,
                            long long num_ops,
                            long long *runs) {
    if (n == 0) {
        return 0;
    }
    long long nruns = 0;
    long long run = 1;
    for (long long i = 1; i < n; i++) {
        if (s[i] == s[i - 1]) {
            run++;
        } else {
            runs[nruns++] = run;
            run = 1;
        }
    }
    runs[nruns++] = run;
    long long alt_flips = 0;
    for (long long i = 0; i < n; i++) {
        if (s[i] - '0' != i % 2) {
            alt_flips++;
        }
    }
    if (alt_flips > n - alt_flips) {
        alt_flips = n - alt_flips;
    }
    long long lo = 1, hi = n;
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (feasible(runs, nruns, alt_flips, num_ops, mid)) {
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
    long long seed = 3399;
    long long check = 0;
    char *s = malloc(20000);
    long long *runs = malloc(20000 * sizeof(long long));
    for (int c = 0; c < 200; c++) {
        long long num_ops = next_random(&seed) % 2000;
        long long bit = next_random(&seed) % 2;
        s[0] = (char)('0' + bit);
        for (long long i = 1; i < 20000; i++) {
            if (next_random(&seed) % 3 == 0) {
                bit = 1 - bit;
            }
            s[i] = (char)('0' + bit);
        }
        check = (check * 131 + min_length(s, 20000, num_ops, runs)) %
                1000000007;
    }
    free(s);
    free(runs);
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
