// LeetCode #1475: Final Prices With a Special Discount in a Shop -- bench,
// C mirror of final_prices.kara. The answer and the stack are malloc'ed
// each call, as the Kāra and Rust arms make their Vecs.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int32_t *final_prices(const int32_t *prices, int n) {
    int32_t *paid = malloc(sizeof(int32_t) * n);
    memcpy(paid, prices, sizeof(int32_t) * n);
    int *waiting = malloc(sizeof(int) * n);
    int top = 0;
    for (int j = 0; j < n; j++) {
        int32_t p = prices[j];
        while (top > 0) {
            int i = waiting[top - 1];
            if (prices[i] < p) break;
            paid[i] -= p;
            top--;
        }
        waiting[top++] = j;
    }
    free(waiting);
    return paid;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1475;
    static int32_t shops[1000][500];
    for (int s = 0; s < 1000; s++)
        for (int j = 0; j < 500; j++) shops[s][j] = (int32_t)(1 + next_random(&seed) % 1000);
    int64_t check = 0;
    for (int pass = 0; pass < 40; pass++) {
        for (int s = 0; s < 1000; s++) {
            shops[s][check % 500] = (int32_t)(1 + (check / 7) % 1000);
            int32_t *paid = final_prices(shops[s], 500);
            int64_t sum = 0;
            for (int j = 0; j < 500; j++) sum += (int64_t)paid[j] * (j + 1);
            free(paid);
            check = (check * 31 + sum + pass) % 1000000007;
        }
    }
    printf("40 passes over 1000 shops of 500 prices: checksum %lld\n", (long long)check);
    return 0;
}
