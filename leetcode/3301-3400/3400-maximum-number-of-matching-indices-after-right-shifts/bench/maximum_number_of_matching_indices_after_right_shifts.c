// LeetCode #3400 bench -- C: the star arm (count offset
// votes: each equal pair (i, j) votes for shift
// (j - i) mod n, via a value-to-indices map) on 500 random
// array pairs from the LCG: length 2000..2500, values in
// 0..32767, so equal pairs are sparse (about n^2/32768 per
// case) and the work is building the index map. The
// checksum folds in each answer. The map is a small
// open-addressing hash table from value to the head of a
// linked list of indices (threaded through `next`), cleared
// between cases by resetting only the slots it filled; the
// per-shift vote counts are a plain array of length n.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TABLE_SIZE 8192

static long long maximum_matching_indices(const long long *nums1,
                                          const long long *nums2, long long n,
                                          long long *keys, long long *heads,
                                          long long *filled, long long *next,
                                          long long *counts) {
    long long nfilled = 0;
    for (long long j = 0; j < n; j++) {
        long long v = nums2[j];
        unsigned long long h =
            ((unsigned long long)v * 2654435761ULL) >> 19;
        long long slot = (long long)(h & (TABLE_SIZE - 1));
        while (keys[slot] != -1 && keys[slot] != v) {
            slot = (slot + 1) & (TABLE_SIZE - 1);
        }
        if (keys[slot] == -1) {
            keys[slot] = v;
            heads[slot] = -1;
            filled[nfilled++] = slot;
        }
        next[j] = heads[slot];
        heads[slot] = j;
    }
    memset(counts, 0, (size_t)n * sizeof(long long));
    long long best = 0;
    for (long long i = 0; i < n; i++) {
        long long v = nums1[i];
        unsigned long long h =
            ((unsigned long long)v * 2654435761ULL) >> 19;
        long long slot = (long long)(h & (TABLE_SIZE - 1));
        while (keys[slot] != -1 && keys[slot] != v) {
            slot = (slot + 1) & (TABLE_SIZE - 1);
        }
        if (keys[slot] == v) {
            for (long long j = heads[slot]; j != -1; j = next[j]) {
                long long k = (j - i + n) % n;
                if (++counts[k] > best) {
                    best = counts[k];
                }
            }
        }
    }
    for (long long i = 0; i < nfilled; i++) {
        keys[filled[i]] = -1;
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3400;
    long long check = 0;
    long long *nums1 = malloc(2500 * sizeof(long long));
    long long *nums2 = malloc(2500 * sizeof(long long));
    long long *keys = malloc(TABLE_SIZE * sizeof(long long));
    long long *heads = malloc(TABLE_SIZE * sizeof(long long));
    long long *filled = malloc(TABLE_SIZE * sizeof(long long));
    long long *next = malloc(2500 * sizeof(long long));
    long long *counts = malloc(2500 * sizeof(long long));
    for (long long i = 0; i < TABLE_SIZE; i++) {
        keys[i] = -1;
    }
    for (int c = 0; c < 500; c++) {
        long long n = 2000 + next_random(&seed) % 501;
        for (long long i = 0; i < n; i++) {
            nums1[i] = next_random(&seed);
        }
        for (long long i = 0; i < n; i++) {
            nums2[i] = next_random(&seed);
        }
        check = (check * 131 +
                 maximum_matching_indices(nums1, nums2, n, keys, heads,
                                          filled, next, counts)) %
                1000000007;
    }
    free(nums1);
    free(nums2);
    free(keys);
    free(heads);
    free(filled);
    free(next);
    free(counts);
    printf("500 random cases: checksum %lld\n", check);
    return 0;
}
