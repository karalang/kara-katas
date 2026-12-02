// LeetCode #2908: Minimum Sum of Mountain Triplets I -- the bench's C
// mirror (see mountain.kara).
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 2908;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t minimum_sum(const int64_t *nums, int64_t n) {
    int64_t best = -1;
    for (int64_t i = 0; i < n; i++)
        for (int64_t j = i + 1; j < n; j++)
            for (int64_t k = j + 1; k < n; k++)
                if (nums[i] < nums[j] && nums[k] < nums[j]) {
                    int64_t sum = nums[i] + nums[j] + nums[k];
                    if (best < 0 || sum < best) best = sum;
                }
    return best;
}

int main(void) {
    enum { COUNT = 5000, ROUNDS = 2, N = 50 };
    static int64_t cases[COUNT][N];
    for (int c = 0; c < COUNT; c++) {
        int64_t top = 1 + next_random() % 50;
        for (int i = 0; i < N; i++) cases[c][i] = 1 + next_random() % top;
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t best = minimum_sum(cases[c], N);
            total += best;
            check = (check * 31 + best + 1 + round) % 1000000007;
        }
    printf("%d cases of %d, %d rounds: sums total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    return 0;
}
