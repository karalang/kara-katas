/*
 * Bench for LeetCode #3592: the star arm on
 * 10000 cases of n = 100 (the constraint
 * ceiling), generated in the loop: for case
 * c, denomination d is a coin when (d * 37 +
 * c * 101) % 11 < 3 (about 27 of the 100
 * denominations, a different set per case),
 * its ways are computed with the coin-outer
 * knapsack, and every tenth case has its
 * last entry bumped by one, which either
 * forces a coin 100 or makes the case
 * impossible, depending on whether 100 was
 * already a coin. Generation is inside the
 * timed region for every implementation, so
 * the generation knapsack and the star arm's
 * reconstruction knapsack do comparable work.
 * The sink folds every answer list as check =
 * (check * 131 + (len + 1)) % 1000000007 and
 * then check = (check * 131 + coin) %
 * 1000000007 per coin, and prints "10000
 * cases: checksum N".
 *
 * The tables are fixed-size stack arrays
 * (n = 100 is the ceiling) reused across
 * cases, where the other mirrors allocate a
 * fresh list per case, so its time is not
 * like-for-like on allocation.
 */

#include <stdio.h>

typedef long long i64;

/* Returns the coin count, or 0 for []. */
static i64 find_coins(const i64 *num_ways,
                      i64 n, i64 *coins) {
    i64 dp[101];
    for (i64 a = 0; a <= n; a++) dp[a] = 0;
    dp[0] = 1;
    i64 count = 0;
    for (i64 i = 1; i <= n; i++) {
        i64 gap = num_ways[i - 1] - dp[i];
        if (gap == 1) {
            coins[count++] = i;
            for (i64 a = i; a <= n; a++) {
                dp[a] += dp[a - i];
            }
        } else if (gap != 0) {
            return 0;
        }
    }
    return count;
}

int main(void) {
    i64 check = 0;
    i64 dp[101], ways[100], coins[100];
    for (i64 c = 0; c < 10000; c++) {
        for (i64 a = 0; a <= 100; a++) dp[a] = 0;
        dp[0] = 1;
        for (i64 d = 1; d <= 100; d++) {
            if ((d * 37 + c * 101) % 11 < 3) {
                for (i64 a = d; a <= 100; a++) {
                    dp[a] += dp[a - d];
                }
            }
        }
        for (i64 a = 1; a <= 100; a++) {
            ways[a - 1] = dp[a];
        }
        if (c % 10 == 9) ways[99] += 1;
        i64 count = find_coins(ways, 100, coins);
        check = (check * 131 + count + 1)
            % 1000000007;
        for (i64 i = 0; i < count; i++) {
            check = (check * 131 + coins[i])
                % 1000000007;
        }
    }
    printf("10000 cases: checksum %lld\n", check);
    return 0;
}
