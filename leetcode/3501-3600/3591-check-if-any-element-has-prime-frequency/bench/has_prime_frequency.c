/*
 * Bench for LeetCode #3591: the star arm on
 * 30000 cases of n = 100 (the constraint
 * ceiling), generated in the loop. In case c
 * the base value at index i is
 * ((i % 25) * 37 + c * 17) % 101: each
 * residue i % 25 occurs exactly four times
 * and r -> (37r + 17c) % 101 is injective
 * for r in 0..24, so the base case has 25
 * values with frequency 4 each -- composite,
 * so the answer is false and the scan of the
 * frequency table runs to the end. In every
 * third case (c % 3 == 0) the first two
 * slots are stolen to the value 100, leaving
 * their base values with frequency 3 (prime)
 * and giving 100 two extra occurrences, so
 * exactly those cases answer true. Scaling
 * is by many in-constraint cases, since one
 * case is capped at n = 100. Generation is
 * inside the timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + bit) %
 * 1000000007, bit 1 for true and 0 for
 * false, and prints "30000 cases: checksum
 * N".
 *
 * The input and both tables are stack arrays
 * reused across cases, where the other
 * mirrors allocate a fresh list per case, so
 * its time is not like-for-like on
 * allocation.
 */

#include <stdbool.h>
#include <stdio.h>

typedef long long i64;

static bool has_prime_frequency(const i64 *nums,
                                i64 n) {
    bool is_prime[101];
    for (i64 i = 0; i <= n; i++) {
        is_prime[i] = true;
    }
    is_prime[0] = false;
    if (n >= 1) {
        is_prime[1] = false;
    }
    for (i64 p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (i64 m = p * p; m <= n; m += p) {
                is_prime[m] = false;
            }
        }
    }
    i64 counts[101] = {0};
    for (i64 i = 0; i < n; i++) {
        counts[nums[i]] += 1;
    }
    for (i64 v = 0; v <= 100; v++) {
        if (counts[v] >= 2
                && is_prime[counts[v]]) {
            return true;
        }
    }
    return false;
}

int main(void) {
    i64 check = 0;
    i64 nums[100];
    for (i64 c = 0; c < 30000; c++) {
        for (i64 i = 0; i < 100; i++) {
            if (c % 3 == 0 && i < 2) {
                nums[i] = 100;
            } else {
                nums[i] = ((i % 25) * 37
                    + c * 17) % 101;
            }
        }
        i64 bit = has_prime_frequency(nums, 100)
            ? 1 : 0;
        check = (check * 131 + bit)
            % 1000000007;
    }
    printf("30000 cases: checksum %lld\n", check);
    return 0;
}
