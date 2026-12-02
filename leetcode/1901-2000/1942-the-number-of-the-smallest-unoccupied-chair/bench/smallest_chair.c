#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

#define N 10000

/* a binary min-heap of int64 keys, and one of (time, chair) pairs */
typedef struct { int64_t *a; int64_t n; } heap1;
typedef struct { int64_t (*a)[2]; int64_t n; } heap2;

static void h1_push(heap1 *h, int64_t x) {
    int64_t i = h->n++;
    h->a[i] = x;
    while (i > 0 && h->a[(i - 1) / 2] > h->a[i]) {
        int64_t p = (i - 1) / 2, t = h->a[p]; h->a[p] = h->a[i]; h->a[i] = t; i = p;
    }
}
static int64_t h1_pop(heap1 *h) {
    int64_t top = h->a[0];
    h->a[0] = h->a[--h->n];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < h->n && h->a[l] < h->a[m]) m = l;
        if (r < h->n && h->a[r] < h->a[m]) m = r;
        if (m == i) break;
        int64_t t = h->a[m]; h->a[m] = h->a[i]; h->a[i] = t; i = m;
    }
    return top;
}
static int lt2(const int64_t *x, const int64_t *y) { return x[0] < y[0] || (x[0] == y[0] && x[1] < y[1]); }
static void swap2(int64_t *x, int64_t *y) { int64_t a = x[0], b = x[1]; x[0] = y[0]; x[1] = y[1]; y[0] = a; y[1] = b; }
static void h2_push(heap2 *h, int64_t t, int64_t c) {
    int64_t i = h->n++;
    h->a[i][0] = t; h->a[i][1] = c;
    while (i > 0 && lt2(h->a[i], h->a[(i - 1) / 2])) { swap2(h->a[i], h->a[(i - 1) / 2]); i = (i - 1) / 2; }
}
static void h2_pop(heap2 *h) {
    h->n--;
    h->a[0][0] = h->a[h->n][0]; h->a[0][1] = h->a[h->n][1];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < h->n && lt2(h->a[l], h->a[m])) m = l;
        if (r < h->n && lt2(h->a[r], h->a[m])) m = r;
        if (m == i) break;
        swap2(h->a[m], h->a[i]); i = m;
    }
}

static const int64_t (*cur)[2];
static int by_arrival(const void *x, const void *y) {
    int64_t a = cur[*(const int64_t *)x][0], b = cur[*(const int64_t *)y][0];
    return (a > b) - (a < b);
}

static int64_t smallest_chair(const int64_t (*times)[2], int64_t n, int64_t target) {
    int64_t *order = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) order[i] = i;
    cur = times;
    qsort(order, n, sizeof(int64_t), by_arrival);
    heap1 freeh = { malloc(sizeof(int64_t) * n), 0 };
    heap2 taken = { malloc(sizeof(int64_t[2]) * n), 0 };
    int64_t next_chair = 0, result = -1;
    for (int64_t k = 0; k < n; k++) {
        int64_t f = order[k], arrive = times[f][0];
        while (taken.n > 0 && taken.a[0][0] <= arrive) {
            h1_push(&freeh, taken.a[0][1]);
            h2_pop(&taken);
        }
        int64_t chair = freeh.n > 0 ? h1_pop(&freeh) : next_chair++;
        if (f == target) { result = chair; break; }
        h2_push(&taken, times[f][1], chair);
    }
    free(order); free(freeh.a); free(taken.a);
    return result;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}
static int64_t two(int64_t *seed) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return a * 32768 + b;
}

int main(void) {
    int64_t seed = 1942;
    static int64_t parties[10][N][2];
    int64_t *at = malloc(sizeof(int64_t) * 100000);
    for (int p = 0; p < 10; p++) {
        for (int64_t i = 0; i < 100000; i++) at[i] = i + 1;
        for (int64_t i = 99999; i >= 1; i--) {
            int64_t j = two(&seed) % (i + 1);
            int64_t t = at[i]; at[i] = at[j]; at[j] = t;
        }
        for (int64_t i = 0; i < N; i++) {
            int64_t leave = at[i] + 1 + two(&seed) % 20000;
            if (leave > 100000) leave = 100000;
            parties[p][i][0] = at[i];
            parties[p][i][1] = leave;
        }
    }
    int64_t check = 0;
    for (int c = 0; c < 300; c++) {
        int64_t chair = smallest_chair((const int64_t (*)[2])parties[check % 10], N, check % 10000);
        check = (check * 31 + chair + 1) % 1000000007;
    }
    printf("300 calls: checksum %lld\n", (long long)check);
    free(at);
    return 0;
}
