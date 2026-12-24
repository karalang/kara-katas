// LeetCode #3395 bench -- C: the star arm (fix the middle,
// sweep pair counts over compressed values) on 40 random
// arrays from the LCG: 8000..12000 values over 0..7, so
// eight distinct values and the per-middle frequency scan is
// the work. The checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

static const long long MOD = 1000000007LL;

static long long choose2(long long x) { return x * (x - 1) / 2; }

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long subsequences_with_middle_mode(const long long *nums, long long n) {
    if (n < 5) return 0;
    long long *vals = malloc(sizeof(long long) * (size_t)n);
    long long *codes = malloc(sizeof(long long) * (size_t)n);
    for (long long i = 0; i < n; i++) vals[i] = nums[i];
    qsort(vals, (size_t)n, sizeof(long long), cmp_ll);
    long long d = 0;
    for (long long i = 0; i < n; i++) {
        if (i == 0 || vals[i] != vals[d - 1]) vals[d++] = vals[i];
    }
    for (long long i = 0; i < n; i++) {
        long long lo = 0, hi = d;
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            if (vals[mid] < nums[i]) lo = mid + 1;
            else hi = mid;
        }
        codes[i] = lo;
    }
    long long *left = calloc((size_t)d, sizeof(long long));
    long long *right = calloc((size_t)d, sizeof(long long));
    for (long long i = 0; i < 2; i++) left[codes[i]]++;
    for (long long i = 3; i < n; i++) right[codes[i]]++;
    long long ans = 0;
    for (long long i = 2; i < n - 2; i++) {
        long long a = codes[i];
        long long la = left[a];
        long long ra = right[a];
        long long lo = i - la;
        long long ro = n - 1 - i - ra;
        long long left_sq = 0, right_sq = 0;
        for (long long v = 0; v < d; v++) {
            if (v != a) {
                left_sq += left[v] * left[v];
                right_sq += right[v] * right[v];
            }
        }
        long long left_pairs = (lo * lo - left_sq) / 2;
        long long right_pairs = (ro * ro - right_sq) / 2;
        long long triple_left = 0, triple_right = 0;
        for (long long v = 0; v < d; v++) {
            if (v != a) {
                triple_left += left[v] * (right_pairs - right[v] * (ro - right[v]));
                triple_right += right[v] * (left_pairs - left[v] * (lo - left[v]));
            }
        }
        long long cur = choose2(i) * choose2(n - 1 - i)
            - choose2(lo) * choose2(ro)
            - la * lo * choose2(ro)
            - choose2(lo) * ra * ro
            + la * triple_left
            + ra * triple_right;
        ans = (ans + cur) % MOD;
        left[a]++;
        right[codes[i + 1]]--;
    }
    free(vals);
    free(codes);
    free(left);
    free(right);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3395;
    long long check = 0;
    long long *nums = malloc(sizeof(long long) * 12000);
    for (int c = 0; c < 40; c++) {
        long long n = 8000 + next_random(&seed) % 4001;
        for (long long i = 0; i < n; i++) {
            nums[i] = next_random(&seed) % 8;
        }
        check = (check * 131 + subsequences_with_middle_mode(nums, n)) % 1000000007;
    }
    free(nums);
    printf("40 random cases: checksum %lld\n", check);
    return 0;
}
