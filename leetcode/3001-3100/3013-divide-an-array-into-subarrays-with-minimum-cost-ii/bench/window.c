// LeetCode #3013: Divide an Array Into Subarrays With Minimum Cost II --
// the bench twin of window.kara: every place after the first ranked by
// (value, place), two Fenwick trees over the ranks counting and summing
// the sliding window, and its k - 1 smallest read by descending a power of
// two at a time.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3013;
static const int64_t *sort_nums;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int by_value_then_place(const void *p, const void *q) {
    int64_t a = *(const int64_t *)p, b = *(const int64_t *)q;
    if (sort_nums[a] != sort_nums[b]) {
        return sort_nums[a] < sort_nums[b] ? -1 : 1;
    }
    return (a > b) - (a < b);
}

static int64_t minimum_cost(const int64_t *nums, int64_t n, int64_t k, int64_t dist) {
    int64_t need = k - 1, m = n - 1;
    int64_t *order = malloc(sizeof *order * m);
    for (int64_t i = 0; i < m; i++) {
        order[i] = i + 1;
    }
    sort_nums = nums;
    qsort(order, (size_t)m, sizeof *order, by_value_then_place);
    int64_t *rank = calloc((size_t)n, sizeof *rank);
    for (int64_t r = 0; r < m; r++) {
        rank[order[r]] = r + 1;
    }
    int64_t *count = calloc((size_t)(m + 1), sizeof *count);
    int64_t *total = calloc((size_t)(m + 1), sizeof *total);
    int64_t top = 1;
    while (top * 2 <= m) {
        top *= 2;
    }
    int64_t best = INT64_MAX;
    for (int64_t r = 1; r < n; r++) {
        for (int64_t p = rank[r]; p <= m; p += p & -p) {
            count[p] += 1;
            total[p] += nums[r];
        }
        int64_t gone = r - dist - 1;
        if (gone >= 1) {
            for (int64_t p = rank[gone]; p <= m; p += p & -p) {
                count[p] -= 1;
                total[p] -= nums[gone];
            }
        }
        if (r >= need) {
            int64_t at = 0, left = need, sum = 0;
            for (int64_t step = top; step > 0; step /= 2) {
                if (at + step <= m && count[at + step] <= left) {
                    at += step;
                    left -= count[at];
                    sum += total[at];
                }
            }
            if (sum < best) {
                best = sum;
            }
        }
    }
    free(order);
    free(rank);
    free(count);
    free(total);
    return nums[0] + best;
}

int main(void) {
    const int64_t count = 10, n = 100000, rounds = 2;
    int64_t *cases = malloc(sizeof *cases * count * n);
    int64_t ks[10], dists[10];
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < n; i++) {
            int64_t hi = next_random();
            int64_t lo = next_random();
            cases[c * n + i] = 1 + (hi * 65536 + lo) % 1000000000;
        }
        int64_t hi = next_random();
        int64_t lo = next_random();
        ks[c] = 3 + (hi * 65536 + lo) % (n - 2);
        hi = next_random();
        lo = next_random();
        dists[c] = ks[c] - 2 + (hi * 65536 + lo) % (n - ks[c] + 1);
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + minimum_cost(cases + c * n, n, ks[c], dists[c]) % 1000000007 + round) % 1000000007;
        }
    }
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}
