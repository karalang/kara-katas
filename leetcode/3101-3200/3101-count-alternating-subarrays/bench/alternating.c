// LeetCode #3101 bench -- the ★ arm's mirror: a running alternating run
// length, reset to 1 wherever two neighbours match, added up.
#include <stdio.h>
#include <stdlib.h>

static long long count_alternating_subarrays(const long long *nums, long n) {
    long long run = 0, total = 0;
    for (long i = 0; i < n; i++) {
        if (i > 0 && nums[i] != nums[i - 1])
            run += 1;
        else
            run = 1;
        total += run;
    }
    return total;
}

static long long seed = 3101;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 16;
    const long size = 1000000;
    long long *cases = malloc(sizeof(long long) * count * size);
    for (int r = 0; r < count; r++) {
        // each value flipped from the last with chance (90 + r) in 100
        long long *nums = cases + (long)r * size;
        nums[0] = 0;
        for (long j = 1; j < size; j++) {
            long long last = nums[j - 1];
            nums[j] = next_random() % 100 < 90 + r ? 1 - last : last;
        }
    }
    long long check = 0;
    for (int r = 0; r < count; r++)
        check = (check * 31 + count_alternating_subarrays(cases + (long)r * size, size)) % 1000000007;
    printf("%d arrays of %ld values: checksum %lld\n", count, size, check);
    free(cases);
    return 0;
}
