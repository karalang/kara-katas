// Mirror of diameter.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

typedef struct {
    int64_t *data;
    int64_t len, cap;
} Vec;

static void push(Vec *v, int64_t x) {
    if (v->len == v->cap) {
        v->cap = v->cap ? 2 * v->cap : 4;
        v->data = realloc(v->data, v->cap * sizeof(int64_t));
    }
    v->data[v->len++] = x;
}

static int64_t seed = 3203;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void farthest(Vec *adjacent, int64_t n, int64_t start, int64_t *node_out, int64_t *dist_out) {
    int64_t *distance = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) distance[i] = -1;
    distance[start] = 0;
    Vec queue = {0};
    push(&queue, start);
    int64_t head = 0;
    int64_t best_node = start, best_dist = 0;
    while (head < queue.len) {
        int64_t node = queue.data[head++];
        if (distance[node] > best_dist) {
            best_node = node;
            best_dist = distance[node];
        }
        for (int64_t k = 0; k < adjacent[node].len; k++) {
            int64_t next = adjacent[node].data[k];
            if (distance[next] < 0) {
                distance[next] = distance[node] + 1;
                push(&queue, next);
            }
        }
    }
    free(queue.data);
    free(distance);
    *node_out = best_node;
    *dist_out = best_dist;
}

static int64_t diameter(const int64_t (*edges)[2], int64_t m) {
    int64_t n = m + 1;
    Vec *adjacent = calloc(n, sizeof(Vec));
    for (int64_t i = 0; i < m; i++) {
        push(&adjacent[edges[i][0]], edges[i][1]);
        push(&adjacent[edges[i][1]], edges[i][0]);
    }
    int64_t end, d;
    farthest(adjacent, n, 0, &end, &d);
    farthest(adjacent, n, end, &end, &d);
    for (int64_t i = 0; i < n; i++) free(adjacent[i].data);
    free(adjacent);
    return d;
}

static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t minimum_diameter_after_merge(const int64_t (*e1)[2], int64_t m1, const int64_t (*e2)[2], int64_t m2) {
    int64_t d1 = diameter(e1, m1);
    int64_t d2 = diameter(e2, m2);
    return max64(max64(d1, d2), (d1 + 1) / 2 + (d2 + 1) / 2 + 1);
}

int main(void) {
    int64_t reaches[4] = {10, 100, 1000, 100000};
    int64_t (*edges)[2][N - 1][2] = malloc(4 * sizeof(*edges));
    for (int t = 0; t < 4; t++) {
        for (int side = 0; side < 2; side++) {
            for (int64_t i = 1; i < N; i++) {
                int64_t span = i < reaches[t] ? i : reaches[t];
                edges[t][side][i - 1][0] = i - 1 - next_random() % span;
                edges[t][side][i - 1][1] = i;
            }
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 5; round++) {
        for (int t = 0; t < 4; t++) {
            int64_t d = minimum_diameter_after_merge(edges[t][0], N - 1, edges[t][1], N - 1);
            total += d;
            check = (check * 31 + d) % 1000000007;
        }
    }
    printf("4 pairs of trees of 100000 nodes, 5 rounds: diameter sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(edges);
    return 0;
}
