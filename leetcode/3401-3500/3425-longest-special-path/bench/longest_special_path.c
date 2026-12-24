// LeetCode #3425 bench -- C: the star arm
// (sliding-window DFS with last-occurrence depths and
// root-distance prefixes) on 50 trees from the LCG,
// each 20000 nodes: nums[i] in 0..63, and node i > 0
// attached to a uniform earlier parent with length
// 1..10. Bench values lie in 0..63, so the
// last-occurrence table is a direct-indexed array
// instead of a hash map; adjacency is head/next
// linked lists over the edge arrays. Both answer
// components fold into the checksum. Generation is
// inside the timed region.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 20000

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

typedef struct {
    long long node, parent, depth, dist, stage, prev_last, old_left;
} Frame;

int main(void) {
    long long seed = 3425;
    long long check = 0;
    long long *nums = malloc(N * sizeof(long long));
    long long *eu = malloc(N * sizeof(long long));
    long long *ev = malloc(N * sizeof(long long));
    long long *ew = malloc(N * sizeof(long long));
    long long *head = malloc(N * sizeof(long long));
    long long *eto = malloc(2 * N * sizeof(long long));
    long long *ewt = malloc(2 * N * sizeof(long long));
    long long *enext = malloc(2 * N * sizeof(long long));
    long long *prefix = malloc(N * sizeof(long long));
    Frame *stack = malloc(2 * N * sizeof(Frame));
    for (int q = 0; q < 50; q++) {
        int m = 0;
        for (long long i = 0; i < N; i++) {
            nums[i] = next_random(&seed) % 64;
            if (i > 0) {
                eu[m] = next_random(&seed) % i;
                ev[m] = i;
                ew[m] = 1 + next_random(&seed) % 10;
                m++;
            }
        }
        for (int i = 0; i < N; i++) {
            head[i] = -1;
        }
        int ec = 0;
        for (int i = 0; i < m; i++) {
            eto[ec] = ev[i]; ewt[ec] = ew[i];
            enext[ec] = head[eu[i]]; head[eu[i]] = ec++;
            eto[ec] = eu[i]; ewt[ec] = ew[i];
            enext[ec] = head[ev[i]]; head[ev[i]] = ec++;
        }
        long long last[64];
        for (int i = 0; i < 64; i++) {
            last[i] = -1;
        }
        long long left = 0, best_len = 0, best_nodes = 1;
        long long prefix_len = 0;
        int sp = 0;
        stack[sp++] = (Frame){0, -1, 0, 0, 0, -1, 0};
        while (sp > 0) {
            Frame fr = stack[--sp];
            if (fr.stage == 1) {
                last[nums[fr.node]] = fr.prev_last;
                left = fr.old_left;
                continue;
            }
            long long v = nums[fr.node];
            long long prev = last[v];
            long long old_left = left;
            if (prev + 1 > left) {
                left = prev + 1;
            }
            last[v] = fr.depth;
            if (prefix_len == fr.depth) {
                prefix[prefix_len++] = fr.dist;
            } else {
                prefix[fr.depth] = fr.dist;
            }
            long long cand = fr.dist - prefix[left];
            long long nodes = fr.depth - left + 1;
            if (cand > best_len
                || (cand == best_len && nodes < best_nodes)) {
                best_len = cand;
                best_nodes = nodes;
            }
            stack[sp++] = (Frame){fr.node, fr.parent, fr.depth,
                                  fr.dist, 1, prev, old_left};
            for (long long e = head[fr.node]; e != -1; e = enext[e]) {
                if (eto[e] != fr.parent) {
                    stack[sp++] = (Frame){eto[e], fr.node,
                                          fr.depth + 1,
                                          fr.dist + ewt[e], 0, -1, 0};
                }
            }
        }
        check = (check * 131 + best_len) % 1000000007;
        check = (check * 131 + best_nodes) % 1000000007;
    }
    printf("50 queries: checksum %lld\n", check);
    return 0;
}
