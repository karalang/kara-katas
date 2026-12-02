// LeetCode #3011: Find if Array Can Be Sorted -- the bench twin of
// sortable.kara: one pass over the runs of neighbours sharing a set-bit
// count, each run's smallest checked against the previous run's largest.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3011;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int by_value(const void *p, const void *q) {
    int64_t a = *(const int64_t *)p, b = *(const int64_t *)q;
    return (a > b) - (a < b);
}

static int can_sort_array(const int64_t *nums, int64_t n) {
    int64_t before = 0, low = nums[0], high = nums[0];
    for (int64_t i = 1; i < n; i++) {
        if (__builtin_popcountll((uint64_t)nums[i]) == __builtin_popcountll((uint64_t)nums[i - 1])) {
            if (nums[i] < low) {
                low = nums[i];
            }
            if (nums[i] > high) {
                high = nums[i];
            }
        } else {
            if (low < before) {
                return 0;
            }
            before = high;
            low = nums[i];
            high = nums[i];
        }
    }
    return low >= before;
}

int main(void) {
    const int64_t count = 100000, rounds = 2;
    int64_t *cases = malloc(sizeof *cases * count * 100);
    for (int64_t c = 0; c < count; c++) {
        int64_t *nums = cases + c * 100, kind = c % 4;
        for (int i = 0; i < 100; i++) {
            switch (kind) {
            case 0: nums[i] = (int64_t)1 << (next_random() % 8); break;
            case 1: nums[i] = 1 + next_random() % 3; break;
            case 2: nums[i] = 1 + next_random() % 8; break;
            default: nums[i] = 1 + next_random() % 255; break;
            }
        }
        if (kind == 3) {
            qsort(nums, 100, sizeof *nums, by_value);
            int64_t i = next_random() % 100;
            int64_t j = next_random() % 100;
            int64_t t = nums[i];
            nums[i] = nums[j];
            nums[j] = t;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + (can_sort_array(cases + c * 100, 100) ? 2 : 1) + round) % 1000000007;
        }
    }
    printf("%lld arrays of 100 values, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}
