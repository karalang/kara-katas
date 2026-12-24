// LeetCode #3396 bench -- C: the star arm (scan from
// the right with a set of seen values; the first repeat met,
// at index i, gives i / 3 + 1 operations) on 10000 random
// arrays from the LCG: 1000..1500 values in 0..32767, so the
// first repeat from the right turns up after a few hundred
// inserts and most of each array is never scanned. The
// checksum folds in each answer. The set is a small
// open-addressing hash table, cleared between cases by
// resetting only the slots it filled.
#include <stdio.h>
#include <stdlib.h>

#define TABLE_SIZE 4096

static long long minimum_operations(const long long *nums, long long n,
                                    long long *table, long long *filled) {
    long long nfilled = 0;
    long long answer = 0;
    for (long long i = n - 1; i >= 0; i--) {
        long long v = nums[i];
        unsigned long long h =
            ((unsigned long long)v * 2654435761ULL) >> 20;
        long long slot = (long long)(h & (TABLE_SIZE - 1));
        while (table[slot] != -1 && table[slot] != v) {
            slot = (slot + 1) & (TABLE_SIZE - 1);
        }
        if (table[slot] == v) {
            answer = i / 3 + 1;
            break;
        }
        table[slot] = v;
        filled[nfilled++] = slot;
    }
    for (long long i = 0; i < nfilled; i++) {
        table[filled[i]] = -1;
    }
    return answer;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3396;
    long long check = 0;
    long long *nums = malloc(1500 * sizeof(long long));
    long long *table = malloc(TABLE_SIZE * sizeof(long long));
    long long *filled = malloc(TABLE_SIZE * sizeof(long long));
    for (long long i = 0; i < TABLE_SIZE; i++) {
        table[i] = -1;
    }
    for (int c = 0; c < 10000; c++) {
        long long n = 1000 + next_random(&seed) % 501;
        for (long long i = 0; i < n; i++) {
            nums[i] = next_random(&seed);
        }
        check = (check * 131 + minimum_operations(nums, n, table, filled)) %
                1000000007;
    }
    free(nums);
    free(table);
    free(filled);
    printf("10000 random cases: checksum %lld\n", check);
    return 0;
}
