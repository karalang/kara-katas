/*
 * Bench for LeetCode #3682: the star arm on
 * 20 cases generated in the loop. Each case
 * is two arrays of 100000 -- the length
 * ceiling -- drawn from the 20001 values
 * -10000..10000 by the LCG seeded 3682,
 * state = (state * 1103515245 + 12345) %
 * 2147483648, continuing across cases and
 * across the two arrays, one step per
 * element giving (state / 65536) % 20001 -
 * 10000. About 19900 distinct values land
 * in nums2's first-index map and nearly
 * every nums1 element finds its value
 * there, so both the map build and the
 * lookup scan run hot; the answers land
 * between 38 and 299. Generation is inside
 * the timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + ans + 1)
 * % 1000000007 and prints "20 cases:
 * checksum N". C has no hash map, so the
 * first indices live in a small
 * open-addressing table (linear probing,
 * capacity 65536, at most 20001 distinct
 * values in this workload) and the two
 * arrays in flat static arrays; the
 * first-index build and lookup scan are the
 * star arm's.
 */

#include <stdio.h>
#include <stdint.h>
#include <string.h>

typedef int64_t i64;

#define MOD 1000000007LL
#define MAXN 100000
#define TABLE_CAP 65536

typedef struct {
    i64 key;
    i64 first;
    int used;
} Slot;

static i64 nums1[MAXN];
static i64 nums2[MAXN];
static Slot table[TABLE_CAP];

static Slot *find_slot(i64 key) {
    uint64_t h = (uint64_t)(key + 10000)
        * 11400714819323198485ULL;
    size_t idx = (size_t)(h >> 48)
        & (TABLE_CAP - 1);
    while (table[idx].used
            && table[idx].key != key) {
        idx = (idx + 1) & (TABLE_CAP - 1);
    }
    return &table[idx];
}

static i64 minimum_sum(i64 n) {
    memset(table, 0, sizeof(table));
    for (i64 j = 0; j < n; j++) {
        Slot *slot = find_slot(nums2[j]);
        if (!slot->used) {
            slot->used = 1;
            slot->key = nums2[j];
            slot->first = j;
        }
    }
    i64 best = -1;
    for (i64 i = 0; i < n; i++) {
        Slot *slot = find_slot(nums1[i]);
        if (slot->used) {
            i64 cand = i + slot->first;
            if (best == -1 || cand < best) {
                best = cand;
            }
        }
    }
    return best;
}

int main(void) {
    i64 state = 3682;
    i64 check = 0;
    for (i64 c = 0; c < 20; c++) {
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245LL
                + 12345) % 2147483648LL;
            nums1[i] = (state / 65536)
                % 20001 - 10000;
        }
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245LL
                + 12345) % 2147483648LL;
            nums2[i] = (state / 65536)
                % 20001 - 10000;
        }
        i64 ans = minimum_sum(MAXN);
        check = (check * 131 + ans + 1) % MOD;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
