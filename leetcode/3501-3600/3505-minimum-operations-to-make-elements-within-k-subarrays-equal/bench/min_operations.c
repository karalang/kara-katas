// LeetCode #3505 bench -- C: the star arm's
// sliding-median window costs plus the two-row
// DP, on 10 arrays from the LCG (seed 3505),
// each 10000 values in -1000000..1000000 (two
// draws combined per value, since one draw only
// reaches 32767), x = 250, k = 15. C has no
// ordered map, so the window is kept in two
// Fenwick trees over the coordinate-compressed
// values, one holding counts and one sums; the
// count tree finds the median by binary lifting
// and the prefix counts/sums price the window.
// The checksum folds in each answer. Generation
// is inside the timed region.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 10000
#define X 250
#define K 15

static int64_t nums[N];
static int64_t vals[N];
static int64_t bit_count[N + 2];
static int64_t bit_sum[N + 2];
static int64_t costs[N];
static int64_t prev_dp[N + 1];
static int64_t cur_dp[N + 1];

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a;
    int64_t y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static void bit_add(int64_t *bit, int m, int at, int64_t delta) {
    for (int i = at; i <= m; i += i & -i)
        bit[i] += delta;
}

static int64_t bit_prefix(const int64_t *bit, int at) {
    int64_t total = 0;
    for (int i = at; i > 0; i -= i & -i)
        total += bit[i];
    return total;
}

/* smallest 1-based position whose prefix count
   reaches rank, by binary lifting */
static int bit_kth(int m, int64_t rank) {
    int idx = 0;
    int step = 1;
    while (step * 2 <= m)
        step *= 2;
    for (; step > 0; step /= 2) {
        int next = idx + step;
        if (next <= m && bit_count[next] < rank) {
            idx = next;
            rank -= bit_count[next];
        }
    }
    return idx + 1;
}

static int index_of(int m, int64_t v) {
    int lo = 0, hi = m;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (vals[mid] < v)
            lo = mid + 1;
        else
            hi = mid;
    }
    return lo + 1; /* 1-based for the trees */
}

static int64_t min_operations(void) {
    memcpy(vals, nums, sizeof(nums));
    qsort(vals, N, sizeof(int64_t), cmp_i64);
    int m = 0;
    for (int i = 0; i < N; i++)
        if (m == 0 || vals[i] != vals[m - 1])
            vals[m++] = vals[i];
    memset(bit_count, 0, sizeof(bit_count));
    memset(bit_sum, 0, sizeof(bit_sum));
    int64_t window_sum = 0;
    for (int i = 0; i < N; i++) {
        if (i >= X) {
            int at = index_of(m, nums[i - X]);
            bit_add(bit_count, m, at, -1);
            bit_add(bit_sum, m, at, -nums[i - X]);
            window_sum -= nums[i - X];
        }
        int at = index_of(m, nums[i]);
        bit_add(bit_count, m, at, 1);
        bit_add(bit_sum, m, at, nums[i]);
        window_sum += nums[i];
        if (i + 1 >= X) {
            int pos = bit_kth(m, (X + 1) / 2);
            int64_t med = vals[pos - 1];
            int64_t left_n = bit_prefix(bit_count, pos);
            int64_t left_sum = bit_prefix(bit_sum, pos);
            costs[i + 1 - X] = med * left_n - left_sum
                + (window_sum - left_sum)
                - med * (X - left_n);
        }
    }
    const int64_t inf = INT64_MAX / 4;
    for (int i = 0; i <= N; i++)
        prev_dp[i] = 0;
    for (int t = 0; t < K; t++) {
        for (int i = 0; i <= N; i++)
            cur_dp[i] = inf;
        for (int i = 1; i <= N; i++) {
            cur_dp[i] = cur_dp[i - 1];
            if (i >= X && prev_dp[i - X] != inf) {
                int64_t cand = prev_dp[i - X] + costs[i - X];
                if (cand < cur_dp[i])
                    cur_dp[i] = cand;
            }
        }
        memcpy(prev_dp, cur_dp, sizeof(prev_dp));
    }
    return prev_dp[N];
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 3505;
    int64_t check = 0;
    for (int c = 0; c < 10; c++) {
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random(&seed);
            int64_t lo = next_random(&seed);
            nums[i] = (hi * 32768 + lo) % 2000001 - 1000000;
        }
        int64_t got = min_operations();
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    printf("10 random cases: checksum %lld\n", (long long)check);
    return 0;
}
