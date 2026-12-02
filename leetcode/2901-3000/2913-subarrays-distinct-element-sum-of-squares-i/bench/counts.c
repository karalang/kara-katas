// LeetCode #2913: Subarrays Distinct Element Sum of Squares I -- the
// bench's C mirror (see counts.kara).
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static int64_t seed = 2913;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t sum_counts(const int64_t *nums, int64_t n) {
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) {
        bool seen[101];
        memset(seen, 0, sizeof seen);
        int64_t distinct = 0;
        for (int64_t j = i; j < n; j++) {
            if (!seen[nums[j]]) {
                seen[nums[j]] = true;
                distinct++;
            }
            total += distinct * distinct;
        }
    }
    return total;
}

int main(void) {
    enum { COUNT = 15000, ROUNDS = 2, N = 100 };
    static int64_t cases[COUNT][N];
    for (int c = 0; c < COUNT; c++) {
        int64_t top = 1 + next_random() % 100;
        for (int i = 0; i < N; i++) cases[c][i] = 1 + next_random() % top;
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t sum = sum_counts(cases[c], N);
            total += sum;
            check = (check * 31 + sum + round) % 1000000007;
        }
    printf("%d cases of %d, %d rounds: sums total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    return 0;
}
