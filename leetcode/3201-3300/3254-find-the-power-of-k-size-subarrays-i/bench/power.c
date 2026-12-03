// LeetCode #3254 -- the length of the run of consecutive ascending
// values (each one more than the last) ending at each index; a window
// of size k ending at i has power nums[i] exactly when that run is at
// least k long, and -1 otherwise. O(n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CASES 16000
#define LEN 500

static int64_t seed = 3254;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// writes the results into out and returns how many there are
static int64_t results_array(const int64_t *nums, int64_t n, int64_t k, int64_t *out) {
    int64_t len = 0, run = 0;
    for (int64_t i = 0; i < n; i++) {
        run = (i > 0 && nums[i] == nums[i - 1] + 1) ? run + 1 : 1;
        if (i + 1 >= k) out[len++] = run >= k ? nums[i] : -1;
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
    // 16000 arrays of 500 values in runs, the constraints' most, each with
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
    printf("16000 arrays of 500 values: %lld windows with a power, checksum %lld\n", (long long)powered,
           (long long)check);
    return 0;
}
