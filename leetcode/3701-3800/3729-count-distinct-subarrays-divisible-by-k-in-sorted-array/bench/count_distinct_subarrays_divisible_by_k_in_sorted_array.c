/* Bench for LeetCode #3729: the star arm on
 * 20000 cases generated in the loop, each a
 * non-descending array of length 64 (first
 * value 1..5, each later value up by 0..2,
 * so equal-value runs are common) with k in
 * 1..16 drawn after the array, from the LCG
 * seeded 3729 (state = (state * 1103515245
 * + 12345) % 2147483648, draw = state /
 * 65536), continuing across cases. Each
 * case runs prefix-remainder frequencies
 * plus the run correction; generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) = ((check *
 * 131 + ans) % 1000000007 + 1000000007) %
 * 1000000007 and prints "20000 cases:
 * checksum N". */

#include <stdio.h>
#include <string.h>

/* Bench k <= 16, so at most 16 distinct
 * remainders share this table. */
#define TABLE 128

static long long table_keys[TABLE];
static long long table_counts[TABLE];
static unsigned char table_used[TABLE];

static long long *count_slot(long long rem) {
    unsigned long long h =
        (unsigned long long)(rem * 2654435761LL)
        & (TABLE - 1);
    while (table_used[h]
            && table_keys[h] != rem)
        h = (h + 1) & (TABLE - 1);
    if (!table_used[h]) {
        table_used[h] = 1;
        table_keys[h] = rem;
        table_counts[h] = 0;
    }
    return &table_counts[h];
}

static long long num_good_subarrays(
        const long long *nums, long long n,
        long long k) {
    memset(table_used, 0, sizeof(table_used));
    *count_slot(0) = 1;
    long long rem = 0;
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        rem = (rem + nums[i] % k) % k;
        long long *slot = count_slot(rem);
        ans += *slot;
        *slot += 1;
    }
    long long i = 0;
    while (i < n) {
        long long j = i + 1;
        while (j < n && nums[j] == nums[i])
            j += 1;
        long long m = j - i;
        for (long long h = 1; h <= m; h++) {
            if ((h % k) * (nums[i] % k) % k == 0)
                ans -= m - h;
        }
        i = j;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3729;
    long long check = 0;
    for (int c = 0; c < 20000; c++) {
        long long nums[64];
        long long v = 1 + next_random(&seed) % 5;
        nums[0] = v;
        for (int t = 1; t < 64; t++) {
            v += next_random(&seed) % 3;
            nums[t] = v;
        }
        long long k = 1 + next_random(&seed) % 16;
        check = ((check * 131
            + num_good_subarrays(nums, 64, k))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}
