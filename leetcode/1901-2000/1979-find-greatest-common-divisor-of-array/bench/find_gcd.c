// LeetCode #1979 bench: ten lists of 1000 values up to 1000, each the
// multiples of its own factor, drawn once; then 250000 calls of the ★ arm,
// each on the list the checksum so far picks.
#include <stdint.h>
#include <stdio.h>

// the smallest and the largest in one walk, then Euclid's algorithm, the
// larger replaced by the remainder until it is zero
static int64_t find_gcd(const int64_t *nums, int n) {
    int64_t small = nums[0], large = nums[0];
    for (int i = 0; i < n; i++) {
        if (nums[i] < small) small = nums[i];
        if (nums[i] > large) large = nums[i];
    }
    int64_t a = large, b = small;
    while (b != 0) {
        int64_t r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static int64_t seed = 1979;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static int64_t lists[10][1000];
    for (int k = 0; k < 10; k++) {
        int64_t factor = 1 + next_random() % 30;
        for (int i = 0; i < 1000; i++) lists[k][i] = factor * (1 + next_random() % (1000 / factor));
    }
    int64_t check = 0;
    for (int c = 0; c < 250000; c++) check = (check * 31 + find_gcd(lists[check % 10], 1000)) % 1000000007;
    printf("250000 calls: checksum %lld\n", (long long)check);
    return 0;
}
