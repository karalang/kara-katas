// LeetCode #3229 -- work on the differences d = target - nums. One
// operation moves a stretch of d by 1 toward 0, so where d keeps its
// sign a place can ride the operations of its left neighbour and pays
// only what it rises above it; where the sign turns, or at the start,
// it pays its whole size. One pass. O(n)
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t abs64(int64_t x) { return x < 0 ? -x : x; }

static int64_t minimum_operations(const int64_t *nums, const int64_t *target, int64_t n) {
    int64_t total = 0, previous = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t d = target[i] - nums[i];
        if ((d > 0 && previous > 0) || (d < 0 && previous < 0)) {
            int64_t rise = abs64(d) - abs64(previous);
            if (rise > 0) total += rise;
        } else {
            total += abs64(d);
        }
        previous = d;
    }
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { PAIRS = 10, N = 100000 };
    int64_t seed = 3229;
    int64_t *nums[PAIRS], *target[PAIRS];
    for (int p = 0; p < PAIRS; p++) {
        nums[p] = malloc(N * sizeof(int64_t));
        target[p] = malloc(N * sizeof(int64_t));
        for (int i = 0; i < N; i++) nums[p][i] = 50000000 + next_random(&seed) % 1000;
        int64_t lean = 0;
        for (int i = 0; i < N; i++) {
            if (next_random(&seed) % 50 == 0) lean = next_random(&seed) % 2000 - 1000;
            int64_t wobble = next_random(&seed) % 200 - 100;
            target[p][i] = nums[p][i] + lean + wobble;
        }
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 25; r++) {
        for (int p = 0; p < PAIRS; p++) {
            int64_t ops = minimum_operations(nums[p], target[p], N);
            total += ops;
            check = (check * 31 + ops) % 1000000007;
        }
    }
    printf("10 pairs of 100000 values, 25 rounds: operation sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int p = 0; p < PAIRS; p++) {
        free(nums[p]);
        free(target[p]);
    }
    return 0;
}
