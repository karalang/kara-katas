// LeetCode #2653: Sliding Subarray Beauty -- the ★ arm in C, benched: a
// count of each value from -50 to -1 kept as the window slides, the
// counts walked up from -50 until x negatives have been passed, and the
// same workload as beauty.kara.

#include <stdint.h>
#include <stdio.h>

#define N 100000

static int64_t seed = 2653;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t nums[N], out[N];

static int64_t get_subarray_beauty(int64_t k, int64_t x) {
    int64_t count[50] = {0};
    int64_t len = 0;
    for (int64_t i = 0; i < N; i++) {
        if (nums[i] < 0) count[nums[i] + 50]++;
        if (i >= k && nums[i - k] < 0) count[nums[i - k] + 50]--;
        if (i >= k - 1) {
            int64_t seen = 0, beauty = 0;
            for (int j = 0; j < 50; j++) {
                seen += count[j];
                if (seen >= x) {
                    beauty = j - 50;
                    break;
                }
            }
            out[len++] = beauty;
        }
    }
    return len;
}

int main(void) {
    for (int i = 0; i < N; i++) nums[i] = next_random() % 101 - 50;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int k = 0; k < 100; k++) {
            int64_t hi = next_random();
            int64_t i = (hi * 32768 + next_random()) % N;
            nums[i] = next_random() % 101 - 50;
        }
        int64_t x = next_random() % 500 + 1;
        int64_t len = get_subarray_beauty(1000, x), total = 0;
        for (int64_t i = 0; i < len; i++) total += out[i];
        check = (check * 1009 - total + pass) % 1000000007;
    }
    printf("200 passes over 100000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
