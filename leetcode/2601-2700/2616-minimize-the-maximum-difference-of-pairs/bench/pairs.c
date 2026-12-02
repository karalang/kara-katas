// LeetCode #2616: Minimize the Maximum Difference of Pairs -- the ★ arm in
// C, benched: sorted with qsort, the limit binary-searched, the pairs
// within it counted greedily over neighbours, and the same workload as
// pairs.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 20000

static int64_t seed = 2616;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t pairs_within(const int64_t *s, int64_t n, int64_t limit) {
    int64_t pairs = 0, i = 1;
    while (i < n) {
        if (s[i] - s[i - 1] <= limit) {
            pairs++;
            i += 2;
        } else {
            i++;
        }
    }
    return pairs;
}

static int64_t minimize_max(const int64_t *nums, int64_t n, int64_t p) {
    static int64_t s[N];
    memcpy(s, nums, n * sizeof(int64_t));
    qsort(s, n, sizeof(int64_t), cmp);
    int64_t lo = 0, hi = s[n - 1] - s[0];
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (pairs_within(s, n, mid) >= p) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

int main(void) {
    static int64_t nums[N];
    for (int64_t i = 0; i < N; i++) nums[i] = wide() % 1000000000;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 600; pass++) {
        for (int j = 0; j < 100; j++) {
            int64_t at = wide() % N;
            nums[at] = wide() % 1000000000;
        }
        int64_t p = wide() % (N / 2 + 1);
        check = (check * 31 + minimize_max(nums, N, p) % 1000000007 + pass) % 1000000007;
    }
    printf("600 passes over 20000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
