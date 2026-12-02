// LeetCode #3038: Maximum Number of Operations With the Same Score I --
// the bench twin of score.kara: the first two elements fix the score,
// and pairs are taken from the front two at a time while each sums to
// it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_operations(const int64_t *nums, int64_t n) {
    int64_t score = nums[0] + nums[1];
    int64_t count = 0, i = 0;
    while (i + 1 < n && nums[i] + nums[i + 1] == score) {
        count++;
        i += 2;
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 50000, SIZE = 100 };
    const int64_t rounds = 50;
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * SIZE);
    int64_t seed = 3038;
    for (int c = 0; c < COUNT; c++) {
        int64_t *nums = cases + (size_t)c * SIZE;
        int len = 0;
        while (len < SIZE) {
            if (len >= 2 && next_random(&seed) % 64 != 0) {
                int64_t score = nums[0] + nums[1];
                int64_t a = 1 + next_random(&seed) % (score - 1);
                nums[len++] = a;
                nums[len++] = score - a;
            } else {
                nums[len++] = 1 + next_random(&seed) % 1000;
            }
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + max_operations(cases + (size_t)c * SIZE, SIZE) + round) % 1000000007;
    printf("%d arrays of %d values, %lld rounds: checksum %lld\n", COUNT, SIZE, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}
