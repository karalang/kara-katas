// LeetCode #3275 -- the bench, in C, the same as obstacles.kara: a
// binary max-heap holding the k nearest distances so far; once there
// are k, the largest held is the k-th nearest.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 200000

static void push(int64_t *heap, int64_t *size, int64_t value) {
    int64_t at = (*size)++;
    heap[at] = value;
    while (at > 0) {
        int64_t up = (at - 1) / 2;
        if (heap[up] >= heap[at]) break;
        int64_t t = heap[up];
        heap[up] = heap[at];
        heap[at] = t;
        at = up;
    }
}

static void pop(int64_t *heap, int64_t *size) {
    heap[0] = heap[--(*size)];
    int64_t at = 0;
    for (;;) {
        int64_t l = 2 * at + 1, r = l + 1, best = at;
        if (l < *size && heap[l] > heap[best]) best = l;
        if (r < *size && heap[r] > heap[best]) best = r;
        if (best == at) break;
        int64_t t = heap[at];
        heap[at] = heap[best];
        heap[best] = t;
        at = best;
    }
}

static int64_t *results_array(const int64_t *xs, const int64_t *ys, int64_t n, int64_t k) {
    int64_t *heap = malloc(sizeof(int64_t) * (k + 1));
    int64_t size = 0;
    int64_t *results = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) {
        push(heap, &size, llabs(xs[i]) + llabs(ys[i]));
        if (size > k) pop(heap, &size);
        results[i] = size == k ? heap[0] : -1;
    }
    free(heap);
    return results;
}

static int64_t seed = 3275;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 200000 obstacles, the constraints' most, coordinates from -10^9 to
    // 10^9, queried with k = 1, 10, 100, 1000, 10^4 and 10^5, 6 rounds,
    // all drawn before any is answered
    int64_t *xs = malloc(sizeof(int64_t) * N), *ys = malloc(sizeof(int64_t) * N);
    for (int i = 0; i < N; i++) {
        int64_t a = next_random();
        int64_t b = next_random();
        xs[i] = (a * 32768 + b) % 2000000001 - 1000000000;
        a = next_random();
        b = next_random();
        ys[i] = (a * 32768 + b) % 2000000001 - 1000000000;
    }
    int64_t ks[6] = {1, 10, 100, 1000, 10000, 100000};
    int64_t total = 0, check = 0;
    for (int round = 0; round < 6; round++)
        for (int j = 0; j < 6; j++) {
            int64_t *results = results_array(xs, ys, N, ks[j]);
            for (int i = 0; i < N; i++) {
                total += results[i];
                check = (check * 31 + results[i] + 1) % 1000000007;
            }
            free(results);
        }
    free(xs);
    free(ys);
    printf("200000 obstacles, 6 values of k, 6 rounds: result sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
