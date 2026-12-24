// LeetCode #3499 bench -- C: the run-pair logic
// in one streaming pass (previous and current
// zero-run lengths, their sum as a candidate
// trade gain when a run ends, plus the ones
// count) on 50 random strings of length 100000
// (the constraint maximum) over the binary
// alphabet from the LCG (seed 3499). Generation
// is inside the timed region. The checksum folds
// in each answer.
#include <stdio.h>

#define N 100000

static char s[N];

static long long max_active_sections(void) {
    long long ones = 0;
    long long prev_zero = 0;
    long long cur_zero = 0;
    long long best = 0;
    for (int i = 0; i < N; i++) {
        if (s[i] == '1') {
            ones++;
            if (cur_zero > 0) {
                if (prev_zero > 0 && prev_zero + cur_zero > best)
                    best = prev_zero + cur_zero;
                prev_zero = cur_zero;
                cur_zero = 0;
            }
        } else {
            cur_zero++;
        }
    }
    if (prev_zero > 0 && cur_zero > 0 && prev_zero + cur_zero > best)
        best = prev_zero + cur_zero;
    return ones + best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3499;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++)
            s[i] = (char)('0' + next_random(&seed) % 2);
        check = (check * 131 + max_active_sections()) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
