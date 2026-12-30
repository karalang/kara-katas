/*
 * Bench for LeetCode #3676: the star arm on 100
 * cases generated in the loop. Each case is
 * 100000 elements -- the length ceiling -- a
 * distinct permutation built from the LCG seeded
 * 3676, state = (state * 1103515245 + 12345) %
 * 2147483648, one step per case giving an offset
 * state % 100000, element i equal to (((i * 7919
 * + offset) % 100000) + 1) * 10000: 7919 is
 * coprime to 100000, so the residues are a
 * permutation of 0..99999 and the values span
 * 10000..1000000000, touching the value ceiling.
 * Each case runs the full star arm, the
 * decreasing-stack pass. Generation is inside
 * the timed region for every implementation. The
 * sink folds every answer as check = (check *
 * 131 + ans) % 1000000007 and prints "100 cases:
 * checksum N".
 * The C mirror keeps the input and the stack in
 * flat static arrays where the other mirrors
 * allocate a vector per case; the generation
 * and the stack pass are the same.
 *
 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXN 100000

static i64 nums[MAXN];
static i64 stack[MAXN];

static i64 bowl_subarrays(i64 n) {
    i64 depth = 0;
    i64 ans = 0;
    for (i64 i = 0; i < n; i++) {
        i64 x = nums[i];
        while (depth > 0
                && stack[depth - 1] < x) {
            depth--;
            if (depth > 0) ans++;
        }
        stack[depth++] = x;
    }
    return ans;
}

int main(void) {
    i64 state = 3676;
    i64 check = 0;
    for (i64 c = 0; c < 100; c++) {
        state = (state * 1103515245
            + 12345) % 2147483648;
        i64 offset = state % 100000;
        for (i64 i = 0; i < MAXN; i++) {
            nums[i] = (((i * 7919 + offset)
                % 100000) + 1) * 10000;
        }
        i64 ans = bowl_subarrays(MAXN);
        check = (check * 131 + ans) % MOD;
    }
    printf("100 cases: checksum %lld\n", check);
    return 0;
}
