// LeetCode #3452 bench -- C: the star arm (mark the losers of
// each distance-k pair in one pass over the shifted views --
// nums[i] against nums[i+k] for i in 0..n-k -- then sum the
// unmarked) on 2000 random arrays from the LCG: 8000..12000
// values in 0..999, k in 1..floor(n / 2). The checksum folds in
// each case's answer. The marking array is malloc'd per case,
// as the other implementations allocate theirs.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long sum_of_good_numbers(const long long *nums, long long n,
                                     long long k) {
    if (k >= n) {
        long long total = 0;
        for (long long i = 0; i < n; i++) total += nums[i];
        return total;
    }
    char *bad = malloc(n);
    memset(bad, 0, n);
    for (long long i = 0; i < n - k; i++) {
        long long a = nums[i];
        long long b = nums[i + k];
        if (a <= b) bad[i] = 1;
        if (b <= a) bad[i + k] = 1;
    }
    long long total = 0;
    for (long long i = 0; i < n; i++) {
        if (!bad[i]) total += nums[i];
    }
    free(bad);
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3452;
    long long check = 0;
    long long *nums = malloc(12000 * sizeof(long long));
    for (int c = 0; c < 2000; c++) {
        long long n = 8000 + next_random(&seed) % 4001;
        long long k = 1 + next_random(&seed) % (n / 2);
        for (long long i = 0; i < n; i++) {
            nums[i] = next_random(&seed) % 1000;
        }
        check = (check * 131 + sum_of_good_numbers(nums, n, k)) % 1000000007;
    }
    free(nums);
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}
