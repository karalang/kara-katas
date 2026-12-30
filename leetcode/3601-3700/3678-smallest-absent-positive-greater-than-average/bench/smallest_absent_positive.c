/*
 * Bench for LeetCode #3678: the star arm on
 * 20000 cases generated in the loop. Each case
 * is 100 elements -- the length ceiling -- with
 * values in -100..100, the full value range,
 * drawn one per element from the LCG seeded
 * 3678, state = (state * 1103515245 + 12345) %
 * 2147483648, value = -100 + (state / 65536) %
 * 201. Each case runs the full star arm: the
 * Set build, the sum, and the membership scan
 * from max(1, floor(avg) + 1). Generation is
 * inside the timed region for every
 * implementation. The sink folds every answer
 * as check = (check * 131 + ans) % 1000000007
 * and prints "20000 cases: checksum N".
 *

 *
 * The C mirror keeps the input in a flat static
 * array and the set in a flat open-addressing
 * hash table (256 slots, linear probing,
 * cleared per case) where the other mirrors
 * allocate a vector and a hash set per case;
 * the generation, the membership scan and the
 * floored start (adjusted by hand, since C
 * division truncates toward zero) are the same.
 *

 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXN 100
#define SLOTS 256
#define EMPTY 1000000LL

static i64 nums[MAXN];
static i64 table[SLOTS];

static i64 slot_of(i64 x) {
    unsigned long long h =
        (unsigned long long)(x + 1000)
        * 2654435761ULL;
    return (i64)(h >> 56) & (SLOTS - 1);
}

static void set_insert(i64 x) {
    i64 i = slot_of(x);
    while (table[i] != EMPTY && table[i] != x) {
        i = (i + 1) & (SLOTS - 1);
    }
    table[i] = x;
}

static int set_contains(i64 x) {
    i64 i = slot_of(x);
    while (table[i] != EMPTY) {
        if (table[i] == x) return 1;
        i = (i + 1) & (SLOTS - 1);
    }
    return 0;
}

static i64 smallest_absent_positive(i64 n) {
    for (i64 i = 0; i < SLOTS; i++) {
        table[i] = EMPTY;
    }
    i64 sum = 0;
    for (i64 i = 0; i < n; i++) {
        set_insert(nums[i]);
        sum += nums[i];
    }
    /* Floor division: C truncates toward
     * zero, so step down when a negative
     * sum is not divisible by n. */
    i64 start = sum / n + 1;
    if (sum % n != 0 && sum < 0) start--;
    i64 candidate = start > 1 ? start : 1;
    while (set_contains(candidate)) {
        candidate++;
    }
    return candidate;
}

int main(void) {
    i64 state = 3678;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = -100 + (state / 65536) % 201;
        }
        i64 ans = smallest_absent_positive(MAXN);
        check = (check * 131 + ans) % MOD;
    }
    printf("20000 cases: checksum %lld\n", check);
    return 0;
}
