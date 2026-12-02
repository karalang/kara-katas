// LeetCode #2968: Apply Operations to Maximize Frequency Score -- C
// mirror of score.kara (★): the numbers sorted, and two pointers over
// them, the left moving in while moving the run to its median costs more
// than k, each cost read from prefix sums.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 2000, ROUNDS = 5, N = 1000 };

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t sorted[N], prefix[N + 1];

static int64_t cost(int64_t l, int64_t r) {
    int64_t m = (l + r) / 2;
    return sorted[m] * (m - l) - (prefix[m] - prefix[l]) + (prefix[r + 1] - prefix[m + 1]) - sorted[m] * (r - m);
}

static int64_t max_frequency_score(const int64_t *nums, int64_t n, int64_t k) {
    memcpy(sorted, nums, sizeof(int64_t) * (size_t)n);
    qsort(sorted, (size_t)n, sizeof(int64_t), cmp);
    prefix[0] = 0;
    for (int64_t i = 0; i < n; i++) prefix[i + 1] = prefix[i] + sorted[i];
    int64_t best = 0, left = 0;
    for (int64_t right = 0; right < n; right++) {
        while (cost(left, right) > k) left++;
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}

static int64_t seed = 2968;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];
static int64_t ks[COUNT];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            cases[c][i] = 1 + (hi * 32768 + next_random()) % 1000000;
        }
        int64_t hi = next_random();
        ks[c] = (hi * 32768 + next_random()) % 100000000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + max_frequency_score(cases[c], N, ks[c]) + round) % 1000000007;
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}
