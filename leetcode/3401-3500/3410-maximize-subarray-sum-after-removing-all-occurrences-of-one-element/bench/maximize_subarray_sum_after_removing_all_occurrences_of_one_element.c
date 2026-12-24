// LeetCode #3410 bench -- C: the star arm (one
// prefix sweep with an adjusted minimum prefix,
// `modified_min` the minimum over seen negative values
// of count * x plus the smallest adjusted prefix) on
// 40 queries from the LCG, each of length 100000 (the
// constraint maximum) with values in -100..100, so about
// half the elements are negative candidates whose
// per-value state is updated. The checksum folds in
// each answer. The map is a small open-addressing hash
// table keyed by the negative value, cleared between
// queries by resetting only the slots it filled.
#include <stdio.h>
#include <stdlib.h>

#define TABLE_SIZE 4096

static long long slot_for(long long *keys, long long key) {
    unsigned long long h =
        (unsigned long long)(key * -1) * 2654435761ULL >> 20;
    long long slot = (long long)(h & (TABLE_SIZE - 1));
    while (keys[slot] != 0 && keys[slot] != key) {
        slot = (slot + 1) & (TABLE_SIZE - 1);
    }
    return slot;
}

static long long max_subarray_sum(const long long *nums, long long n,
                                  long long *keys, long long *counts,
                                  long long *stored, long long *filled) {
    if (n == 0) {
        return 0;
    }
    long long ans = nums[0];
    for (long long i = 1; i < n; i++) {
        if (nums[i] > ans) {
            ans = nums[i];
        }
    }
    long long prefix = 0;
    long long min_prefix = 0;
    long long modified_min = 0;
    long long nfilled = 0;
    for (long long i = 0; i < n; i++) {
        long long num = nums[i];
        prefix += num;
        if (prefix - modified_min > ans) {
            ans = prefix - modified_min;
        }
        if (num < 0) {
            long long slot = slot_for(keys, num);
            if (keys[slot] == 0) {
                keys[slot] = num;
                counts[slot] = 0;
                stored[slot] = 0;
                filled[nfilled++] = slot;
            }
            counts[slot] += 1;
            long long s = stored[slot] < min_prefix
                              ? stored[slot]
                              : min_prefix;
            stored[slot] = s + num;
            if (counts[slot] * num < modified_min) {
                modified_min = counts[slot] * num;
            }
            if (stored[slot] < modified_min) {
                modified_min = stored[slot];
            }
        }
        if (prefix < min_prefix) {
            min_prefix = prefix;
        }
    }
    for (long long i = 0; i < nfilled; i++) {
        keys[filled[i]] = 0;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3410;
    long long check = 0;
    long long *nums = malloc(100000 * sizeof(long long));
    long long *keys = calloc(TABLE_SIZE, sizeof(long long));
    long long *counts = malloc(TABLE_SIZE * sizeof(long long));
    long long *stored = malloc(TABLE_SIZE * sizeof(long long));
    long long *filled = malloc(TABLE_SIZE * sizeof(long long));
    for (int q = 0; q < 40; q++) {
        for (int i = 0; i < 100000; i++) {
            nums[i] = -100 + next_random(&seed) % 201;
        }
        check = (check * 131
                 + max_subarray_sum(nums, 100000, keys, counts,
                                    stored, filled))
                % 1000000007;
        if (check < 0) {
            check += 1000000007;
        }
    }
    free(nums);
    free(keys);
    free(counts);
    free(stored);
    free(filled);
    printf("40 queries: checksum %lld\n", check);
    return 0;
}
