// LeetCode #3416 bench -- C: the star arm (fix the middle,
// sweep aggregate sums over compressed values) on 10 random
// arrays from the LCG: 80000..100000 values over 0..7, so
// eight distinct values at the constraint scale and the O(n)
// sweep is the work. The checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

static const long long MOD = 1000000007LL;

static long long choose2(long long x) { return x * (x - 1) / 2; }

static long long mul_mod(long long a, long long b) {
    return (a % MOD) * (b % MOD) % MOD;
}

static long long sub_mod(long long a, long long b) {
    return (a - b + MOD) % MOD;
}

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
    /* Aggregate sums over all values: pp/ss/ps/pss/spp for
       sum left^2, sum right^2, sum left*right,
       sum left*right^2 and sum left^2*right. */
    long long pp = 0, ss = 0, ps = 0, pss = 0, spp = 0;
    for (long long v = 0; v < d; v++) {
        pp += left[v] * left[v];
        ss += right[v] * right[v];
        ps += left[v] * right[v];
        pss += left[v] * right[v] * right[v];
        spp += left[v] * left[v] * right[v];
    }
    long long ans = 0;
    for (long long i = 2; i < n - 2; i++) {
        long long a = codes[i];
        long long la = left[a];
        long long ra = right[a];
        long long lo = i - la;
        long long ro = n - 1 - i - ra;
        long long left_pairs = (lo * lo - (pp - la * la)) / 2;
        long long right_pairs = (ro * ro - (ss - ra * ra)) / 2;
        long long triple_left =
            lo * right_pairs - ro * (ps - la * ra) + (pss - la * ra * ra);
        long long triple_right =
            ro * left_pairs - lo * (ps - la * ra) + (spp - la * la * ra);
        long long cur = mul_mod(choose2(i), choose2(n - 1 - i));
        cur = sub_mod(cur, mul_mod(choose2(lo), choose2(ro)));
        cur = sub_mod(cur, mul_mod(mul_mod(la, lo), choose2(ro)));
        cur = sub_mod(cur, mul_mod(mul_mod(choose2(lo), ra), ro));
        cur = (cur + mul_mod(la, triple_left)) % MOD;
        cur = (cur + mul_mod(ra, triple_right)) % MOD;
        ans = (ans + cur) % MOD;
        /* codes[i] joins the left side, then codes[i + 1]
           leaves the right side; the aggregate updates run in
           sequence, so they compose when the codes agree. */
        long long l = left[a], r = right[a];
        pp += 2 * l + 1;
        ps += r;
        pss += r * r;
        spp += (2 * l + 1) * r;
        left[a]++;
        long long b = codes[i + 1];
        l = left[b];
        r = right[b];
        ss += -2 * r + 1;
        ps -= l;
        pss += l * (-2 * r + 1);
        spp -= l * l;
        right[b]--;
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
    long long seed = 3416;
    long long check = 0;
    long long *nums = malloc(sizeof(long long) * 100000);
    for (int c = 0; c < 10; c++) {
        long long n = 80000 + next_random(&seed) % 20001;
        for (long long i = 0; i < n; i++) {
            nums[i] = next_random(&seed) % 8;
        }
        check = (check * 131 + subsequences_with_middle_mode(nums, n)) % 1000000007;
    }
    free(nums);
    printf("10 random cases: checksum %lld\n", check);
    return 0;
}
