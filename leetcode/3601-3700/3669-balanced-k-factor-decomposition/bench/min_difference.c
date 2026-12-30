/*
 * Bench for LeetCode #3669: the star arm on
 * 5000 cases generated in the loop. The LCG
 * seeded 3669 -- state = (state * 1103515245
 * + 12345) % 2147483648 -- continues across
 * cases, and each case is n = 60000 + state
 * % 40001 (so n spans 60000..100000, the top
 * of the constraint range) with k = 5, after
 * one LCG step. Each case is split into 5
 * positive factors minimizing max - min by
 * the star arm's non-decreasing divisor
 * search, and every output element x folds
 * into the sink as check = (check * 131 + x)
 * % 1000000007. Generation is inside the
 * timed region for every implementation.
 * Prints "5000 cases: checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

static int pow_le(i64 d, i64 slots,
        i64 rem) {
    i64 acc = 1;
    for (i64 i = 0; i < slots; i++) {
        if (acc > rem / d) return 0;
        acc *= d;
    }
    return acc <= rem;
}

static i64 best[5];
static i64 best_range;
static i64 cur[5];
static i64 depth;

static void search(i64 rem, i64 slots,
        i64 start) {
    if (slots == 1) {
        if (rem >= start) {
            cur[depth] = rem;
            i64 r = rem - cur[0];
            if (r < best_range) {
                best_range = r;
                for (i64 i = 0;
                        i <= depth; i++) {
                    best[i] = cur[i];
                }
            }
        }
        return;
    }
    for (i64 d = start;
            pow_le(d, slots, rem); d++) {
        if (rem % d == 0) {
            cur[depth++] = d;
            search(rem / d, slots - 1, d);
            depth--;
        }
    }
}

int main(void) {
    i64 state = 3669;
    i64 check = 0;
    for (i64 c = 0; c < 5000; c++) {
        state = (state * 1103515245
            + 12345) % 2147483648;
        i64 n = 60000 + state % 40001;
        best_range = n;
        depth = 0;
        search(n, 5, 1);
        for (i64 i = 0; i < 5; i++) {
            check = (check * 131 + best[i])
                % 1000000007;
        }
    }
    printf("5000 cases: checksum %lld\n",
        check);
    return 0;
}
