// LeetCode #2915: Length of the Longest Subsequence That Sums to Target
// -- the bench's C mirror (see longest.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2915;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t length_of_longest_subsequence(const int64_t *nums, int64_t n, int64_t target) {
    int64_t *best = malloc((size_t)(target + 1) * sizeof(int64_t));
    for (int64_t s = 0; s <= target; s++) best[s] = -1;
    best[0] = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        for (int64_t s = target; s >= x; s--) {
            if (best[s - x] >= 0) {
                int64_t t = best[s - x] + 1;
                if (t > best[s]) best[s] = t;
            }
        }
    }
    int64_t r = best[target];
    free(best);
    return r;
}

int main(void) {
    enum { COUNT = 40, ROUNDS = 5, N = 1000 };
    int64_t *nums = malloc(sizeof(int64_t) * COUNT * N);
    int64_t targets[COUNT];
    for (int c = 0; c < COUNT; c++) {
        int64_t top = 1 + next_random() % 200;
        for (int i = 0; i < N; i++) nums[(int64_t)c * N + i] = 1 + next_random() % top;
        targets[c] = 500 + next_random() % 501;
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            int64_t longest = length_of_longest_subsequence(nums + (int64_t)c * N, N, targets[c]);
            total += longest;
            check = (check * 31 + longest + 1 + round) % 1000000007;
        }
    }
    printf("%d cases of %d numbers, %d rounds: lengths total %lld, checksum %lld\n", COUNT, N, ROUNDS,
           (long long)total, (long long)check);
    free(nums);
    return 0;
}
