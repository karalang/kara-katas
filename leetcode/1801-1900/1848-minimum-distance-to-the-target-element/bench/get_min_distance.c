// LeetCode #1848: Minimum Distance to the Target Element -- the bench in C:
// the ★ arm over 2 * 10^6 calls on one list of 1000 numbers from 1 to 100,
// built once, each call's target and start drawn from the checksum so far.
// Each call is handed a pointer to the list, not a copy.
#include <stdint.h>
#include <stdio.h>

static int64_t get_min_distance(const int64_t *nums, int64_t n, int64_t target, int64_t start) {
    int64_t d = 0;
    for (;;) {
        if (start - d >= 0 && nums[start - d] == target) return d;
        if (start + d < n && nums[start + d] == target) return d;
        d += 1;
    }
}

static int64_t seed = 1848;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t nums[1000];
    for (int i = 0; i < 1000; i++) nums[i] = 1 + next_random() % 100;
    int64_t check = 0;
    for (int64_t call = 0; call < 2000000; call++) {
        int64_t target = nums[(check * 7 + call) % 1000];
        int64_t start = (check + call * 13) % 1000;
        check = (check * 31 + get_min_distance(nums, 1000, target, start)) % 1000000007;
    }
    printf("2000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
