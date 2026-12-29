/*
 * Bench for LeetCode #3641: the star arm on
 * 20 queries, each at the constraint ceiling
 * of n = 100000, generated in the loop from
 * the LCG seeded 3641 -- state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536 -- continuing across queries.
 * Each query first draws k uniform in 20..69,
 * then 100000 values uniform in 1..20000,
 * inside the constraint range. With about
 * fifty repeating values allowed over a
 * 20000-value pool the longest window is
 * roughly 1200..2000 long, so the left edge
 * advances through almost the whole array and
 * both map updates and the shrink loop do
 * real work on every query. Generation is
 * inside the timed region for every
 * implementation. The sink folds every answer
 * as check = (check * 131 + ans) % 1000000007
 * and prints "20 cases: checksum N".
 *
 * C has no hash map, so the window counts
 * live in a small open-addressing table
 * (linear probing, capacity 65536, at most
 * 20000 distinct values in this workload);
 * the sliding window and its transition
 * counters are the star arm's.
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

#define TABLE_CAP 65536

typedef struct {
    i64 key;
    i64 count;
    int used;
} Slot;

static Slot *slot_for(Slot *table, i64 key) {
    uint64_t h = (uint64_t)key
        * 11400714819323198485ULL;
    size_t idx = (size_t)(h >> 48)
        & (TABLE_CAP - 1);
    while (table[idx].used
            && table[idx].key != key) {
        idx = (idx + 1) & (TABLE_CAP - 1);
    }
    table[idx].used = 1;
    table[idx].key = key;
    return &table[idx];
}

static i64 longest_subarray(const i64 *nums,
        i64 n, i64 k, Slot *table) {
    memset(table, 0,
        TABLE_CAP * sizeof(Slot));
    i64 left = 0;
    i64 repeating = 0;
    i64 ans = 0;
    for (i64 right = 0; right < n; right++) {
        Slot *s = slot_for(table, nums[right]);
        s->count += 1;
        if (s->count == 2) {
            repeating++;
        }
        while (repeating > k) {
            Slot *ls =
                slot_for(table, nums[left]);
            if (ls->count == 2) {
                repeating--;
            }
            ls->count -= 1;
            left++;
        }
        if (right - left + 1 > ans) {
            ans = right - left + 1;
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *nums = malloc(100000 * sizeof(i64));
    Slot *table =
        malloc(TABLE_CAP * sizeof(Slot));
    i64 state = 3641;
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        i64 k = 20 + next_random(&state) % 50;
        for (i64 i = 0; i < 100000; i++) {
            nums[i] =
                1 + next_random(&state) % 20000;
        }
        i64 got = longest_subarray(nums,
            100000, k, table);
        check = (check * 131 + got)
            % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    free(nums);
    free(table);
    return 0;
}
