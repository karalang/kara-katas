// LeetCode #2639: Find the Width of Columns of a Grid -- the ★ arm in C,
// benched: each number's digits counted by dividing by 10, one more for a
// minus sign, the longest in each column (the grid one array), and the
// same workload as width.kara.

#include <stdint.h>
#include <stdio.h>

#define N 200

static int64_t seed = 2639;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t number(void) {
    int64_t digits = next_random() % 9 + 1;
    int64_t bound = 1;
    for (int64_t k = 0; k < digits; k++) bound *= 10;
    int64_t hi = next_random();
    int64_t x = (hi * 32768 + next_random()) % bound;
    return next_random() % 2 == 0 ? x : -x;
}

static int64_t length(int64_t x) {
    int64_t digits = 1;
    int64_t rest = (x < 0 ? -x : x) / 10;
    while (rest > 0) {
        digits++;
        rest /= 10;
    }
    return x < 0 ? digits + 1 : digits;
}

static int64_t grid[N * N];

static void find_column_width(int64_t *widths) {
    for (int j = 0; j < N; j++) widths[j] = 0;
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++) {
            int64_t len = length(grid[i * N + j]);
            if (len > widths[j]) widths[j] = len;
        }
}

int main(void) {
    for (int i = 0; i < N * N; i++) grid[i] = number();
    int64_t check = 0, widths[N];
    for (int64_t pass = 0; pass < 1000; pass++) {
        for (int k = 0; k < 50; k++) {
            int64_t i = next_random() % N;
            int64_t j = next_random() % N;
            grid[i * N + j] = number();
        }
        find_column_width(widths);
        int64_t total = 0;
        for (int j = 0; j < N; j++) total += widths[j];
        check = (check * 31 + total + pass) % 1000000007;
    }
    printf("1000 passes over a 200 by 200 grid: checksum %lld\n", (long long)check);
    return 0;
}
