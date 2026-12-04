#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

/* The deque is a ring of n places, as many as the window can hold. */
static int32_t constrained_subset_sum(const int32_t *nums, int64_t n, int32_t k) {
    int32_t *best = calloc(n, sizeof(int32_t));
    int64_t *ring = malloc(sizeof(int64_t) * n);
    int64_t head = 0, len = 0;
    int32_t answer = INT32_MIN;
    for (int64_t i = 0; i < n; i++) {
        if (len > 0 && ring[head] == i - k - 1) {
            head = (head + 1) % n;
            len--;
        }
        int32_t before = 0;
        if (len > 0 && best[ring[head]] > 0) before = best[ring[head]];
        best[i] = nums[i] + before;
        if (best[i] > answer) answer = best[i];
        while (len > 0 && best[ring[(head + len - 1) % n]] <= best[i]) len--;
        ring[(head + len) % n] = i;
        len++;
    }
    free(best);
    free(ring);
    return answer;
}

int main(void) {
    int64_t seed = 1425;
    int32_t *pool = malloc(sizeof(int32_t) * 1000000);
    for (int i = 0; i < 1000000; i++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        pool[i] = (int32_t)(seed / 65536 % 20001 - 10000);
    }
    int64_t check = 0;
    for (int w = 0; w < 500; w++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        int64_t start = seed / 65536 % 900001;
        seed = (seed * 1103515245 + 12345) % 2147483648;
        int32_t k = (int32_t)(1 + seed / 65536 % 1000);
        check = (check * 131 + constrained_subset_sum(pool + start, 100000, k)) % 1000000007;
    }
    printf("500 windows of 10^5 numbers: checksum %lld\n", (long long)check);
    free(pool);
    return 0;
}
