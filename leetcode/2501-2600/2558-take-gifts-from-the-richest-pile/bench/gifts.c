// LeetCode #2558 bench, C: the ★ arm (a binary max-heap of the piles, the
// richest cut to its square root each second) over 200 cases of 1000
// piles, 5 passes.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define CASES 200
#define PILES 1000

static int64_t seed = 2558;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int64_t isqrt64(int64_t x) {
    int64_t r = (int64_t)sqrt((double)x);
    while (r * r > x) r--;
    while ((r + 1) * (r + 1) <= x) r++;
    return r;
}

static int64_t heap[PILES];

static void sift_down(int64_t i, int64_t n) {
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, top = i;
        if (l < n && heap[l] > heap[top]) top = l;
        if (r < n && heap[r] > heap[top]) top = r;
        if (top == i) return;
        int64_t t = heap[i];
        heap[i] = heap[top];
        heap[top] = t;
        i = top;
    }
}

static int64_t pick_gifts(const int64_t *gifts, int64_t n, int64_t k) {
    memcpy(heap, gifts, n * sizeof(int64_t));
    for (int64_t i = n / 2 - 1; i >= 0; i--) sift_down(i, n);
    for (int64_t s = 0; s < k; s++) {
        heap[0] = isqrt64(heap[0]);
        sift_down(0, n);
    }
    int64_t sum = 0;
    for (int64_t i = 0; i < n; i++) sum += heap[i];
    return sum;
}

int main(void) {
    static int64_t cases[CASES][PILES];
    for (int c = 0; c < CASES; c++)
        for (int i = 0; i < PILES; i++) cases[c][i] = wide_random() % 1000000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 5; pass++) {
        int64_t start = check % CASES, k = 1000 + pass * 500;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t a = pick_gifts(cases[(start + i) % CASES], PILES, k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    printf("5 passes over 200 cases of 1000 piles: checksum %lld\n", (long long)check);
    return 0;
}
