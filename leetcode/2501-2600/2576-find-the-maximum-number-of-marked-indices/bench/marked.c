/* LeetCode #2576: Find the Maximum Number of Marked Indices -- the ★ arm's
 * two pointers over the sorted halves, benched; mirrors marked.kara. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 100
#define N 2000

static int64_t seed = 2576;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t draw(void) {
    int64_t hi = next_random();
    return (hi * 32768 + next_random()) % 1000000000 + 1;
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t max_marked(const int64_t *nums, int n) {
    int64_t *sorted = malloc(sizeof(int64_t) * n);
    memcpy(sorted, nums, sizeof(int64_t) * n);
    qsort(sorted, n, sizeof(int64_t), cmp);
    int j = n - n / 2;
    int64_t pairs = 0;
    for (int i = 0; i < n / 2; i++) {
        while (j < n && 2 * sorted[i] > sorted[j]) j++;
        if (j == n) break;
        pairs++;
        j++;
    }
    free(sorted);
    return 2 * pairs;
}

int main(void) {
    static int64_t arrays[COUNT][N];
    for (int a = 0; a < COUNT; a++)
        for (int i = 0; i < N; i++) arrays[a][i] = draw();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 100; pass++) {
        for (int a = 0; a < COUNT; a++) {
            int64_t at = next_random() % N;
            arrays[a][at] = draw();
        }
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++)
            check = (check * 31 + max_marked(arrays[(start + i) % COUNT], N) + pass) % 1000000007;
    }
    printf("100 passes over 100 arrays of 2000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
