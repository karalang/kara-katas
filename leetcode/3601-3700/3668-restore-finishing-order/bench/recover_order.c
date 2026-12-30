/*
 * Bench for LeetCode #3668: the star arm
 * on 20000 cases generated in the loop.
 * The LCG seeded 3668 -- state = (state *
 * 1103515245 + 12345) % 2147483648 --
 * steps once per case and continues
 * across cases. Each case is a race of
 * 100 participants (the constraint
 * ceiling): the finishing order is
 * order[i] = (i * 37 + offset) % 100 + 1
 * with offset = state % 100 (37 is
 * coprime to 100, so this is a
 * permutation of 1..100), and the eight
 * friends (the friends ceiling) are
 * start, start + 11, ..., start + 77
 * with start = 1 + (state / 100) % 20,
 * strictly increasing as required. The
 * star arm collects the friends into a
 * set -- here a boolean table indexed
 * by ID, the set representation the
 * 1..100 ID bound affords -- and
 * filters the finishing order down to
 * its members; every output element x
 * folds into the sink as check =
 * (check * 131 + x) % 1000000007.
 * Generation is inside the timed region
 * for every implementation. Prints
 * "20000 cases: checksum N".
 *
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

int main(void) {
    i64 state = 3668;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        state = (state * 1103515245
            + 12345) % 2147483648;
        i64 offset = state % 100;
        i64 start = 1 + (state / 100) % 20;
        i64 order[100];
        for (i64 i = 0; i < 100; i++) {
            order[i] = (i * 37 + offset)
                % 100 + 1;
        }
        unsigned char is_friend[101];
        memset(is_friend, 0,
            sizeof(is_friend));
        for (i64 k = 0; k < 8; k++) {
            is_friend[start + 11 * k] = 1;
        }
        for (i64 i = 0; i < 100; i++) {
            if (is_friend[order[i]]) {
                check = (check * 131
                    + order[i]) % 1000000007;
            }
        }
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}
