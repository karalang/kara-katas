// LeetCode #2970: Count the Number of Incremovable Subarrays I -- C
// mirror of removable.kara (★): every subarray tried, and the numbers
// left around it read in order to see that each is above the one before.
#include <stdint.h>
#include <stdio.h>

enum { COUNT = 2000, ROUNDS = 3, N = 50 };

static int64_t incremovable_subarray_count(const int64_t *nums, int64_t n) {
    int64_t count = 0;
    for (int64_t i = 0; i < n; i++)
        for (int64_t j = i; j < n; j++) {
            int64_t last = 0;
            int rising = 1;
            for (int64_t t = 0; t < n; t++) {
                if (t >= i && t <= j) continue;
                if (nums[t] <= last) {
                    rising = 0;
                    break;
                }
                last = nums[t];
            }
            count += rising;
        }
    return count;
}

static int64_t seed = 2970;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        int64_t x = 0;
        for (int i = 0; i < N; i++) {
            x += 1 + next_random() % 2;
            cases[c][i] = x;
        }
        int64_t at = next_random() % N;
        cases[c][at] = cases[c][at] - 3 > 1 ? cases[c][at] - 3 : 1;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + incremovable_subarray_count(cases[c], N) + round) % 1000000007;
    printf("%d lists of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}
