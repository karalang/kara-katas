// LeetCode #1874 bench -- C: the star arm (sort ascending against
// descending, pair, sum) on 100 rounds of 20000 numbers from 1 to 100
// in each array, drawn from the LCG.
#include <stdio.h>
#include <stdlib.h>

#define N 20000

static int a[N], b[N];

static int cmp_asc(const void *x, const void *y) {
    int u = *(const int *)x, v = *(const int *)y;
    return (u > v) - (u < v);
}

static int cmp_desc(const void *x, const void *y) {
    int u = *(const int *)x, v = *(const int *)y;
    return (v > u) - (v < u);
}

int main(void) {
    long long seed = 1874;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            a[i] = 1 + (int)((seed / 65536) % 100);
        }
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            b[i] = 1 + (int)((seed / 65536) % 100);
        }
        qsort(a, N, sizeof(int), cmp_asc);
        qsort(b, N, sizeof(int), cmp_desc);
        long long got = 0;
        for (int i = 0; i < N; i++) got += (long long)a[i] * b[i];
        check = (check * 131 + got) % 1000000007;
    }
    printf("100 rounds of 20000 numbers: checksum %lld\n", check);
    return 0;
}
