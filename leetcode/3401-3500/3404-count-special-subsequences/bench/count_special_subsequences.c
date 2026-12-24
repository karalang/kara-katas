// LeetCode #3404 bench -- C: the star arm (sweep r, map
// from reduced ratio nums[p] / nums[q] to left-pair
// counts, probe with nums[s] / nums[r]) on 10 random
// arrays from the LCG: length 1000, values in 1..10, so
// reduced ratios repeat constantly and most probes hit.
// The checksum folds in each answer. Generation is inside
// the timed region for every implementation. The map is
// a small open-addressing hash table keyed by the reduced
// pair encoded as num * 1001 + den (both parts are at
// most 1000 after reduction), cleared between cases by
// resetting only the slots it filled.
#include <stdio.h>
#include <stdlib.h>

#define TABLE_SIZE 8192

static long long gcd(long long a, long long b) {
    while (b != 0) {
        long long t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static long long reduced_key(long long a, long long b) {
    long long g = gcd(a, b);
    return (a / g) * 1001 + (b / g);
}

static long long slot_for(long long *keys, long long key) {
    unsigned long long h =
        (unsigned long long)key * 2654435761ULL >> 19;
    long long slot = (long long)(h & (TABLE_SIZE - 1));
    while (keys[slot] != -1 && keys[slot] != key) {
        slot = (slot + 1) & (TABLE_SIZE - 1);
    }
    return slot;
}

static long long number_of_subsequences(const long long *nums, long long n,
                                        long long *keys, long long *counts,
                                        long long *filled) {
    long long nfilled = 0;
    long long ans = 0;
    for (long long r = 0; r < n; r++) {
        long long q = r - 2;
        if (q >= 2) {
            for (long long p = 0; p < q - 1; p++) {
                long long key = reduced_key(nums[p], nums[q]);
                long long slot = slot_for(keys, key);
                if (keys[slot] == -1) {
                    keys[slot] = key;
                    counts[slot] = 0;
                    filled[nfilled++] = slot;
                }
                counts[slot]++;
            }
        }
        for (long long s = r + 2; s < n; s++) {
            long long key = reduced_key(nums[s], nums[r]);
            long long slot = slot_for(keys, key);
            if (keys[slot] == key) {
                ans += counts[slot];
            }
        }
    }
    for (long long i = 0; i < nfilled; i++) {
        keys[filled[i]] = -1;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3404;
    long long check = 0;
    long long *nums = malloc(1000 * sizeof(long long));
    long long *keys = malloc(TABLE_SIZE * sizeof(long long));
    long long *counts = malloc(TABLE_SIZE * sizeof(long long));
    long long *filled = malloc(TABLE_SIZE * sizeof(long long));
    for (long long i = 0; i < TABLE_SIZE; i++) {
        keys[i] = -1;
    }
    for (int c = 0; c < 10; c++) {
        for (long long i = 0; i < 1000; i++) {
            nums[i] = 1 + next_random(&seed) % 10;
        }
        check = (check * 131 +
                 number_of_subsequences(nums, 1000, keys, counts, filled)) %
                1000000007;
    }
    free(nums);
    free(keys);
    free(counts);
    free(filled);
    printf("10 random cases: checksum %lld\n", check);
    return 0;
}
