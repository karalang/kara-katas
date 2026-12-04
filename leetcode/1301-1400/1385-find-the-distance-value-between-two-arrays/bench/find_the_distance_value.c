// LeetCode #1385 bench -- C: the ★ arm: arr2 sorted, then for each value
// of arr1 the first value of arr2 at or past x - d found by binary
// search; x counts when there is none or it lies past x + d.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 500

static int arr1[N], arr2[N], sorted[N];

static int by_value(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

static int find_the_distance_value(int d) {
    memcpy(sorted, arr2, sizeof sorted);
    qsort(sorted, N, sizeof(int), by_value);
    int count = 0;
    for (int i = 0; i < N; i++) {
        int x = arr1[i];
        // the first value at or past x - d
        int lo = 0, hi = N;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] < x - d) lo = mid + 1;
            else hi = mid;
        }
        if (lo == N || sorted[lo] > x + d) count++;
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1385;
    for (int i = 0; i < N; i++) {
        arr1[i] = (int)(next_random(&seed) % 2001 - 1000);
        arr2[i] = (int)(next_random(&seed) % 2001 - 1000);
    }
    int64_t check = 0;
    for (int round = 0; round < 40000; round++) {
        seed = (seed + check) % 2147483648LL;
        int i = (int)(next_random(&seed) % N);
        arr1[i] = (int)(next_random(&seed) % 2001 - 1000);
        int j = (int)(next_random(&seed) % N);
        arr2[j] = (int)(next_random(&seed) % 2001 - 1000);
        int d = (int)(next_random(&seed) % 101);
        check = (check * 131 + find_the_distance_value(d)) % 1000000007;
    }
    printf("40000 rounds over 500 by 500 values: checksum %lld\n", (long long)check);
    return 0;
}
