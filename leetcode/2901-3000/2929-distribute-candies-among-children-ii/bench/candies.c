// LeetCode #2929: Distribute Candies Among Children II -- the bench's C
// mirror (see candies.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2929;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t distribute_candies(int64_t n, int64_t limit) {
    int64_t ways = 0;
    int64_t top = n < limit ? n : limit;
    for (int64_t a = 0; a <= top; a++) {
        int64_t s = n - a;
        int64_t low = s - limit > 0 ? s - limit : 0;
        int64_t high = s < limit ? s : limit;
        if (low <= high) ways += high - low + 1;
    }
    return ways;
}

int main(void) {
    enum { COUNT = 200, ROUNDS = 2 };
    int64_t ns[COUNT], limits[COUNT];
    for (int c = 0; c < COUNT; c++) {
        int64_t hi = next_random();
        ns[c] = 1 + (hi * 32768 + next_random()) % 1000000;
        if (c % 2 == 0) {
            hi = next_random();
            limits[c] = 1 + (hi * 32768 + next_random()) % 1000000;
        } else {
            int64_t l = ns[c] / 3 + next_random() % 1000 - 500;
            limits[c] = l > 1 ? l : 1;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + distribute_candies(ns[c], limits[c]) % 1000000007 + round) % 1000000007;
    printf("%d cases, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    return 0;
}
