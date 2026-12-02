// LeetCode #2916: Subarrays Distinct Element Sum of Squares II -- the
// bench's C mirror (see counts.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007

static int64_t seed = 2916;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t bump(int64_t *sum, int64_t *lazy, int64_t node, int64_t lo, int64_t hi, int64_t l, int64_t r) {
    if (r < lo || hi < l) return 0;
    if (l <= lo && hi <= r) {
        int64_t old = sum[node];
        sum[node] += hi - lo + 1;
        lazy[node] += 1;
        return old;
    }
    int64_t mid = (lo + hi) / 2;
    int64_t pending = lazy[node];
    if (pending != 0) {
        sum[2 * node] += pending * (mid - lo + 1);
        lazy[2 * node] += pending;
        sum[2 * node + 1] += pending * (hi - mid);
        lazy[2 * node + 1] += pending;
        lazy[node] = 0;
    }
    int64_t old = bump(sum, lazy, 2 * node, lo, mid, l, r) + bump(sum, lazy, 2 * node + 1, mid + 1, hi, l, r);
    sum[node] = sum[2 * node] + sum[2 * node + 1];
    return old;
}

static int64_t sum_counts(const int64_t *nums, int64_t n) {
    int64_t *sum = calloc((size_t)(4 * n), sizeof(int64_t));
    int64_t *lazy = calloc((size_t)(4 * n), sizeof(int64_t));
    int64_t *last = malloc(100001 * sizeof(int64_t));
    for (int i = 0; i <= 100000; i++) last[i] = -1;
    int64_t squares = 0, total = 0;
    for (int64_t r = 0; r < n; r++) {
        int64_t p = last[nums[r]];
        int64_t old = bump(sum, lazy, 1, 0, n - 1, p + 1, r);
        squares = (squares + 2 * old + (r - p)) % MOD;
        total = (total + squares) % MOD;
        last[nums[r]] = r;
    }
    free(sum);
    free(lazy);
    free(last);
    return total;
}

int main(void) {
    enum { COUNT = 6, ROUNDS = 2, N = 100000 };
    const int64_t bounds[3] = {10, 1000, 100000};
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t top = bounds[c % 3];
        for (int i = 0; i < N; i++) cases[(int64_t)c * N + i] = 1 + next_random() % top;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + sum_counts(cases + (int64_t)c * N, N) + round) % 1000000007;
    printf("%d arrays of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(cases);
    return 0;
}
