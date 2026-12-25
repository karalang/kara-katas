/*
 * Bench for LeetCode #3618: the star
 * arm on 50 queries, each an array of
 * 100000 elements generated in the
 * loop from the LCG seeded 3618 --
 * state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536
 * -- continuing across queries. Each
 * element is two draws folded as ((r1
 * * 32768 + r2) % 2000000001) -
 * 1000000000, uniform over [-10^9,
 * 10^9]. Generation is inside the
 * timed region for every
 * implementation. The star arm sieves
 * the index range 0..n-1 and folds a
 * signed accumulator (+nums[i] at
 * prime indices, -nums[i] elsewhere),
 * answering its absolute value. The
 * sink folds every answer as check =
 * (check * 131 + ans % 1000000007) %
 * 1000000007 and prints "50 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

static i64 split_array(const i64 *nums,
        i64 n, unsigned char *is_prime) {
    memset(is_prime, 1, (size_t)n);
    if (n > 0) {
        is_prime[0] = 0;
    }
    if (n > 1) {
        is_prime[1] = 0;
    }
    for (i64 p = 2; p * p < n; p++) {
        if (is_prime[p]) {
            for (i64 j = p * p; j < n;
                    j += p) {
                is_prime[j] = 0;
            }
        }
    }
    i64 diff = 0;
    for (i64 i = 0; i < n; i++) {
        if (is_prime[i]) {
            diff += nums[i];
        } else {
            diff -= nums[i];
        }
    }
    return diff < 0 ? -diff : diff;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *nums = malloc(
        100000 * sizeof(i64));
    unsigned char *is_prime =
        malloc(100000);
    i64 state = 3618;
    i64 check = 0;
    for (int q = 0; q < 50; q++) {
        for (i64 i = 0; i < 100000; i++) {
            nums[i] = (next_random(&state)
                    * 32768
                    + next_random(&state))
                % 2000000001LL
                - 1000000000LL;
        }
        i64 ans = split_array(nums,
            100000, is_prime);
        check = (check * 131
            + ans % 1000000007LL)
            % 1000000007LL;
    }
    printf("50 cases: checksum %lld\n",
        (long long)check);
    free(nums);
    free(is_prime);
    return 0;
}
