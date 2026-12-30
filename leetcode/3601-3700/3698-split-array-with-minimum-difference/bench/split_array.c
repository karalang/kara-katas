/*
 * Bench for LeetCode #3698: the star arm on
 * 5000 cases generated in the loop. The LCG
 * seeded 3698 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case is a
 * mountain array of length 2000: the peak sits
 * in the middle third (chosen by a draw), the
 * array rises by 3 plus a jitter bit per step
 * to the peak and falls the same way after it,
 * so exactly the two splits around the peak
 * are valid and the answer is the smaller of
 * their sum differences (answers run from 0 to
 * 1997351). Each case runs the star arm: walk
 * the rising run from the start and the
 * falling run from the end to bound the valid
 * left lengths, sum the array, and price the
 * at most two candidates; generation is inside
 * the timed region for every implementation.
 * The sink folds each answer + 1 with
 * fold(check, v) = (check * 131 + v) %
 * 1000000007 and prints "5000 cases: checksum
 * N".
 */

#include <stdio.h>

typedef long long i64;

#define N 2000

static i64 buf[N];

static i64 split_array(i64 n) {
    if (n < 2) return -1;
    i64 left_max = 1;
    while (left_max < n
           && buf[left_max - 1] < buf[left_max]) {
        left_max++;
    }
    i64 right_min = n - 1;
    while (right_min > 0
           && buf[right_min - 1] > buf[right_min]) {
        right_min--;
    }
    i64 lo = right_min > 1 ? right_min : 1;
    i64 hi = left_max < n - 1 ? left_max : n - 1;
    if (lo > hi) return -1;
    i64 total = 0;
    for (i64 i = 0; i < n; i++) total += buf[i];
    i64 pref = 0;
    for (i64 i = 0; i < lo; i++) pref += buf[i];
    i64 d = total - 2 * pref;
    i64 best = d < 0 ? -d : d;
    for (i64 len = lo + 1; len <= hi; len++) {
        pref += buf[len - 1];
        d = total - 2 * pref;
        if (d < 0) d = -d;
        if (d < best) best = d;
    }
    return best;
}

int main(void) {
    i64 state = 3698;
    i64 check = 0;
    for (i64 c = 0; c < 5000; c++) {
        i64 n = N;
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 peak = n / 3 + (state / 65536) % (n / 3);
        for (i64 i = 0; i < n; i++) {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            i64 jitter = (state / 65536) % 2;
            if (i < peak) {
                buf[i] = (i + 1) * 3 + jitter;
            } else if (i > peak) {
                buf[i] = (n - i) * 3 + jitter;
            } else {
                i64 m = peak > n - peak
                    ? peak : n - peak;
                buf[i] = 3 * m + 10 + jitter;
            }
        }
        i64 ans = split_array(n);
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    printf("5000 cases: checksum %lld\n", check);
    return 0;
}
