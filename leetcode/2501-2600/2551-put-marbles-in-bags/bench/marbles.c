// LeetCode #2551 bench, C: the ★ arm (the neighbour sums sorted, the
// k - 1 largest less the k - 1 smallest) over 5 arrays of 100000
// weights, 10 passes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define ARRAYS 5
#define LEN 100000

static int64_t seed = 2551;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t put_marbles(const int64_t *w, int64_t n, int64_t k) {
    static int64_t pairs[LEN];
    int64_t m = n - 1;
    for (int64_t i = 0; i < m; i++) pairs[i] = w[i] + w[i + 1];
    qsort(pairs, m, sizeof(int64_t), cmp);
    int64_t diff = 0;
    for (int64_t c = 0; c < k - 1; c++) diff += pairs[m - 1 - c] - pairs[c];
    return diff;
}

int main(void) {
    static int64_t arrays[ARRAYS][LEN];
    for (int a = 0; a < ARRAYS; a++)
        for (int i = 0; i < LEN; i++) arrays[a][i] = wide_random() % 1000000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % ARRAYS, k = pass * 9973 + 1;
        for (int64_t i = 0; i < ARRAYS; i++) {
            int64_t a = put_marbles(arrays[(start + i) % ARRAYS], LEN, k);
            check = (check * 31 + a % 1000000007 + pass) % 1000000007;
        }
    }
    printf("10 passes over 5 arrays of 100000 weights: checksum %lld\n", (long long)check);
    return 0;
}
