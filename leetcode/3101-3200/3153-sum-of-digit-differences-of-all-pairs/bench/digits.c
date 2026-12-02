// LeetCode #3153 -- the ★ arm in C: a count of each digit seen at each
// position gives each value's share directly.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define N 100000

static int64_t sum_digit_differences(const int64_t *nums, int n) {
    int64_t seen[20][10];
    int width = 0;
    int64_t total = 0;
    for (int i = 0; i < n; i++) {
        int64_t v = nums[i];
        int p = 0;
        while (v > 0) {
            if (p == width) {
                memset(seen[p], 0, sizeof(seen[p]));
                width++;
            }
            int64_t d = v % 10;
            total += i - seen[p][d];
            seen[p][d] += 1;
            v /= 10;
            p++;
        }
    }
    return total;
}

static int64_t seed = 3153;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t cases[6][N];
    for (int c = 0; c < 6; c++) {
        for (int i = 0; i < N; i++) {
            int64_t v = 1 + next_random() % 9;
            for (int k = 1; k < 9 - c; k++) v = v * 10 + next_random() % 10;
            cases[c][i] = v;
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 5; r++) {
        for (int c = 0; c < 6; c++) {
            check = (check * 31 + sum_digit_differences(cases[c], N)) % 1000000007;
        }
    }
    printf("6 arrays of 100000 values, 5 rounds: checksum %lld\n", (long long)check);
    return 0;
}
