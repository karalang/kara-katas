// LeetCode #2912: Number of Ways to Reach Destination in the Grid -- the
// bench's C mirror (see ways.kara).
#include <stdint.h>
#include <stdio.h>

#define MOD 1000000007

static int64_t seed = 2912;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t number_of_ways(int64_t n, int64_t m, int64_t k, const int64_t source[2], const int64_t dest[2]) {
    int same_row = source[0] == dest[0], same_col = source[1] == dest[1];
    int64_t at = same_row && same_col, row = same_row && !same_col, col = same_col && !same_row, other = !same_row && !same_col;
    for (int64_t step = 0; step < k; step++) {
        int64_t next_at = (row + col) % MOD;
        int64_t next_row = (at * (m - 1) + row * (m - 2) + other) % MOD;
        int64_t next_col = (at * (n - 1) + col * (n - 2) + other) % MOD;
        int64_t next_other = (row * (n - 1) + col * (m - 1) + other * (n + m - 4)) % MOD;
        at = next_at;
        row = next_row;
        col = next_col;
        other = next_other;
    }
    return at;
}

int main(void) {
    enum { COUNT = 200, K = 100000 };
    static int64_t ns[COUNT], ms[COUNT], sources[COUNT][2], dests[COUNT][2];
    for (int c = 0; c < COUNT; c++) {
        int64_t a = next_random();
        ns[c] = 2 + (a * 32768 + next_random()) % 999999999;
        a = next_random();
        ms[c] = 2 + (a * 32768 + next_random()) % 999999999;
        sources[c][0] = 1 + next_random() % ns[c];
        sources[c][1] = 1 + next_random() % ms[c];
        dests[c][0] = next_random() % 3 == 0 ? sources[c][0] : 1 + next_random() % ns[c];
        dests[c][1] = next_random() % 3 == 0 ? sources[c][1] : 1 + next_random() % ms[c];
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < COUNT; c++) {
        int64_t ways = number_of_ways(ns[c], ms[c], K, sources[c], dests[c]);
        total = (total + ways) % MOD;
        check = (check * 31 + ways) % MOD;
    }
    printf("%d cases of %d moves: ways total %lld, checksum %lld\n", COUNT, K, (long long)total, (long long)check);
    return 0;
}
