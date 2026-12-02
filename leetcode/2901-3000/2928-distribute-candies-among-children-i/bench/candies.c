// LeetCode #2928: Distribute Candies Among Children I -- the bench's C
// mirror (see candies.kara).
#include <stdint.h>
#include <stdio.h>

static int64_t min_i64(int64_t a, int64_t b) { return a < b ? a : b; }

static int64_t distribute_candies(int64_t n, int64_t limit) {
    int64_t ways = 0;
    for (int64_t a = 0; a <= min_i64(n, limit); a++)
        for (int64_t b = 0; b <= min_i64(n - a, limit); b++)
            if (n - a - b <= limit) ways++;
    return ways;
}

int main(void) {
    enum { ROUNDS = 300 };
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int64_t n = 1; n <= 50; n++)
            for (int64_t limit = 1; limit <= 50; limit++)
                check = (check * 31 + distribute_candies(n, limit) + round) % 1000000007;
    printf("2500 cases, %d rounds: checksum %lld\n", ROUNDS, (long long)check);
    return 0;
}
