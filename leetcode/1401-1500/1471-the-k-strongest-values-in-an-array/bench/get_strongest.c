#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

static int *get_strongest(const int *arr, int n, int k) {
    int *sorted = malloc(sizeof(int) * n);
    memcpy(sorted, arr, sizeof(int) * n);
    qsort(sorted, n, sizeof(int), cmp_int);
    int m = sorted[(n - 1) / 2];
    int lo = 0, hi = n - 1, len = 0;
    int *out = malloc(sizeof(int) * k);
    while (len < k) {
        if (m - sorted[lo] > sorted[hi] - m) out[len++] = sorted[lo++];
        else out[len++] = sorted[hi--];
    }
    free(sorted);
    return out;
}

static int64_t seed = 1471;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int *arrays = malloc(sizeof(int) * 100 * 10000);
    for (int p = 0; p < 100; p++)
        for (int i = 0; i < 10000; i++) arrays[p * 10000 + i] = (int)(next_random() % 200001 - 100000);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 20; pass++) {
        for (int p = 0; p < 100; p++) {
            int i = (int)(check % 10000);
            arrays[p * 10000 + i] = (int)(check / 7 % 200001 - 100000);
            int *got = get_strongest(arrays + p * 10000, 10000, 5000);
            int64_t s = 0;
            for (int j = 0; j < 5000; j++) {
                int64_t v = (int64_t)got[j] + 200000;
                s += v * v;
            }
            free(got);
            check = (check * 31 + s % 1000000007 + pass) % 1000000007;
        }
    }
    printf("20 passes over 100 arrays of 10^4 values: checksum %lld\n", (long long)check);
    free(arrays);
    return 0;
}
