/* LeetCode #2464 bench -- C: the star arm (DP from the
   right with a prime-factor last-occurrence table) on 400
   random cases from the LCG: 1..1000 elements each, values
   1..32768 (the LCG output range, shifted by one). The
   arrays live in fixed buffers where the others allocate a
   vector per case. */
#include <stdio.h>

static long long valid_subarray_split(const long long *nums, long long n) {
    if (n == 0) return 0;
    long long max_v = 0;
    for (long long i = 0; i < n; i++) {
        if (nums[i] > max_v) max_v = nums[i];
    }
    long long inf = n + 1;
    static long long best_for_prime[32769];
    static long long f[1001];
    for (long long p = 0; p <= max_v; p++) best_for_prime[p] = inf;
    for (long long i = 0; i <= n; i++) f[i] = inf;
    f[n] = 0;
    for (long long i = n - 1; i >= 0; i--) {
        long long factors[16];
        long long nf = 0;
        long long rest = nums[i];
        long long d = 2;
        while (d * d <= rest) {
            if (rest % d == 0) {
                factors[nf++] = d;
                while (rest % d == 0) rest /= d;
            }
            d = (d == 2) ? 3 : d + 2;
        }
        if (rest > 1) factors[nf++] = rest;
        long long rest_best = (nums[i] > 1) ? f[i + 1] : inf;
        for (long long k = 0; k < nf; k++) {
            if (best_for_prime[factors[k]] < rest_best) {
                rest_best = best_for_prime[factors[k]];
            }
        }
        if (rest_best <= n) f[i] = rest_best + 1;
        for (long long k = 0; k < nf; k++) {
            if (f[i + 1] < best_for_prime[factors[k]]) {
                best_for_prime[factors[k]] = f[i + 1];
            }
        }
    }
    return (f[0] > n) ? -1 : f[0];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2464;
    long long check = 0;
    for (int c = 0; c < 400; c++) {
        long long n = 1 + next_random(&seed) % 1000;
        long long nums[1000];
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed);
        }
        long long got = valid_subarray_split(nums, n);
        check = (check * 131 + got + 2) % 1000000007;
    }
    printf("400 random cases: checksum %lld\n", check);
    return 0;
}
