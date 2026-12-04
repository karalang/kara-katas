// LeetCode #3357 -- the bench in C, the ★ arm: a binary search on the
// answer d, with fill-in values x = lo + d and y = hi - d, and each run
// of missing values checked against its ends.
#include <stdint.h>
#include <stdio.h>

#define ARRAYS 4
#define N 100000

static int64_t absd(int64_t v) { return v < 0 ? -v : v; }

static int fits(const int64_t *nums, int64_t n, int64_t d) {
    int64_t lo = INT64_MAX;
    int64_t hi = INT64_MIN;
    for (int64_t i = 0; i < n; i++) {
        if (nums[i] == -1) {
            continue;
        }
        if (i > 0 && nums[i - 1] != -1 && absd(nums[i] - nums[i - 1]) > d) {
            return 0;
        }
        if ((i > 0 && nums[i - 1] == -1) || (i + 1 < n && nums[i + 1] == -1)) {
            if (nums[i] < lo) lo = nums[i];
            if (nums[i] > hi) hi = nums[i];
        }
    }
    if (lo > hi) {
        return 1;
    }
    int64_t x = lo + d;
    int64_t y = hi - d > x ? hi - d : x;
    int64_t i = 0;
    while (i < n) {
        if (nums[i] != -1) {
            i++;
            continue;
        }
        int64_t start = i;
        while (i < n && nums[i] == -1) {
            i++;
        }
        int64_t ends[2];
        int count = 0;
        if (start > 0) ends[count++] = nums[start - 1];
        if (i < n) ends[count++] = nums[i];
        int one = 0;
        int64_t cs[2] = {x, y};
        for (int c = 0; c < 2 && !one; c++) {
            int all = 1;
            for (int e = 0; e < count; e++) {
                if (absd(ends[e] - cs[c]) > d) all = 0;
            }
            one = all;
        }
        if (one) {
            continue;
        }
        if (count == 2 && i - start >= 2 && y - x <= d) {
            int64_t a = ends[0], b = ends[1];
            if ((absd(a - x) <= d && absd(b - y) <= d) || (absd(a - y) <= d && absd(b - x) <= d)) {
                continue;
            }
        }
        return 0;
    }
    return 1;
}

static int64_t min_difference(const int64_t *nums, int64_t n) {
    int64_t lo = 0, hi = 1000000000;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (fits(nums, n, mid)) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    return lo;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 4 arrays of 10^5 values, the constraints' most, all drawn before any
    // is answered: a walk that steps by up to 1000 either way from 5 * 10^8,
    // with about one in three missing
    int64_t seed = 3357;
    static int64_t arrays[ARRAYS][N];
    for (int j = 0; j < ARRAYS; j++) {
        int64_t level = 500000000;
        for (int i = 0; i < N; i++) {
            level += next_random(&seed) % 2001 - 1000;
            arrays[j][i] = next_random(&seed) % 3 == 0 ? -1 : level;
        }
    }
    int64_t total = 0, check = 0;
    for (int j = 0; j < ARRAYS; j++) {
        int64_t got = min_difference(arrays[j], N);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("%d arrays of %d values: sum %lld, checksum %lld\n", ARRAYS, N, (long long)total, (long long)check);
    return 0;
}
