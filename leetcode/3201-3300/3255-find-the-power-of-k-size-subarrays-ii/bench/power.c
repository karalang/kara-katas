// LeetCode #3255 -- a sliding count of the neighbour pairs inside the
// window that step up by exactly one; the window has a power, its last
// value, when all k - 1 of its pairs do. Each step of the window adds
// the pair at its right end and drops the pair at its left. O(n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CASES 64
#define LEN 100000

static int64_t seed = 3255;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t step(const int64_t *nums, int64_t j) { return nums[j] == nums[j - 1] + 1 ? 1 : 0; }

// writes the results into out and returns how many there are
static int64_t results_array(const int64_t *nums, int64_t n, int64_t k, int64_t *out) {
    // the pairs (j - 1, j) for j in 1 .. k, the first window's
    int64_t good = 0, len = 0;
    for (int64_t j = 1; j < k; j++) good += step(nums, j);
    out[len++] = good == k - 1 ? nums[k - 1] : -1;
    for (int64_t end = k; end < n; end++) {
        good += step(nums, end);
        good -= step(nums, end - k + 1);
        out[len++] = good == k - 1 ? nums[end] : -1;
    }
    return len;
}

static void random_runs(int64_t n, int64_t *nums) {
    // n values from 1 to 100000 in runs: each value one more than the
    // last three times in four, and otherwise drawn afresh
    nums[0] = 1 + next_random() % 100000;
    for (int64_t i = 1; i < n; i++) {
        int64_t last = nums[i - 1];
        if (next_random() % 4 != 0 && last < 100000) nums[i] = last + 1;
        else nums[i] = 1 + next_random() % 100000;
    }
}

int main(void) {
    // 64 arrays of 100000 values in runs, the constraints' most, each with
    // k from 1 to 8, all drawn before any is answered
    int64_t *nums = malloc(sizeof(int64_t) * CASES * LEN);
    int64_t *ks = malloc(sizeof(int64_t) * CASES);
    for (int c = 0; c < CASES; c++) {
        random_runs(LEN, nums + (int64_t)c * LEN);
        ks[c] = 1 + next_random() % 8;
    }
    int64_t powered = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t *out = malloc(sizeof(int64_t) * LEN);
        int64_t len = results_array(nums + (int64_t)c * LEN, LEN, ks[c], out);
        for (int64_t j = 0; j < len; j++) {
            if (out[j] >= 0) powered++;
            check = (check * 31 + out[j] + 2) % 1000000007;
        }
        free(out);
    }
    free(nums);
    free(ks);
    printf("64 arrays of 100000 values: %lld windows with a power, checksum %lld\n", (long long)powered,
           (long long)check);
    return 0;
}
