// LeetCode #1909: Remove One Element to Make the Array Strictly Increasing --
// the bench in C: the ★ arm over 1000000 calls, as can_be_increasing.kara.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

static bool can_be_increasing(const int64_t *nums, long n) {
    bool dropped = false;
    int64_t last = nums[0];
    for (long i = 1; i < n; i++) {
        if (nums[i] > last) {
            last = nums[i];
            continue;
        }
        if (dropped) return false;
        dropped = true;
        if (i < 2 || nums[i] > nums[i - 2]) last = nums[i];
    }
    return true;
}

static int64_t seed = 1909;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static int64_t lists[20][1000];
    for (int k = 0; k < 20; k++) {
        for (int i = 0; i < 1000; i++) lists[k][i] = i + 1;
        int64_t at = next_random() % 1000;
        lists[k][at] = 1 + next_random() % 1000;
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 1000000; i++) {
        int64_t k = (check + i) % 20;
        check = (check * 31 + (can_be_increasing(lists[k], 1000) ? 2 : 1)) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
