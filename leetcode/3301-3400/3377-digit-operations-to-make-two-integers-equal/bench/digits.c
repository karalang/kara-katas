// LeetCode #3377 -- the bench in C, the ★ arm: every number of n's width
// is a node, joined to the numbers one digit step away; entering a node
// costs its value, and primes are walls. The cheapest walk from n to m by
// Dijkstra over a binary heap of its own (grown by doubling, as a vector
// grows), the primes from a sieve; each call mallocs and frees its sieve,
// costs and heap.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int64_t cost, node;
} Entry;

typedef struct {
    Entry *items;
    int64_t len, cap;
} Heap;

static int less(Entry a, Entry b) { return a.cost < b.cost || (a.cost == b.cost && a.node < b.node); }

static void heap_push(Heap *h, Entry e) {
    if (h->len == h->cap) {
        h->cap = h->cap ? h->cap * 2 : 4;
        h->items = realloc(h->items, h->cap * sizeof(Entry));
    }
    int64_t i = h->len++;
    h->items[i] = e;
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (!less(h->items[i], h->items[p])) break;
        Entry t = h->items[i];
        h->items[i] = h->items[p];
        h->items[p] = t;
        i = p;
    }
}

static Entry heap_pop(Heap *h) {
    Entry top = h->items[0];
    h->items[0] = h->items[--h->len];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, s = i;
        if (l < h->len && less(h->items[l], h->items[s])) s = l;
        if (r < h->len && less(h->items[r], h->items[s])) s = r;
        if (s == i) break;
        Entry t = h->items[i];
        h->items[i] = h->items[s];
        h->items[s] = t;
        i = s;
    }
    return top;
}

static char *sieve(int64_t limit) {
    char *prime = malloc(limit);
    memset(prime, 1, limit);
    prime[0] = 0;
    prime[1] = 0;
    for (int64_t p = 2; p * p < limit; p++)
        if (prime[p])
            for (int64_t q = p * p; q < limit; q += p) prime[q] = 0;
    return prime;
}

static int64_t min_operations(int64_t n, int64_t m) {
    int64_t limit = 10;
    while (limit <= n) limit *= 10;
    char *prime = sieve(limit);
    if (prime[n] || prime[m]) {
        free(prime);
        return -1;
    }
    int64_t *cost = malloc(limit * sizeof(int64_t));
    for (int64_t i = 0; i < limit; i++) cost[i] = INT64_MAX;
    cost[n] = n;
    Heap queue = {NULL, 0, 0};
    heap_push(&queue, (Entry){n, n});
    int64_t answer = -1;
    while (queue.len > 0) {
        Entry e = heap_pop(&queue);
        int64_t c = e.cost, u = e.node;
        if (u == m) {
            answer = c;
            break;
        }
        if (c > cost[u]) continue;
        for (int64_t place = 1; place < limit; place *= 10) {
            int64_t digit = u / place % 10;
            for (int64_t step = -1; step <= 1; step += 2) {
                if ((step < 0 && digit == 0) || (step > 0 && digit == 9)) continue;
                int64_t v = u + step * place;
                if (!prime[v] && c + v < cost[v]) {
                    cost[v] = c + v;
                    heap_push(&queue, (Entry){c + v, v});
                }
            }
        }
    }
    free(queue.items);
    free(cost);
    free(prime);
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // four digits, the constraints' most: 600 rounds, the r-th walking
    // between two numbers from 1000 to 9999 drawn for it
    int64_t seed = 3377;
    int64_t total = 0, check = 0;
    for (int r = 0; r < 600; r++) {
        int64_t n = 1000 + next_random(&seed) % 9000;
        int64_t m = 1000 + next_random(&seed) % 9000;
        int64_t got = min_operations(n, m);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("600 rounds over four digits: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
