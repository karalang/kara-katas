// LeetCode #3040: Maximum Number of Operations With the Same Score II
// -- the bench twin of score.kara: for each of the three scores the
// first operation can have, a table over every remaining stretch
// nums[i..j), filled from the short stretches up.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_operations(const int64_t *nums, int64_t n) {
    int64_t scores[3] = {nums[0] + nums[1], nums[n - 2] + nums[n - 1], nums[0] + nums[n - 1]};
    int64_t best = 0;
    int64_t w = n + 1;
    for (int s = 0; s < 3; s++) {
        int64_t score = scores[s];
        int64_t *most = calloc((size_t)(w * w), sizeof(int64_t));
        for (int64_t len = 2; len <= n; len++) {
            for (int64_t i = 0; i + len <= n; i++) {
                int64_t j = i + len, here = 0, v;
                if (nums[i] + nums[i + 1] == score) {
                    v = 1 + most[(i + 2) * w + j];
                    if (v > here)
                        here = v;
                }
                if (nums[j - 2] + nums[j - 1] == score) {
                    v = 1 + most[i * w + j - 2];
                    if (v > here)
                        here = v;
                }
                if (nums[i] + nums[j - 1] == score) {
                    v = 1 + most[(i + 1) * w + j - 1];
                    if (v > here)
                        here = v;
                }
                most[i * w + j] = here;
            }
        }
        if (most[n] > best)
            best = most[n];
        free(most);
    }
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 10, SIZE = 2000 };
    static int64_t cases[COUNT][SIZE];
    int64_t seed = 3040;
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < SIZE; i++)
            cases[c][i] = 1 + next_random(&seed) % 3;
    int64_t check = 0;
    for (int c = 0; c < COUNT; c++)
        check = (check * 31 + max_operations(cases[c], SIZE)) % 1000000007;
    printf("%d arrays of %d values: checksum %lld\n", COUNT, SIZE, (long long)check);
    return 0;
}
