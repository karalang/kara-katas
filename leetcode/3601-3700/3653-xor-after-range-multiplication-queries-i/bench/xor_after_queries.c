/*
 * Bench for LeetCode #3653: the star
 * arm on 120 cases generated in the
 * loop. Each case has n = 1000 and
 * q = 1000 (both at the constraint
 * ceiling) drawn from the LCG seeded
 * 3653 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw =
 * state / 65536 -- continuing across
 * cases. First nums, uniform in
 * 1..10^9. Then each query: l uniform
 * in 0..999, r uniform in l..999, k
 * uniform in 1..16 (narrow strides, so
 * a query hits a few dozen elements on
 * average and the simulation does real
 * work), v uniform in 1..100000.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + ans) %
 * 1000000007 and prints "120 cases:
 * checksum N".
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define N 1000
#define Q 1000

static i64 nums[N];
static i64 queries[Q][4];
static i64 a[N];

static i64 xor_after_queries(void) {
    memcpy(a, nums, sizeof(a));
    for (i64 j = 0; j < Q; j++) {
        i64 l = queries[j][0];
        i64 r = queries[j][1];
        i64 k = queries[j][2];
        i64 v = queries[j][3];
        for (i64 idx = l; idx <= r; idx += k) {
            a[idx] = (a[idx] * v) % 1000000007LL;
        }
    }
    i64 ans = 0;
    for (i64 i = 0; i < N; i++) {
        ans ^= a[i];
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 state = 3653;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        for (i64 i = 0; i < N; i++) {
            nums[i] = 1
                + next_random(&state) % 1000000000LL;
        }
        for (i64 j = 0; j < Q; j++) {
            i64 l = next_random(&state) % 1000;
            queries[j][0] = l;
            queries[j][1] = l
                + next_random(&state) % (1000 - l);
            queries[j][2] = 1
                + next_random(&state) % 16;
            queries[j][3] = 1
                + next_random(&state) % 100000;
        }
        i64 ans = xor_after_queries();
        check = (check * 131 + ans) % 1000000007LL;
    }
    printf("120 cases: checksum %lld\n", check);
    return 0;
}
