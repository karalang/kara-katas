// LeetCode #3105 bench -- the ★ arm's mirror: one pass keeping the
// lengths of the strictly rising and strictly falling runs ending at
// each value.
#include <stdio.h>
#include <stdlib.h>

static long long longest_monotonic_subarray(const long long *nums, long n) {
    long long rising = 1, falling = 1, best = 1;
    for (long i = 1; i < n; i++) {
        if (nums[i] > nums[i - 1]) {
            rising += 1;
            falling = 1;
        } else if (nums[i] < nums[i - 1]) {
            falling += 1;
            rising = 1;
        } else {
            rising = 1;
            falling = 1;
        }
        if (rising > best) best = rising;
        if (falling > best) best = falling;
    }
    return best;
}

static long long seed = 3105;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 12;
    const long size = 1000000;
    long long *cases = malloc(sizeof(long long) * count * size);
    for (int r = 0; r < count; r++) {
        // a walk that steps up with chance (50 + r) in 100, else down,
        // level one time in 20
        long long *nums = cases + (long)r * size;
        nums[0] = 0;
        for (long j = 1; j < size; j++) {
            long long roll = next_random() % 100;
            long long step = roll < 5 ? 0 : (roll < 55 + r ? 1 : -1);
            nums[j] = nums[j - 1] + step;
        }
    }
    long long check = 0;
    for (int r = 0; r < count; r++)
        check = (check * 31 + longest_monotonic_subarray(cases + (long)r * size, size)) % 1000000007;
    printf("%d walks of %ld values: checksum %lld\n", count, size, check);
    free(cases);
    return 0;
}
