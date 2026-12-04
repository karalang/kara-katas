// LeetCode #3362 -- the bench in C, the ★ arm: a sweep from the left with
// the begun queries waiting in a binary max-heap by where they end; a
// place short of its value takes in the furthest.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define ROUNDS 28

typedef struct { int64_t l, r; } Range;

static int by_range(const void *a, const void *b) {
    const Range *x = a, *y = b;
    if (x->l != y->l) return x->l < y->l ? -1 : 1;
    if (x->r != y->r) return x->r < y->r ? -1 : 1;
    return 0;
}

static int64_t max_removal(const int64_t *nums, int64_t n, const Range *queries, int64_t q) {
    Range *order = malloc(q * sizeof(Range));
    for (int64_t k = 0; k < q; k++) order[k] = queries[k];
    qsort(order, q, sizeof(Range), by_range);
    int64_t *heap = malloc(q * sizeof(int64_t));
    int64_t size = 0;
    int64_t *ends = calloc(n + 1, sizeof(int64_t));
    int64_t reach = 0, used = 0, j = 0, result = -2;
    for (int64_t i = 0; i < n && result == -2; i++) {
        reach -= ends[i];
        while (j < q && order[j].l == i) {
            int64_t at = size++;
            heap[at] = order[j].r;
            while (at > 0 && heap[(at - 1) / 2] < heap[at]) {
                int64_t up = (at - 1) / 2, t = heap[up];
                heap[up] = heap[at];
                heap[at] = t;
                at = up;
            }
            j++;
        }
        while (reach < nums[i]) {
            if (size == 0) { result = -1; break; }
            int64_t far = heap[0];
            heap[0] = heap[--size];
            int64_t at = 0;
            for (;;) {
                int64_t c = 2 * at + 1;
                if (c >= size) break;
                if (c + 1 < size && heap[c + 1] > heap[c]) c++;
                if (heap[at] >= heap[c]) break;
                int64_t t = heap[c];
                heap[c] = heap[at];
                heap[at] = t;
                at = c;
            }
            if (far < i) { result = -1; break; }
            reach += 1;
            ends[far + 1] += 1;
            used += 1;
        }
    }
    free(order);
    free(heap);
    free(ends);
    return result == -1 ? -1 : q - used;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 10^5 random ranges over 10^5 places, the constraints' most, drawn
    // once; then 28 rounds, the r-th with each place's value (i + r) % 4,
    // none above the place's reach
    int64_t seed = 3362;
    static Range queries[N];
    for (int64_t k = 0; k < N; k++) {
        int64_t a = next_random(&seed) % N;
        int64_t b = next_random(&seed) % N;
        queries[k].l = a < b ? a : b;
        queries[k].r = a < b ? b : a;
    }
    static int64_t delta[N + 1], full[N], nums[N];
    for (int64_t k = 0; k < N; k++) {
        delta[queries[k].l] += 1;
        delta[queries[k].r + 1] -= 1;
    }
    int64_t reach = 0;
    for (int64_t i = 0; i < N; i++) {
        reach += delta[i];
        full[i] = reach;
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        for (int64_t i = 0; i < N; i++) {
            int64_t v = (i + r) % 4;
            nums[i] = v < full[i] ? v : full[i];
        }
        int64_t got = max_removal(nums, N, queries, N);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("%d rounds over %d ranges: sum %lld, checksum %lld\n", ROUNDS, N, (long long)total, (long long)check);
    return 0;
}
