/* Bench for LeetCode #3712: the star arm
 * on 2000 cases generated in the loop, each
 * 2000 values uniform in 1..100 and a k in
 * 1..10 drawn after the values, from the
 * LCG seeded 3712 (state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536), continuing across cases.
 * Each case counts frequencies in a hash
 * map and sums value * freq over
 * frequencies divisible by k; generation
 * is inside the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * (check * 131 + ans) % 1000000007 and
 * prints "2000 cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define N 2000
#define TABLE 8192

static long long table_keys[TABLE];
static long long table_counts[TABLE];
static unsigned char table_used[TABLE];

static long long sum_divisible_by_k(
        long long *nums, long long k) {
    if (k <= 0) return 0;
    memset(table_used, 0, sizeof(table_used));
    for (int i = 0; i < N; i++) {
        long long x = nums[i];
        unsigned long long h =
            (unsigned long long)(x * 2654435761LL)
            & (TABLE - 1);
        while (table_used[h]
                && table_keys[h] != x)
            h = (h + 1) & (TABLE - 1);
        if (!table_used[h]) {
            table_used[h] = 1;
            table_keys[h] = x;
            table_counts[h] = 0;
        }
        table_counts[h] += 1;
    }
    long long ans = 0;
    for (int i = 0; i < TABLE; i++) {
        if (table_used[i]
                && table_counts[i] % k == 0)
            ans += table_keys[i]
                * table_counts[i];
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3712;
    long long check = 0;
    static long long nums[N];
    for (int c = 0; c < 2000; c++) {
        for (int t = 0; t < N; t++)
            nums[t] = 1 + next_random(&seed) % 100;
        long long k = 1 + next_random(&seed) % 10;
        check = (check * 131
            + sum_divisible_by_k(nums, k))
            % 1000000007LL;
    }
    printf("2000 cases: checksum %lld\n", check);
    return 0;
}
