// LeetCode #1443 bench -- C: recursive DFS over CSR adjacency, same workload.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 100000
static int head[N + 1];
static int adj[2 * N];
static char has_apple[N];
static long dfs(int node, int parent) {
    long total = 0;
    for (int i = head[node]; i < head[node + 1]; i++) {
        int next = adj[i];
        if (next != parent) total += dfs(next, node);
    }
    if (node != 0 && (total > 0 || has_apple[node])) return total + 2;
    return total;
}
int main(void) {
    long seed = 1443;
    long check = 0;
    static int deg[N];
    for (int round = 0; round < 50; round++) {
        memset(deg, 0, sizeof deg);
        for (int i = 1; i < N; i++) { deg[(i - 1) / 2]++; deg[i]++; }
        head[0] = 0;
        for (int i = 0; i < N; i++) head[i + 1] = head[i] + deg[i];
        static int fill[N];
        memcpy(fill, head, sizeof fill);
        for (int i = 1; i < N; i++) {
            int p = (i - 1) / 2;
            adj[fill[p]++] = i;
            adj[fill[i]++] = p;
        }
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245L + 12345) % 2147483648L;
            has_apple[i] = (seed / 65536) % 7 == 0;
        }
        check = (check * 131 + dfs(0, -1)) % 1000000007L;
    }
    printf("50 rounds of 100000 nodes: checksum %ld\n", check);
    return 0;
}
