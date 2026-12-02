// LeetCode #1851: Minimum Interval to Include Each Query -- the bench in C:
// the ★ arm, a binary heap written out as the queue, over 20 calls, each
// on the first 50000 to 99999 of one list of 10^5 intervals, with ends up
// to 10^7 and lengths up to 10^5, and on 5 * 10^4 queries from one list of
// 10^5, both built once, each call's count of intervals and the place of
// its queries drawn from the checksum so far. Each call is handed its own
// copy of its intervals, each as its own two-number array, as LeetCode's C
// signature takes them, and of its queries.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int64_t size, right; } Item;

static int less(Item a, Item b) { return a.size < b.size || (a.size == b.size && a.right < b.right); }

static void heap_push(Item *h, int64_t *len, Item x) {
    int64_t i = (*len)++;
    h[i] = x;
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (!less(h[i], h[p])) break;
        Item t = h[i]; h[i] = h[p]; h[p] = t;
        i = p;
    }
}

static void heap_pop(Item *h, int64_t *len) {
    h[0] = h[--(*len)];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < *len && less(h[l], h[m])) m = l;
        if (r < *len && less(h[r], h[m])) m = r;
        if (m == i) break;
        Item t = h[i]; h[i] = h[m]; h[m] = t;
        i = m;
    }
}

static int cmp_pair(const void *a, const void *b) {
    const int64_t *x = *(const int64_t *const *)a, *y = *(const int64_t *const *)b;
    if (x[0] != y[0]) return x[0] < y[0] ? -1 : 1;
    if (x[1] != y[1]) return x[1] < y[1] ? -1 : 1;
    return 0;
}

static const int64_t *qvals;

static int cmp_q(const void *a, const void *b) {
    int64_t x = qvals[*(const int64_t *)a], y = qvals[*(const int64_t *)b];
    if (x != y) return x < y ? -1 : 1;
    int64_t i = *(const int64_t *)a, j = *(const int64_t *)b;
    return i < j ? -1 : (i > j);
}

static int64_t *min_interval(int64_t **intervals, int64_t n, const int64_t *queries, int64_t m) {
    int64_t **by_left = malloc(sizeof(int64_t *) * (size_t)n);
    memcpy(by_left, intervals, sizeof(int64_t *) * (size_t)n);
    qsort(by_left, (size_t)n, sizeof(int64_t *), cmp_pair);
    int64_t *asked = malloc(sizeof(int64_t) * (size_t)m);
    for (int64_t i = 0; i < m; i++) asked[i] = i;
    qvals = queries;
    qsort(asked, (size_t)m, sizeof(int64_t), cmp_q);
    Item *heap = malloc(sizeof(Item) * (size_t)n);
    int64_t len = 0;
    int64_t *answer = malloc(sizeof(int64_t) * (size_t)m);
    for (int64_t i = 0; i < m; i++) answer[i] = -1;
    int64_t next = 0;
    for (int64_t k = 0; k < m; k++) {
        int64_t q = asked[k], at = queries[q];
        while (next < n && by_left[next][0] <= at) {
            Item it = {by_left[next][1] - by_left[next][0] + 1, by_left[next][1]};
            heap_push(heap, &len, it);
            next++;
        }
        while (len > 0 && heap[0].right < at) heap_pop(heap, &len);
        if (len > 0) answer[q] = heap[0].size;
    }
    free(by_left);
    free(asked);
    free(heap);
    return answer;
}

static int64_t seed = 1851;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t high = next_random();
    return high * 32768 + next_random();
}

static int64_t iv[100000][2];
static int64_t qs[100000];

int main(void) {
    for (int i = 0; i < 100000; i++) {
        int64_t left = 1 + wide_random() % 10000000;
        int64_t right = left + wide_random() % 100000;
        iv[i][0] = left;
        iv[i][1] = right < 10000000 ? right : 10000000;
    }
    for (int i = 0; i < 100000; i++) qs[i] = 1 + wide_random() % 10000000;
    int64_t check = 0;
    for (int64_t call = 0; call < 20; call++) {
        int64_t n = 50000 + (check + call) % 50000;
        int64_t start = (check * 7 + call) % 50000;
        int64_t **rows = malloc(sizeof(int64_t *) * (size_t)n);
        for (int64_t i = 0; i < n; i++) {
            rows[i] = malloc(2 * sizeof(int64_t));
            rows[i][0] = iv[i][0];
            rows[i][1] = iv[i][1];
        }
        int64_t *q = malloc(sizeof(int64_t) * 50000);
        memcpy(q, qs + start, sizeof(int64_t) * 50000);
        int64_t *answer = min_interval(rows, n, q, 50000);
        for (int64_t i = 0; i < 50000; i++) check = (check * 31 + answer[i] + 1) % 1000000007;
        for (int64_t i = 0; i < n; i++) free(rows[i]);
        free(rows);
        free(q);
        free(answer);
    }
    printf("20 calls: checksum %lld\n", (long long)check);
    return 0;
}
