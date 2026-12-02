// LeetCode #3032: Count Numbers With Unique Digits II -- the bench twin
// of unique.kara: every number from a to b taken apart digit by digit,
// each digit marked in a bit mask, and the number counted when no digit
// finds its bit already set.
#include <stdint.h>
#include <stdio.h>

static int64_t number_count(int64_t a, int64_t b) {
    int64_t count = 0;
    for (int64_t x = a; x <= b; x++) {
        int64_t seen = 0, rest = x;
        int unique = 1;
        while (rest > 0) {
            int64_t bit = (int64_t)1 << (rest % 10);
            if (seen & bit) {
                unique = 0;
                break;
            }
            seen |= bit;
            rest /= 10;
        }
        if (unique)
            count++;
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 50000 };
    const int64_t rounds = 2;
    static int64_t as[COUNT], bs[COUNT];
    int64_t seed = 3032;
    for (int c = 0; c < COUNT; c++) {
        int64_t x = 1 + next_random(&seed) % 1000;
        int64_t y = 1 + next_random(&seed) % 1000;
        as[c] = x < y ? x : y;
        bs[c] = x < y ? y : x;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + number_count(as[c], bs[c]) + round) % 1000000007;
    printf("%d ranges within 1 to 1000, %lld rounds: checksum %lld\n", COUNT, (long long)rounds, (long long)check);
    return 0;
}
