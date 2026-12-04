// LeetCode #3347 -- the bench in C, the ★ arm: sorted, and for each
// distinct value `v` the targets `v - k`, `v` and `v + k` tried, binary
// searches counting the values in `[x - k, x + k]` and those equal to
// `x`.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 20
#define N 100000

static int compare(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

// the first index whose value is not below x
static int64_t below(const int64_t *s, int64_t n, int64_t x) {
    int64_t lo = 0, hi = n;
    while (lo < hi) {
        int64_t mid = lo + (hi - lo) / 2;
        if (s[mid] < x) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

// the first index whose value is above x
static int64_t at_most(const int64_t *s, int64_t n, int64_t x) {
    int64_t lo = 0, hi = n;
    while (lo < hi) {
        int64_t mid = lo + (hi - lo) / 2;
        if (s[mid] <= x) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

static int64_t max_frequency(const int64_t *nums, int64_t n, int64_t k, int64_t num_operations) {
    int64_t *s = malloc(sizeof(int64_t) * n);
    memcpy(s, nums, sizeof(int64_t) * n);
    qsort(s, n, sizeof(int64_t), compare);
    int64_t best = 0;
    for (int64_t i = 0; i < n; i++) {
        if (i > 0 && s[i] == s[i - 1]) continue;
        int64_t v = s[i];
        int64_t targets[3] = {v - k, v, v + k};
        for (int t = 0; t < 3; t++) {
            int64_t x = targets[t];
            int64_t from = below(s, n, x - k), to = at_most(s, n, x + k);
            int64_t equal = at_most(s, n, x) - below(s, n, x);
            int64_t reach = to - from, cap = equal + num_operations;
            int64_t here = reach < cap ? reach : cap;
            if (here > best) best = here;
        }
    }
    free(s);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 20 arrays of 100000 values, the constraints' most, all drawn before
    // any is answered: values up to a top of 10^3 to 10^9, k up to 10^6,
    // and up to 100000 operations
    int64_t seed = 3347;
    int64_t *nums = malloc(sizeof(int64_t) * CASES * N);
    int64_t ks[CASES], ops[CASES];
    for (int c = 0; c < CASES; c++) {
        int64_t top = 1;
        int64_t e = 3 + next_random(&seed) % 7;
        for (int64_t i = 0; i < e; i++) top *= 10;
        for (int i = 0; i < N; i++) {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            nums[(int64_t)c * N + i] = 1 + (a * 32768 + b) % top;
        }
        ks[c] = next_random(&seed) * 32 % 1000001;
        ops[c] = next_random(&seed) * 4 % 100001;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t best = max_frequency(nums + (int64_t)c * N, N, ks[c], ops[c]);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    printf("%d arrays of 100000 values: sum %lld, checksum %lld\n", CASES, (long long)total, (long long)check);
    free(nums);
    return 0;
}
