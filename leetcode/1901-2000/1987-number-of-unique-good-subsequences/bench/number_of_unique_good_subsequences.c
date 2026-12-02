// LeetCode #1987 bench: ten strings of 10^5 binary digits, a 1 with
// chance 1 to 7 in 8, drawn once; then 500 calls of the ★ arm, each on
// the string the checksum so far picks.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007

static int64_t number_of_unique_good_subsequences(const char *binary) {
    // the distinct good subsequences, those that start with a 1, counted
    // by their last digit: a 1 extends every one of them and starts the
    // lone "1", which makes all that end in 1 now, as each that ended in 1
    // before is one of those extended; a 0 does the same for those that
    // end in 0, and starts nothing. "0" itself is counted apart, once if
    // any 0 is in the string
    int64_t ends0 = 0, ends1 = 0, has_zero = 0;
    for (const char *p = binary; *p; p++) {
        if (*p == '1') {
            ends1 = (ends0 + ends1 + 1) % MOD;
        } else {
            ends0 = (ends0 + ends1) % MOD;
            has_zero = 1;
        }
    }
    return (ends0 + ends1 + has_zero) % MOD;
}

static int64_t seed = 1987;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    enum { N = 100000 };
    static char strings[10][N + 1];
    for (int s = 0; s < 10; s++) {
        int64_t ones = 1 + next_random() % 7;
        for (int i = 0; i < N; i++) strings[s][i] = next_random() % 8 < ones ? '1' : '0';
        strings[s][N] = 0;
    }
    int64_t check = 0;
    for (int c = 0; c < 500; c++) {
        check = (check * 31 + number_of_unique_good_subsequences(strings[check % 10])) % 1000000007;
    }
    printf("500 calls: checksum %lld\n", (long long)check);
    return 0;
}
