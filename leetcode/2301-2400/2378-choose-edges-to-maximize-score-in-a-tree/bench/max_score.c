/* LeetCode #2378 bench -- C: the star arm (recursive
   blocked/free tree DP, best positive child-edge gain) on 2000
   random cases from the LCG: 1..100 nodes, each node hanging off
   an earlier one, weights -10..10. Children are first-child /
   next-sibling links in fixed stack arrays, where the others
   allocate a vector of children per node. */
#include <stdio.h>

static long long first_child[100];
static long long next_sibling[100];
static long long edge_weight[100];

static void dfs(long long node, long long *blocked, long long *free_score) {
    long long total = 0;
    long long gain = 0;
    for (long long child = first_child[node]; child != -1;
         child = next_sibling[child]) {
        long long child_blocked, child_free;
        dfs(child, &child_blocked, &child_free);
        total += child_free;
        long long cand = edge_weight[child] + child_blocked - child_free;
        if (cand > gain) gain = cand;
    }
    *blocked = total;
    *free_score = total + gain;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2378;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        long long n = 1 + next_random(&seed) % 100;
        long long parent[100];
        parent[0] = -1;
        edge_weight[0] = -1;
        for (long long i = 1; i < n; i++) {
            parent[i] = next_random(&seed) % i;
            edge_weight[i] = next_random(&seed) % 21 - 10;
        }
        for (long long i = 0; i < n; i++) {
            first_child[i] = -1;
            next_sibling[i] = -1;
        }
        for (long long i = n - 1; i >= 1; i--) {
            next_sibling[i] = first_child[parent[i]];
            first_child[parent[i]] = i;
        }
        long long blocked, free_score;
        dfs(0, &blocked, &free_score);
        check = (check * 131 + free_score) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}
