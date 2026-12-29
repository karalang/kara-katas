/*
 * Bench for LeetCode #3621: the star
 * arm on 10000 queries, each with n
 * near the 10^15 constraint ceiling
 * and k in 1..4, generated in the
 * loop from the LCG seeded 3621 --
 * state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536 -- continuing across queries.
 * Each query draws four times: the
 * first three draws combine base
 * 32768 into a 45-bit value v = (r1 *
 * 32768 + r2) * 32768 + r3, n =
 * 500000000000000 + 14 * v (so n lies
 * in [5 * 10^14, 9.92 * 10^14],
 * always 49 or 50 bits), and k = 1 +
 * r4 % 4, covering every attainable
 * positive depth. Generation is
 * inside the timed region for every
 * implementation. The sink folds
 * every answer as check = (check *
 * 131 + ans) % 1000000007 and prints
 * "10000 cases: checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <string.h>

typedef int64_t i64;

static i64 star_depth_small(i64 c) {
    i64 d = 0;
    while (c != 1) {
        c = __builtin_popcountll(
            (unsigned long long)c);
        d += 1;
    }
    return d;
}

static i64 popcount_depth(i64 n, i64 k) {
    if (n < 1 || k < 0) {
        return 0;
    }
    if (k == 0) {
        return 1;
    }
    i64 bits = 0;
    i64 t = n;
    while (t > 0) {
        bits += 1;
        t >>= 1;
    }
    i64 w = bits + 1;
    i64 comb[65 * 65];
    memset(comb, 0, sizeof(comb));
    for (i64 i = 0; i < w; i++) {
        comb[i * w] = 1;
        comb[i * w + i] = 1;
        for (i64 j = 1; j < i; j++) {
            comb[i * w + j] =
                comb[(i - 1) * w + j - 1]
                + comb[(i - 1) * w + j];
        }
    }
    i64 ans = 0;
    for (i64 c = 1; c < w; c++) {
        if (star_depth_small(c) != k - 1) {
            continue;
        }
        i64 ones = 0;
        i64 pos = bits;
        while (pos > 0) {
            pos -= 1;
            if (((n >> pos) & 1) == 1) {
                i64 need = c - ones;
                if (need >= 0 && need <= pos) {
                    ans += comb[pos * w + need];
                }
                ones += 1;
                if (ones > c) {
                    break;
                }
            }
        }
        if (ones == c) {
            ans += 1;
        }
    }
    if (k == 1) {
        ans -= 1;
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 state = 3621;
    i64 check = 0;
    for (int q = 0; q < 10000; q++) {
        i64 r1 = next_random(&state);
        i64 r2 = next_random(&state);
        i64 r3 = next_random(&state);
        i64 v = (r1 * 32768 + r2) * 32768 + r3;
        i64 n = 500000000000000LL + v * 14;
        i64 k = 1 + next_random(&state) % 4;
        check = (check * 131
            + popcount_depth(n, k))
            % 1000000007LL;
    }
    printf("10000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
