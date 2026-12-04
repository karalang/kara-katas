// LeetCode #1389 bench -- C: the ★ arm: each value put in at its index,
// the values after it moved up one with memmove.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100

static int nums[N], index_[N];

static int *create_target_array(void) {
    int *target = malloc(N * sizeof(int));
    int size = 0;
    for (int i = 0; i < N; i++) {
        int at = index_[i];
        memmove(target + at + 1, target + at, (size_t)(size - at) * sizeof(int));
        target[at] = nums[i];
        size++;
    }
    return target;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1389;
    for (int i = 0; i < N; i++) {
        nums[i] = (int)(next_random(&seed) % 101);
        index_[i] = (int)(next_random(&seed) % (i + 1));
    }
    int64_t check = 0;
    for (int round = 0; round < 400000; round++) {
        seed = (seed + check) % 2147483648LL;
        int i = (int)(next_random(&seed) % N);
        nums[i] = (int)(next_random(&seed) % 101);
        index_[i] = (int)(next_random(&seed) % (i + 1));
        int *target = create_target_array();
        check = (check * 131 + target[i] + 7 * (int64_t)target[N - 1 - i]) % 1000000007;
        free(target);
    }
    printf("400000 rounds over 100 values: checksum %lld\n", (long long)check);
    return 0;
}
