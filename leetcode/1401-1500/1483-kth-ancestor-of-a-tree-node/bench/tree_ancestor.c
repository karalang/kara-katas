/* LeetCode #1483 bench -- C: the star arm, binary lifting. up[j][i] is
 * the 2^j-th ancestor of i (or -1), built level by level; a query walks
 * the bits of k. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int32_t *up; /* log levels of n entries each */
static int log_levels;
static int n_nodes;

static void tree_ancestor_new(int n, const int32_t *parent) {
    n_nodes = n;
    log_levels = 1;
    while ((1 << log_levels) <= n) log_levels++;
    up = malloc((size_t)log_levels * n * sizeof(int32_t));
    for (int i = 0; i < n; i++) up[i] = parent[i];
    for (int j = 1; j < log_levels; j++) {
        const int32_t *prev = up + (size_t)(j - 1) * n;
        int32_t *level = up + (size_t)j * n;
        for (int i = 0; i < n; i++) {
            int32_t mid = prev[i];
            level[i] = mid == -1 ? -1 : prev[mid];
        }
    }
}

static int32_t get_kth_ancestor(int32_t node, int32_t k) {
    int32_t cur = node;
    int bit = 0;
    while (k > 0 && cur != -1) {
        if (k % 2 == 1)
            cur = bit < log_levels ? up[(size_t)bit * n_nodes + cur] : -1;
        k /= 2;
        bit++;
    }
    return cur;
}

static int64_t seed_state;
static int64_t next_random(void) {
    seed_state = (seed_state * 1103515245 + 12345) % 2147483648;
    return seed_state / 65536;
}

int main(void) {
    seed_state = 1483;
    const int n = 200000;
    int32_t *parent = malloc((size_t)n * sizeof(int32_t));
    parent[0] = -1;
    for (int i = 1; i < n; i++) {
        int64_t p = i - 1 - next_random() % 3;
        parent[i] = (int32_t)(p < 0 ? 0 : p);
    }
    tree_ancestor_new(n, parent);
    free(parent);
    int64_t check = 0;
    for (int q = 0; q < 1000000; q++) {
        int32_t node = (int32_t)(next_random() % 200000);
        int32_t k = (int32_t)(next_random() % 200000);
        check = (check * 131 + get_kth_ancestor(node, k) + 1) % 1000000007;
    }
    printf("200000 nodes, 1000000 queries: checksum %lld\n", (long long)check);
    free(up);
    return 0;
}
