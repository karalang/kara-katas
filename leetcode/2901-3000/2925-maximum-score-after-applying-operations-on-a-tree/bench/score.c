// LeetCode #2925: Maximum Score After Applying Operations on a Tree --
// the bench's C mirror (see score.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2925;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

// edges as two arrays of ends; the adjacency in compressed rows
static int64_t maximum_score(const int64_t *ea, const int64_t *eb, int64_t n, const int64_t *values) {
    int64_t *deg = calloc((size_t)n + 1, sizeof(int64_t));
    for (int64_t i = 0; i < n - 1; i++) {
        deg[ea[i] + 1]++;
        deg[eb[i] + 1]++;
    }
    for (int64_t v = 0; v < n; v++) deg[v + 1] += deg[v];
    int64_t *fill = malloc(sizeof(int64_t) * (size_t)n);
    for (int64_t v = 0; v < n; v++) fill[v] = deg[v];
    int64_t *adj = malloc(sizeof(int64_t) * (size_t)(2 * (n - 1) + 1));
    for (int64_t i = 0; i < n - 1; i++) {
        adj[fill[ea[i]]++] = eb[i];
        adj[fill[eb[i]]++] = ea[i];
    }
    int64_t *parent = malloc(sizeof(int64_t) * (size_t)n);
    int64_t *order = malloc(sizeof(int64_t) * (size_t)n);
    for (int64_t v = 0; v < n; v++) parent[v] = -1;
    int64_t len = 1;
    order[0] = 0;
    for (int64_t i = 0; i < len; i++) {
        int64_t v = order[i];
        for (int64_t e = deg[v]; e < deg[v + 1]; e++) {
            int64_t u = adj[e];
            if (u != parent[v]) {
                parent[u] = v;
                order[len++] = u;
            }
        }
    }
    int64_t *keep = calloc((size_t)n, sizeof(int64_t));
    for (int64_t i = n - 1; i >= 0; i--) {
        int64_t v = order[i];
        int64_t below = 0;
        int leaf = 1;
        for (int64_t e = deg[v]; e < deg[v + 1]; e++) {
            int64_t u = adj[e];
            if (u != parent[v]) {
                below += keep[u];
                leaf = 0;
            }
        }
        keep[v] = leaf ? values[v] : (values[v] < below ? values[v] : below);
    }
    int64_t total = 0;
    for (int64_t v = 0; v < n; v++) total += values[v];
    int64_t answer = total - keep[0];
    free(deg);
    free(fill);
    free(adj);
    free(parent);
    free(order);
    free(keep);
    return answer;
}

int main(void) {
    enum { COUNT = 90, ROUNDS = 3, N = 20000 };
    const int64_t reaches[3] = {1, 3, 100000};
    int64_t *ea = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *eb = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *values = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        for (int64_t i = 1; i < N; i++) {
            int64_t reach = i < reaches[c % 3] ? i : reaches[c % 3];
            ea[(int64_t)c * N + i - 1] = i - 1 - next_random() % reach;
            eb[(int64_t)c * N + i - 1] = i;
        }
        for (int64_t i = 0; i < N; i++) {
            int64_t hi = next_random();
            values[(int64_t)c * N + i] = 1 + (hi * 32768 + next_random()) % 1000000000;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + maximum_score(ea + (int64_t)c * N, eb + (int64_t)c * N, N, values + (int64_t)c * N) +
                     round) %
                    1000000007;
    printf("%d trees of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(ea);
    free(eb);
    free(values);
    return 0;
}
