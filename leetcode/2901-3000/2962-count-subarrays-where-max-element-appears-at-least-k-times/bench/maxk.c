// LeetCode #2962: Count Subarrays Where Max Element Appears at Least K
// Times -- C mirror of maxk.kara (★): a sliding window over the whole
// array's maximum.
#include <stdint.h>
#include <stdio.h>

enum { COUNT = 2000, ROUNDS = 5, N = 1000 };

static int64_t count_subarrays(const int64_t *nums, int64_t n, int64_t k) {
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++)
        if (nums[i] > top) top = nums[i];
    int64_t seen = 0, left = 0, count = 0;
    for (int64_t right = 0; right < n; right++) {
        if (nums[right] == top) seen++;
        while (seen >= k) {
            if (nums[left] == top) seen--;
            left++;
        }
        count += left;
    }
    return count;
}

static int64_t seed = 2962;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t nums[COUNT][N];
static int64_t ks[COUNT];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) nums[c][i] = 1 + next_random() % 50;
        ks[c] = 1 + next_random() % 20;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + count_subarrays(nums[c], N, ks[c]) + round) % 1000000007;
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}
