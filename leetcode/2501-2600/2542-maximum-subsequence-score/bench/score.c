// LeetCode #2542 bench, C: the ★ arm (the indices by nums2 from the
// largest down, a min-heap of the k largest nums1) over 20 cases of
// 100000 pairs, 10 passes. The order is sorted with qsort on keys that
// carry the index, as a stable sort by -nums2 would order them, and the
// heap is hand-written; both are allocated per call.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define CASES 20

static int64_t seed = 2542;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

typedef struct {
    int64_t key, index;
} Key;

static int by_key(const void *x, const void *y) {
    const Key *a = x, *b = y;
    if (a->key != b->key) return a->key < b->key ? -1 : 1;
    return (a->index > b->index) - (a->index < b->index);
}

static void heap_push(int64_t *h, int64_t *len, int64_t x) {
    int64_t i = (*len)++;
    h[i] = x;
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (h[p] <= h[i]) break;
        int64_t t = h[p];
        h[p] = h[i];
        h[i] = t;
        i = p;
    }
}

static int64_t heap_pop(int64_t *h, int64_t *len) {
    int64_t top = h[0];
    h[0] = h[--(*len)];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < *len && h[l] < h[m]) m = l;
        if (r < *len && h[r] < h[m]) m = r;
        if (m == i) break;
        int64_t t = h[m];
        h[m] = h[i];
        h[i] = t;
        i = m;
    }
    return top;
}

static int64_t max_score(const int64_t *nums1, const int64_t *nums2, int64_t n, int64_t k) {
    Key *order = malloc(n * sizeof(Key));
    for (int64_t i = 0; i < n; i++) {
        order[i].key = -nums2[i];
        order[i].index = i;
    }
    qsort(order, n, sizeof(Key), by_key);
    int64_t *heap = malloc((k + 1) * sizeof(int64_t));
    int64_t len = 0, sum = 0, best = 0;
    for (int64_t t = 0; t < n; t++) {
        int64_t i = order[t].index;
        heap_push(heap, &len, nums1[i]);
        sum += nums1[i];
        if (len > k) sum -= heap_pop(heap, &len);
        if (len == k && sum * nums2[i] > best) best = sum * nums2[i];
    }
    free(order);
    free(heap);
    return best;
}

int main(void) {
    static int64_t nums1[CASES][N], nums2[CASES][N];
    int64_t ks[CASES];
    for (int c = 0; c < CASES; c++) {
        ks[c] = wide_random() % 100000 + 1;
        for (int i = 0; i < N; i++) {
            nums1[c][i] = wide_random() % 100001;
            nums2[c][i] = wide_random() % 100001;
        }
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % CASES;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t c = (start + i) % CASES;
            check = (check * 131 + max_score(nums1[c], nums2[c], N, ks[c]) + pass) % 1000000007;
        }
    }
    printf("10 passes over 20 cases of 100000 pairs: checksum %lld\n", (long long)check);
    return 0;
}
