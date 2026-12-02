// LeetCode #3066 -- the bench twin of merge.kara in C: a binary min-heap
// over an array, sifted by hand, pushed one value at a time.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void heap_push(int64_t *a, int64_t *len, int64_t v) {
    int64_t i = (*len)++;
    a[i] = v;
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (a[p] <= a[i]) {
            break;
        }
        int64_t t = a[p];
        a[p] = a[i];
        a[i] = t;
        i = p;
    }
}

static int64_t heap_pop(int64_t *a, int64_t *len) {
    int64_t top = a[0];
    a[0] = a[--(*len)];
    int64_t i = 0, n = *len;
    for (;;) {
        int64_t l = 2 * i + 1, r = 2 * i + 2, m = i;
        if (l < n && a[l] < a[m]) {
            m = l;
        }
        if (r < n && a[r] < a[m]) {
            m = r;
        }
        if (m == i) {
            break;
        }
        int64_t t = a[m];
        a[m] = a[i];
        a[i] = t;
        i = m;
    }
    return top;
}

static int64_t min_operations(const int64_t *nums, int64_t n, int64_t k, int64_t *heap) {
    int64_t len = 0;
    for (int64_t i = 0; i < n; i++) {
        heap_push(heap, &len, nums[i]);
    }
    int64_t ops = 0;
    while (heap[0] < k) {
        int64_t x = heap_pop(heap, &len);
        int64_t y = heap_pop(heap, &len);
        heap_push(heap, &len, 2 * x + y);
        ops++;
    }
    return ops;
}

static int64_t seed = 3066;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 2000, size = 1000, rounds = 3;
    int64_t *cases = malloc(sizeof *cases * count * size);
    int64_t *ks = malloc(sizeof *ks * count);
    int64_t *heap = malloc(sizeof *heap * size);
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < size; i++) {
            int64_t hi = next_random();
            cases[c * size + i] = 1 + (hi * 32768 + next_random()) % 1000000;
        }
        int64_t hi = next_random();
        ks[c] = 1 + (hi * 32768 + next_random()) % 3000000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            int64_t ops = min_operations(cases + c * size, size, ks[c] + round, heap);
            check = (check * 31 + ops + round) % 1000000007;
        }
    }
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)rounds, (long long)check);
    free(cases);
    free(ks);
    free(heap);
    return 0;
}
