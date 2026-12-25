/* * Bench for LeetCode #3581: the star arm on
 * 500000 values generated in the loop from
 * the LCG (seed 3581, continuing across
 * values): each n is 1 + (hi * 32768 + lo)
 * % 1000000000 from two draws, covering
 * 1..=10^9. Generation is inside the timed
 * region for every implementation. The sink
 * folds every answer as check = (check *
 * 131 + got % 1000000007) % 1000000007 and
 * prints "500000 values: checksum N". */

#include <stdio.h>

typedef long long i64;

static const char *WORDS[10] = {
    "zero", "one", "two", "three", "four",
    "five", "six", "seven", "eight", "nine",
};

static i64 count_odd_letters(i64 n) {
    i64 mask = 0;
    i64 x = n;
    for (;;) {
        const char *word = WORDS[x % 10];
        for (const char *c = word; *c; c++) {
            mask ^= 1LL << (*c - 'a');
        }
        x /= 10;
        if (x == 0) {
            break;
        }
    }
    return __builtin_popcountll(
        (unsigned long long)mask);
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3581;
    i64 check = 0;
    for (int i = 0; i < 500000; i++) {
        i64 hi = next_random(&seed);
        i64 lo = next_random(&seed);
        i64 n = 1 + (hi * 32768 + lo)
            % 1000000000LL;
        i64 got = count_odd_letters(n);
        check = (check * 131 + got % 1000000007LL)
            % 1000000007LL;
    }
    printf("500000 values: checksum %lld\n", check);
    return 0;
}
