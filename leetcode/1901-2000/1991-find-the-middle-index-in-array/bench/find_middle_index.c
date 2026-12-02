// LeetCode #1991 bench: ten arrays of 100 values from -1000 to 1000
// drawn once, each with a middle made at a random place; then 1000000 calls
// of the ★ arm, each on an array the checksum so far picks with one value
// punched to one the checksum picks.

#include <stdint.h>
#include <stdio.h>

static int64_t find_middle_index(const int64_t *nums, int n) {
    // the sum to the left of each place kept as the walk goes, and the sum
    // to its right the total less that and the place's own value; the
    // first place where the two agree
    int64_t total = 0;
    for (int i = 0; i < n; i++) total += nums[i];
    int64_t left = 0;
    for (int i = 0; i < n; i++) {
        if (left == total - left - nums[i]) return i;
        left += nums[i];
    }
    return -1;
}

static int64_t seed = 1991;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t sets[10][100];
    for (int s = 0; s < 10; s++) {
        for (int i = 0; i < 100; i++) sets[s][i] = next_random() % 2001 - 1000;
        // a middle at place m: the last value set so that the right side's
        // sum matches the left's, when that stays within 1000
        int64_t m = next_random() % 99, last = 0;
        for (int64_t i = 0; i < m; i++) last += sets[s][i];
        for (int64_t i = m + 1; i < 99; i++) last -= sets[s][i];
        if (last >= -1000 && last <= 1000) sets[s][99] = last;
    }
    int64_t check = 0;
    for (int c = 0; c < 1000000; c++) {
        int64_t k = check % 10, place = check % 100;
        int64_t old = sets[k][place];
        sets[k][place] = check % 2001 - 1000;
        check = (check * 31 + find_middle_index(sets[k], 100) + 2) % 1000000007;
        sets[k][place] = old;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
