#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int *shuffle(const int *nums, int n) {
    int *out = malloc(sizeof(int) * 2 * n);
    for (int i = 0; i < n; i++) {
        out[2 * i] = nums[i];
        out[2 * i + 1] = nums[i + n];
    }
    return out;
}

static int64_t seed = 1470;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int *arrays = malloc(sizeof(int) * 1000 * 1000);
    for (int p = 0; p < 1000; p++)
        for (int i = 0; i < 1000; i++) arrays[p * 1000 + i] = (int)(1 + next_random() % 1000);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int p = 0; p < 1000; p++) {
            int k = (int)(check % 1000);
            arrays[p * 1000 + k] = (int)(1 + (check / 7) % 1000);
            int *got = shuffle(arrays + p * 1000, 500);
            int64_t s = 0;
            for (int j = 0; j < 1000; j++) s += (int64_t)got[j] * (j + 1);
            free(got);
            check = (check * 31 + s + pass) % 1000000007;
        }
    }
    printf("200 passes over 1000 arrays of 1000 values: checksum %lld\n", (long long)check);
    free(arrays);
    return 0;
}
