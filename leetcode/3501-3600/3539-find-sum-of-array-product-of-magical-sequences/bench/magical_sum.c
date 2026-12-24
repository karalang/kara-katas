// LeetCode #3539 bench -- C: the star arm
// (iterative DP over index positions
// with used / bits / carry state,
// Pascal binomial coefficients and
// repeated-multiplication powers) on 16
// cases at the constraint maximum
// m = 30, n = 50, with k in 12..=18
// drawn per case. Each case draws k
// first, then 50 values in 1..=10^8
// from the LCG (seed 3539, two draws
// per value). Generation is inside the
// timed region. The checksum folds in
// every answer as
// check = (check * 131 + x) % 1000000007.
// The DP tables are flat static arrays
// sized for m = 30 instead of the other
// mirrors' heap vectors; the state
// loops and LCG draws are identical.
#include <stdio.h>
#include <string.h>

#define MOD 1000000007LL

static long long comb[31 * 31];
static long long wgt[31 * 31];
static long long dp[31 * 31 * 16];
static long long nd[31 * 31 * 16];

static long long magical_sum(long long m, long long k,
                             const long long *nums,
                             long long n) {
    if (m < 0 || k < 0 || k > m) return 0;
    if (m == 0) return 1;
    long long width = m + 1;
    for (long long a = 0; a < width; a++) {
        comb[a * width] = 1;
        comb[a * width + a] = 1;
        for (long long b = 1; b < a; b++) {
            long long s =
                comb[(a - 1) * width + b - 1] +
                comb[(a - 1) * width + b];
            comb[a * width + b] =
                s >= MOD ? s - MOD : s;
        }
    }
    long long tdim = m / 2 + 1;
    long long size = width * (k + 1) * tdim;
    memset(dp, 0, sizeof(long long) * (size_t)size);
    dp[0] = 1;
    long long positions = n;
    long long rest = m;
    while (rest > 0) {
        positions++;
        rest /= 2;
    }
    for (long long pos = 0; pos < positions; pos++) {
        memset(nd, 0,
               sizeof(long long) * (size_t)size);
        long long pw[31];
        for (long long c = 0; c < width; c++)
            pw[c] = 1;
        if (pos < n) {
            for (long long c = 1; c < width; c++)
                pw[c] = pw[c - 1] *
                        (nums[pos] % MOD) % MOD;
        }
        for (long long used = 0; used < width;
             used++) {
            for (long long c = 0;
                 c < width - used; c++) {
                wgt[used * width + c] =
                    comb[(used + c) * width + c] *
                    pw[c] % MOD;
            }
        }
        for (long long used = 0; used < width;
             used++) {
            long long max_c = pos < n ? m - used : 0;
            long long bmax = k < used ? k : used;
            for (long long bits = 0; bits <= bmax;
                 bits++) {
                long long tmax = m / 2 < used - bits
                                     ? m / 2
                                     : used - bits;
                for (long long carry = 0;
                     carry <= tmax; carry++) {
                    long long v =
                        dp[(used * (k + 1) + bits) *
                               tdim +
                           carry];
                    if (v == 0) continue;
                    for (long long c = 0;
                         c <= max_c; c++) {
                        long long tot = c + carry;
                        long long nbits =
                            bits + tot % 2;
                        if (nbits > k) continue;
                        long long id =
                            ((used + c) * (k + 1) +
                             nbits) *
                                tdim +
                            tot / 2;
                        long long nv =
                            nd[id] +
                            v * wgt[used * width + c] %
                                MOD;
                        nd[id] =
                            nv >= MOD ? nv - MOD : nv;
                    }
                }
            }
        }
        memcpy(dp, nd,
               sizeof(long long) * (size_t)size);
    }
    return dp[(m * (k + 1) + k) * tdim];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345) %
            2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3539;
    long long check = 0;
    for (int tc = 0; tc < 16; tc++) {
        long long k = 12 + next_random(&seed) % 7;
        long long nums[50];
        for (int i = 0; i < 50; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            nums[i] =
                1 + (hi * 32768 + lo) % 100000000;
        }
        check = (check * 131 +
                 magical_sum(30, k, nums, 50)) %
                MOD;
    }
    printf("16 cases: checksum %lld\n", check);
    return 0;
}
