// LeetCode #1478: Allocate Mailboxes -- bench, C mirror of
// min_distance.kara. The sorted copy, the cost table (one malloc'ed block
// a row) and the two rows of the house table are malloc'ed each call, as
// the Kāra and Rust ones are made.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_i32(const void *a, const void *b) {
    int32_t x = *(const int32_t *)a, y = *(const int32_t *)b;
    return (x > y) - (x < y);
}

static int32_t min_distance(const int32_t *houses, int64_t n, int32_t k) {
    int32_t *h = malloc(sizeof(int32_t) * n);
    memcpy(h, houses, sizeof(int32_t) * n);
    qsort(h, n, sizeof(int32_t), cmp_i32);
    int32_t **cost = malloc(sizeof(int32_t *) * n);
    for (int64_t i = 0; i < n; i++) cost[i] = calloc(n, sizeof(int32_t));
    for (int64_t len = 2; len <= n; len++) {
        for (int64_t i = 0; i <= n - len; i++) {
            int64_t j = i + len - 1;
            int32_t inner = len > 2 ? cost[i + 1][j - 1] : 0;
            cost[i][j] = inner + h[j] - h[i];
        }
    }
    int32_t far = INT32_MAX;
    int32_t *best = malloc(sizeof(int32_t) * (n + 1));
    for (int64_t j = 0; j <= n; j++) best[j] = far;
    best[0] = 0;
    for (int32_t c = 0; c < k; c++) {
        int32_t *next = malloc(sizeof(int32_t) * (n + 1));
        for (int64_t j = 0; j <= n; j++) next[j] = far;
        next[0] = 0;
        for (int64_t j = 1; j <= n; j++) {
            for (int64_t i = 0; i < j; i++) {
                if (best[i] < far) {
                    int32_t v = best[i] + cost[i][j - 1];
                    if (v < next[j]) next[j] = v;
                }
            }
        }
        free(best);
        best = next;
    }
    int32_t out = best[n];
    free(best);
    for (int64_t i = 0; i < n; i++) free(cost[i]);
    free(cost);
    free(h);
    return out;
}

static int64_t seed = 1478;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    char taken[10001] = {0};
    int32_t houses[100];
    int64_t count = 0;
    while (count < 100) {
        int64_t p = 1 + next_random() % 10000;
        if (!taken[p]) {
            taken[p] = 1;
            houses[count++] = (int32_t)p;
        }
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 500; pass++) {
        int64_t p = 1 + check % 10000;
        if (!taken[p]) {
            int64_t i = check % 100;
            taken[houses[i]] = 0;
            taken[p] = 1;
            houses[i] = (int32_t)p;
        }
        int32_t k = (int32_t)(1 + (check / 100) % 100);
        check = (check * 31 + min_distance(houses, 100, k) + pass) % 1000000007;
    }
    printf("500 passes over 100 houses: checksum %lld\n", (long long)check);
    return 0;
}
