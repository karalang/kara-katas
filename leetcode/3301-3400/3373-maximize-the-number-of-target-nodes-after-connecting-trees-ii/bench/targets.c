// LeetCode #3373 -- the bench in C, the ★ arm: each tree split in two by
// the parity of a node's depth, coloured by a breadth-first walk from node
// 0; a node of the first tree has its own colour's count there plus the
// larger of the second tree's two counts. Each tree's neighbours kept as
// slices of one block, sized by counting first; the queue an array with a
// head index.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define ROUNDS 12

static void colours(const int64_t (*edges)[2], int64_t m, int64_t *colour, int64_t counts[2]) {
    int64_t n = m + 1;
    int64_t *start = calloc(n + 1, sizeof(int64_t));
    int64_t *adj = malloc(2 * m * sizeof(int64_t));
    for (int64_t i = 0; i < m; i++) {
        start[edges[i][0] + 1]++;
        start[edges[i][1] + 1]++;
    }
    for (int64_t i = 0; i < n; i++) start[i + 1] += start[i];
    int64_t *fill = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) fill[i] = start[i];
    for (int64_t i = 0; i < m; i++) {
        int64_t u = edges[i][0], v = edges[i][1];
        adj[fill[u]++] = v;
        adj[fill[v]++] = u;
    }
    free(fill);
    for (int64_t i = 0; i < n; i++) colour[i] = -1;
    counts[0] = counts[1] = 0;
    int64_t *queue = malloc(n * sizeof(int64_t));
    int64_t head = 0, len = 0;
    colour[0] = 0;
    queue[len++] = 0;
    while (head < len) {
        int64_t u = queue[head++];
        counts[colour[u]]++;
        for (int64_t j = start[u]; j < start[u + 1]; j++) {
            int64_t v = adj[j];
            if (colour[v] < 0) {
                colour[v] = 1 - colour[u];
                queue[len++] = v;
            }
        }
    }
    free(queue);
    free(start);
    free(adj);
}

static void max_target_nodes(const int64_t (*e1)[2], const int64_t (*e2)[2], int64_t m, int64_t *out) {
    int64_t *colour = malloc((m + 1) * sizeof(int64_t));
    int64_t *other = malloc((m + 1) * sizeof(int64_t));
    int64_t counts[2], counts2[2];
    colours(e1, m, colour, counts);
    colours(e2, m, other, counts2);
    int64_t best = counts2[0] > counts2[1] ? counts2[0] : counts2[1];
    for (int64_t u = 0; u <= m; u++) out[u] = counts[colour[u]] + best;
    free(colour);
    free(other);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static void random_tree(int64_t *seed, int64_t (*edges)[2]) {
    // two draws a parent, since a draw is less than 32768
    for (int64_t i = 1; i < N; i++) {
        int64_t a = next_random(seed);
        int64_t b = next_random(seed);
        edges[i - 1][0] = (a * 32768 + b) % i;
        edges[i - 1][1] = i;
    }
}

int main(void) {
    // two random trees of 10^5 nodes, the constraints' most, drawn once;
    // then 12 rounds, the r-th hanging one node of each tree from a new
    // parent and answering again
    static int64_t edges1[N - 1][2], edges2[N - 1][2], out[N];
    int64_t seed = 3373;
    random_tree(&seed, edges1);
    random_tree(&seed, edges2);
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        int64_t i = 1 + r * 7919 % (N - 1);
        edges1[i - 1][0] = next_random(&seed) % i;
        edges2[i - 1][0] = next_random(&seed) % i;
        max_target_nodes((const int64_t (*)[2])edges1, (const int64_t (*)[2])edges2, N - 1, out);
        for (int64_t u = 0; u < N; u++) {
            total += out[u];
            check = (check * 31 + out[u]) % 1000000007;
        }
    }
    printf("12 rounds over 100000 and 100000 nodes: sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}
