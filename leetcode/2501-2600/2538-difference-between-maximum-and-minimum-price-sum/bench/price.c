// LeetCode #2538 bench, C: the ★ arm (one pass up a breadth-first order,
// each node's dearest path down with and without the far end) over 20
// random trees of 100000 nodes, 10 passes. The adjacency lists are a
// growable array per node, allocated per call as the other languages
// allocate theirs.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define CASES 20

static int64_t seed = 2538;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

typedef struct {
    int64_t *at;
    int64_t len, cap;
} List;

static void push(List *l, int64_t x) {
    if (l->len == l->cap) {
        l->cap = l->cap ? l->cap * 2 : 4;
        l->at = realloc(l->at, l->cap * sizeof(int64_t));
    }
    l->at[l->len++] = x;
}

static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t max_output(int64_t n, const int64_t (*edges)[2], const int64_t *price) {
    List *adj = calloc(n, sizeof(List));
    for (int64_t e = 0; e < n - 1; e++) {
        push(&adj[edges[e][0]], edges[e][1]);
        push(&adj[edges[e][1]], edges[e][0]);
    }
    int64_t *order = malloc(n * sizeof(int64_t));
    int64_t *parent = malloc(n * sizeof(int64_t));
    for (int64_t v = 0; v < n; v++) parent[v] = -1;
    int64_t len = 1;
    order[0] = 0;
    for (int64_t i = 0; i < len; i++) {
        int64_t v = order[i];
        for (int64_t j = 0; j < adj[v].len; j++) {
            int64_t c = adj[v].at[j];
            if (c != parent[v]) {
                parent[c] = v;
                order[len++] = c;
            }
        }
    }
    int64_t *with_end = calloc(n, sizeof(int64_t));
    int64_t *without_end = calloc(n, sizeof(int64_t));
    int64_t best = 0;
    for (int64_t i = len - 1; i >= 0; i--) {
        int64_t v = order[i];
        int64_t with_v = price[v];
        int64_t without_v = 0;
        for (int64_t j = 0; j < adj[v].len; j++) {
            int64_t c = adj[v].at[j];
            if (c == parent[v]) continue;
            best = max64(best, max64(with_v + without_end[c], without_v + with_end[c]));
            with_v = max64(with_v, with_end[c] + price[v]);
            without_v = max64(without_v, without_end[c] + price[v]);
        }
        with_end[v] = with_v;
        without_end[v] = without_v;
    }
    for (int64_t v = 0; v < n; v++) free(adj[v].at);
    free(adj);
    free(order);
    free(parent);
    free(with_end);
    free(without_end);
    return best;
}

int main(void) {
    static int64_t edges[CASES][N - 1][2];
    static int64_t price[CASES][N];
    for (int c = 0; c < CASES; c++) {
        for (int64_t i = 1; i < N; i++) {
            int64_t p = wide_random() % i;
            if (next_random() % 2 == 0) {
                edges[c][i - 1][0] = p;
                edges[c][i - 1][1] = i;
            } else {
                edges[c][i - 1][0] = i;
                edges[c][i - 1][1] = p;
            }
        }
        for (int i = 0; i < N; i++) price[c][i] = wide_random() % 100000 + 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % CASES;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t c = (start + i) % CASES;
            check = (check * 131 + max_output(N, (const int64_t (*)[2])edges[c], price[c]) + pass) % 1000000007;
        }
    }
    printf("10 passes over 20 trees of 100000 nodes: checksum %lld\n", (long long)check);
    return 0;
}
