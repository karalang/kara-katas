// LeetCode #3154 -- the ★ arm in C: a path ends on k after j ups exactly
// when it took 2^j - k downs, C(j + 1, m) ways, read from a table of
// Pascal's triangle.
#include <stdint.h>
#include <stdio.h>

static int64_t ways_to_reach_stair(int64_t k) {
    int64_t pascal[33][33];
    for (int r = 0; r < 33; r++) {
        for (int c = 0; c <= r; c++) pascal[r][c] = 1;
        for (int c = 1; c < r; c++) pascal[r][c] = pascal[r - 1][c - 1] + pascal[r - 1][c];
    }
    int64_t ways = 0;
    for (int64_t j = 0; j < 32; j++) {
        int64_t downs = ((int64_t)1 << j) - k;
        if (downs >= 0 && downs <= j + 1) ways += pascal[j + 1][downs];
    }
    return ways;
}

static int64_t seed = 3154;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t stairs[20000];
    for (int i = 0; i < 20000; i++) {
        if (next_random() % 2 == 0) {
            int64_t j = next_random() % 30;
            stairs[i] = ((int64_t)1 << j) - next_random() % (j + 2);
        } else {
            int64_t a = next_random();
            int64_t b = next_random();
            stairs[i] = (a * 32768 + b) % 1000000001;
        }
    }
    int64_t ways = 0, check = 0;
    for (int r = 0; r < 6; r++) {
        for (int i = 0; i < 20000; i++) {
            int64_t w = ways_to_reach_stair(stairs[i]);
            ways += w;
            check = (check * 31 + w) % 1000000007;
        }
    }
    printf("20000 stairs, 6 rounds: %lld ways, checksum %lld\n", (long long)ways, (long long)check);
    return 0;
}
