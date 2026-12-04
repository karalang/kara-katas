// LeetCode #1882: Process Tasks Using Servers -- the bench in C: the same
// ★ algorithm and workload as assign_tasks.kara, the two queues binary
// heaps of (key, weight, index) triples.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t at, w, i;
} Item;

typedef struct {
    Item *a;
    int64_t n;
} Heap;

static int less(Item x, Item y) {
    if (x.at != y.at) return x.at < y.at;
    if (x.w != y.w) return x.w < y.w;
    return x.i < y.i;
}

static void push(Heap *h, Item x) {
    int64_t k = h->n++;
    h->a[k] = x;
    while (k > 0) {
        int64_t p = (k - 1) / 2;
        if (!less(h->a[k], h->a[p])) break;
        Item t = h->a[k];
        h->a[k] = h->a[p];
        h->a[p] = t;
        k = p;
    }
}

static Item pop(Heap *h) {
    Item top = h->a[0];
    h->a[0] = h->a[--h->n];
    int64_t k = 0;
    for (;;) {
        int64_t l = 2 * k + 1, r = l + 1, m = k;
        if (l < h->n && less(h->a[l], h->a[m])) m = l;
        if (r < h->n && less(h->a[r], h->a[m])) m = r;
        if (m == k) break;
        Item t = h->a[k];
        h->a[k] = h->a[m];
        h->a[m] = t;
        k = m;
    }
    return top;
}

static int64_t seed = 1882;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// the idle (free) queue keys on (weight, index), kept as (weight, index, 0)
static void assign_tasks(const int64_t *servers, int64_t n, const int64_t *tasks, int64_t m, int64_t *ans) {
    Heap idle = {malloc(sizeof(Item) * n), 0};
    Heap busy = {malloc(sizeof(Item) * n), 0};
    for (int64_t i = 0; i < n; i++) push(&idle, (Item){servers[i], i, 0});
    for (int64_t j = 0; j < m; j++) {
        int64_t t = tasks[j];
        while (busy.n > 0 && busy.a[0].at <= j) {
            Item b = pop(&busy);
            push(&idle, (Item){b.w, b.i, 0});
        }
        if (idle.n == 0) {
            Item b = pop(&busy);
            push(&busy, (Item){b.at + t, b.w, b.i});
            ans[j] = b.i;
        } else {
            Item f = pop(&idle);
            push(&busy, (Item){j + t, f.at, f.w});
            ans[j] = f.w;
        }
    }
    free(idle.a);
    free(busy.a);
}

int main(void) {
    static int64_t servers[50][1000], tasks[50][10000], ans[10000];
    for (int k = 0; k < 50; k++) {
        for (int i = 0; i < 1000; i++) servers[k][i] = 1 + next_random() % 100000;
        for (int i = 0; i < 10000; i++) tasks[k][i] = 1 + next_random() % 2000;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 1000; call++) {
        int64_t k = (check * 7 + call) % 50;
        assign_tasks(servers[k], 1000, tasks[k], 10000, ans);
        for (int i = 0; i < 10000; i++) check = (check * 31 + ans[i]) % 1000000007;
    }
    printf("1000 calls: checksum %lld\n", (long long)check);
    return 0;
}
