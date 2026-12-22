// LeetCode #1766 bench -- C: the star arm (per-value ancestor
// stacks over a DFS, coprime value lists precomputed once from
// the gcd) on 10 rounds of a 100000-node binary heap-shaped tree,
// values 1..50 from the LCG. Children are implicit in the heap
// shape (2i+1, 2i+2); stacks are fixed arrays (depth < 17).
#include <stdio.h>

#define N 100000

static int nums[N];
static int ans[N];
static int coprimes[51][50];
static int coprime_count[51];
static int stack_depth[51][64];
static int stack_node[51][64];
static int stack_len[51];

static int gcd(int a, int b) {
    return b == 0 ? a : gcd(b, a % b);
}

static void dfs(int node, int depth) {
    int v = nums[node];
    int best_depth = -1;
    int best = -1;
    for (int i = 0; i < coprime_count[v]; i++) {
        int u = coprimes[v][i];
        if (stack_len[u] > 0 && stack_depth[u][stack_len[u] - 1] > best_depth) {
            best_depth = stack_depth[u][stack_len[u] - 1];
            best = stack_node[u][stack_len[u] - 1];
        }
    }
    ans[node] = best;
    stack_depth[v][stack_len[v]] = depth;
    stack_node[v][stack_len[v]] = node;
    stack_len[v]++;
    for (int k = 1; k < 3; k++) {
        int child = 2 * node + k;
        if (child < N) {
            dfs(child, depth + 1);
        }
    }
    stack_len[v]--;
}

int main(void) {
    for (int a = 0; a < 51; a++) {
        coprime_count[a] = 0;
        for (int b = 1; b < 51; b++) {
            if (gcd(a, b) == 1) {
                coprimes[a][coprime_count[a]++] = b;
            }
        }
    }
    long long seed = 1766;
    long long check = 0;
    for (int round = 0; round < 10; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            nums[i] = 1 + (int)((seed / 65536) % 50);
        }
        for (int v = 0; v < 51; v++) {
            stack_len[v] = 0;
        }
        dfs(0, 0);
        check = (check * 131 + N + 2) % 1000000007;
        for (int i = 0; i < N; i++) {
            check = (check * 131 + ans[i] + 2) % 1000000007;
        }
    }
    printf("10 rounds of 100000 nodes: checksum %lld\n", check);
    return 0;
}
