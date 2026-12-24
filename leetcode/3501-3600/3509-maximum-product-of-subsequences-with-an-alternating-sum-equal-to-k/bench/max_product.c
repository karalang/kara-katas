/* LeetCode #3509 bench -- C: the star arm (a DP
 * over products whose states are bitsets of
 * alternating sums, sentinel bucket for
 * products over limit) on 60 random cases of
 * 150 values in 0..=12 with k in -100..=100 and
 * limit 5000 from the LCG (seed 3509; per case
 * the 150 values are drawn first, then k).
 * Generation is inside the timed region. The
 * checksum folds in each answer + 1, so -1 and
 * 0 fold differently. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_LIMIT 5000
#define MAX_WORDS 29 /* bound 900: bits 0..1800 */

static unsigned long long dp[(MAX_LIMIT + 2) * 2 * MAX_WORDS];
static unsigned char reach[MAX_LIMIT + 2];
static long long products[MAX_LIMIT + 2];
static long long pending[MAX_LIMIT + 2];
static unsigned long long src0[MAX_WORDS];
static unsigned long long src1[MAX_WORDS];

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long max_product(const long long *nums, long long n,
                             long long k, long long limit) {
    long long bound = 12 * ((n + 1) / 2);
    if (k > bound || k < -bound)
        return -1;
    long long sent = limit + 1;
    long long words = (2 * bound + 64) / 64;
    memset(dp, 0,
           sizeof(unsigned long long) * (limit + 2) * 2 * words);
    memset(reach, 0, limit + 2);
    long long nproducts = 0;
    for (long long i = 0; i < n; i++) {
        long long x = nums[i];
        /* Sums after i + 1 elements lie within
         * span of 0, i.e. bit positions bound - span
         * to bound + span: only those words move. */
        long long span = 12 * ((i + 2) / 2);
        long long lo = (bound - span) / 64;
        long long hi = (bound + span) / 64;
        long long npending = 0;
        if (x == 0) {
            for (long long w = lo; w <= hi; w++) {
                src0[w] = 0;
                src1[w] = 0;
            }
            for (long long j = 0; j < nproducts; j++) {
                long long base = products[j] * 2 * words;
                for (long long w = lo; w <= hi; w++) {
                    src0[w] |= dp[base + w];
                    src1[w] |= dp[base + words + w];
                }
            }
            for (long long w = lo; w <= hi; w++) {
                dp[w] |= src1[w];
                dp[words + w] |= src0[w];
            }
            if (!reach[0]) {
                reach[0] = 1;
                pending[npending++] = 0;
            }
        } else {
            for (long long idx = nproducts - 1; idx >= 0; idx--) {
                long long p = products[idx];
                long long q = p * x;
                if (q > limit)
                    q = sent;
                long long base = p * 2 * words;
                for (long long w = lo; w <= hi; w++) {
                    src0[w] = dp[base + w];
                    src1[w] = dp[base + words + w];
                }
                long long dst = q * 2 * words;
                for (long long w = lo; w <= hi; w++) {
                    /* par 0, take x: sum += x, par 1 */
                    unsigned long long up = src0[w] << x;
                    if (w > lo)
                        up |= src0[w - 1] >> (64 - x);
                    dp[dst + words + w] |= up;
                    /* par 1, take x: sum -= x, par 0 */
                    unsigned long long down = src1[w] >> x;
                    if (w < hi)
                        down |= src1[w + 1] << (64 - x);
                    dp[dst + w] |= down;
                }
                if (!reach[q]) {
                    reach[q] = 1;
                    pending[npending++] = q;
                }
            }
        }
        /* Start a fresh subsequence [x]. */
        long long p0 = x;
        if (p0 > limit)
            p0 = sent;
        long long pos = x + bound;
        long long cell = (p0 * 2 + 1) * words + pos / 64;
        dp[cell] |= 1ULL << (pos % 64);
        if (!reach[p0]) {
            reach[p0] = 1;
            pending[npending++] = p0;
        }
        if (npending > 0) {
            for (long long j = 0; j < npending; j++)
                products[nproducts++] = pending[j];
            qsort(products, nproducts, sizeof(long long), cmp_ll);
        }
    }
    long long pos = k + bound;
    long long word = pos / 64;
    unsigned long long bit = 1ULL << (pos % 64);
    for (long long p = limit; p >= 0; p--) {
        if (reach[p]
            && ((dp[p * 2 * words + word] & bit) != 0
                || (dp[(p * 2 + 1) * words + word] & bit) != 0))
            return p;
    }
    return -1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3509;
    long long check = 0;
    long long nums[150];
    for (int c = 0; c < 60; c++) {
        for (int i = 0; i < 150; i++)
            nums[i] = next_random(&seed) % 13;
        long long k = next_random(&seed) % 201 - 100;
        long long got = max_product(nums, 150, k, 5000);
        check = (check * 131 + (got + 1)) % 1000000007;
    }
    printf("60 random cases: checksum %lld\n", check);
    return 0;
}
