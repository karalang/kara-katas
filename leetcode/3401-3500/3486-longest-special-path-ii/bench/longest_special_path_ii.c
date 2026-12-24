// LeetCode #3486 bench -- C: the star arm (DFS
// keeping the two largest previous-occurrence depths
// on the root path; window top is the second-largest
// prev plus one) on 50 trees of 20000 nodes from the
// LCG (seed 3486), each node i > 0 attached to a
// uniform earlier parent with length 1..10, values
// in 0..63. Generation is inside the timed region.
// The C mirror specialises where the bench lets it:
// values in 0..63 make the last-occurrence table a
// direct-indexed array instead of a hash map, and
// adjacency is flat head/next arrays instead of a
// vector of vectors. The checksum folds in both
// answer components.
#include <stdio.h>
#include <string.h>

#define N 20000

static int eu[N - 1], ev[N - 1];
static long long ew[N - 1];
static int nums[N];
static int head[N];
static int adj_to[2 * (N - 1)];
static long long adj_w[2 * (N - 1)];
static int adj_next[2 * (N - 1)];
static long long prefix[N];
static int last_depth[64];

struct frame {
    int node, parent, depth, stage;
    long long dist;
    int prev_last, old_top1, old_top2;
};
static struct frame stack[2 * N + 5];

static void solve(long long *best_len, long long *best_nodes) {
    for (int i = 0; i < N; i++) head[i] = -1;
    int slot = 0;
    for (int i = 0; i < N - 1; i++) {
        adj_to[slot] = ev[i];
        adj_w[slot] = ew[i];
        adj_next[slot] = head[eu[i]];
        head[eu[i]] = slot++;
        adj_to[slot] = eu[i];
        adj_w[slot] = ew[i];
        adj_next[slot] = head[ev[i]];
        head[ev[i]] = slot++;
    }
    for (int i = 0; i < 64; i++) last_depth[i] = -1;
    int top1 = -1, top2 = -1;
    *best_len = 0;
    *best_nodes = 1;
    int sp = 0;
    stack[sp++] = (struct frame){0, -1, 0, 0, 0, -1, -1, -1};
    while (sp > 0) {
        struct frame fr = stack[--sp];
        if (fr.stage == 1) {
            last_depth[nums[fr.node]] = fr.prev_last;
            top1 = fr.old_top1;
            top2 = fr.old_top2;
            continue;
        }
        int v = nums[fr.node];
        int prev = last_depth[v];
        int old_top1 = top1, old_top2 = top2;
        if (prev > top1) {
            top2 = top1;
            top1 = prev;
        } else if (prev > top2) {
            top2 = prev;
        }
        last_depth[v] = fr.depth;
        prefix[fr.depth] = fr.dist;
        int left = top2 + 1;
        long long cand = fr.dist - prefix[left];
        long long nodes = fr.depth - left + 1;
        if (cand > *best_len ||
            (cand == *best_len && nodes < *best_nodes)) {
            *best_len = cand;
            *best_nodes = nodes;
        }
        stack[sp++] = (struct frame){fr.node, fr.parent, fr.depth, 1,
                                     fr.dist, prev, old_top1, old_top2};
        for (int s = head[fr.node]; s >= 0; s = adj_next[s]) {
            int to = adj_to[s];
            if (to != fr.parent) {
                stack[sp++] = (struct frame){to, fr.node, fr.depth + 1, 0,
                                             fr.dist + adj_w[s], -1, -1, -1};
            }
        }
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3486;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 1; i < N; i++) {
            eu[i - 1] = (int)(next_random(&seed) % i);
            ev[i - 1] = i;
            ew[i - 1] = 1 + next_random(&seed) % 10;
        }
        for (int i = 0; i < N; i++)
            nums[i] = (int)(next_random(&seed) % 64);
        long long best_len, best_nodes;
        solve(&best_len, &best_nodes);
        check = (check * 131 + best_len) % 1000000007;
        check = (check * 131 + best_nodes) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
