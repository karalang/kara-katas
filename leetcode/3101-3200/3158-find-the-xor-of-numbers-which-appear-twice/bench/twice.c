// LeetCode #3158 -- the ★ arm in C: a count for each value from 1 to 50,
// every value counted twice folded into the xor.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define CASES 50000

static int64_t duplicate_numbers_xor(const int64_t *nums, int n) {
    int64_t count[51];
    memset(count, 0, sizeof count);
    for (int i = 0; i < n; i++) count[nums[i]] += 1;
    int64_t xor = 0;
    for (int64_t v = 1; v <= 50; v++)
        if (count[v] == 2) xor ^= v;
    return xor;
}

static int64_t seed = 3158;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int draw(int64_t top, int64_t *nums) {
    int n = 0;
    for (int64_t v = 1; v <= top; v++) {
        int64_t copies = next_random() % 3;
        if (n + copies <= 50)
            for (int64_t c = 0; c < copies; c++) nums[n++] = v;
    }
    if (n == 0) nums[n++] = 1 + next_random() % top;
    for (int i = n - 1; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        int64_t t = nums[i];
        nums[i] = nums[j];
        nums[j] = t;
    }
    return n;
}

int main(void) {
    static int64_t cases[CASES][50];
    static int lens[CASES];
    for (int c = 0; c < CASES; c++) lens[c] = draw(50, cases[c]);
    int64_t total = 0, check = 0;
    for (int r = 0; r < 16; r++) {
        for (int c = 0; c < CASES; c++) {
            int64_t x = duplicate_numbers_xor(cases[c], lens[c]);
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    printf("50000 arrays of up to 50 values, 16 rounds: xor sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
