// LeetCode #2972: Count the Number of Incremovable Subarrays II -- C
// mirror of removable.kara (★): two pointers, the kept prefix growing and
// the first suffix start above its last number moving right with it.
#include <stdint.h>
#include <stdio.h>

enum { COUNT = 200, ROUNDS = 5, N = 100000 };

static int64_t incremovable_subarray_count(const int64_t *nums, int64_t n) {
    int64_t a = 0;
    while (a + 1 < n && nums[a] < nums[a + 1]) a++;
    if (a == n - 1) return n * (n + 1) / 2;
    int64_t k = n - 1;
    while (nums[k - 1] < nums[k]) k--;
    int64_t count = 0;
    for (int64_t i = 0; i < a + 2; i++) {
        while (i > 0 && k < n && nums[k] <= nums[i - 1]) k++;
        count += n - k + 1;
    }
    return count;
}

static int64_t seed = 2972;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        int64_t x = 0;
        for (int i = 0; i < N; i++) {
            x += 1 + next_random() % 3;
            cases[c][i] = x;
        }
        int64_t at = next_random() % N;
        cases[c][at] = cases[c][at] - 5 > 1 ? cases[c][at] - 5 : 1;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + incremovable_subarray_count(cases[c], N) % 1000000007 + round) % 1000000007;
    printf("%d lists of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}
