// LeetCode #3558 bench -- C: the star
// arm (adjacency list, breadth-first
// levels from the root 1, answer
// 2^(d-1) modulo 1000000007 by binary
// exponentiation for the deepest
// depth d) on 20 trees of 20000 nodes
// generated in the loop from the LCG
// (seed 3558), each node i > 1
// attached to a uniform earlier node.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got + 1) % 1000000007.

#include <stdio.h>
#include <stdlib.h>

static long long pow_mod(long long base,
                         long long exp) {
    long long result = 1;
    long long b = base % 1000000007LL;
    long long e = exp;
    while (e > 0) {
        if (e % 2 == 1) {
            result = result * b % 1000000007LL;
        }
        b = b * b % 1000000007LL;
        e /= 2;
    }
    return result;
}

static long long assign_edge_weights(
        const long long *eu,
        const long long *ev, long long m) {
    if (m == 0) return 0;
    long long n = m + 1;
    long long *head = malloc(
        (size_t)(n + 1) * sizeof(long long));
    long long *to = malloc(
        (size_t)(2 * m) * sizeof(long long));
    long long *next = malloc(
        (size_t)(2 * m) * sizeof(long long));
    long long *depth = malloc(
        (size_t)(n + 1) * sizeof(long long));
    long long *frontier = malloc(
        (size_t)(n + 1) * sizeof(long long));
    long long *upcoming = malloc(
        (size_t)(n + 1) * sizeof(long long));
    for (long long i = 0; i <= n; i++) {
        head[i] = -1;
        depth[i] = -1;
    }
    for (long long i = 0; i < m; i++) {
        to[2 * i] = ev[i];
        next[2 * i] = head[eu[i]];
        head[eu[i]] = 2 * i;
        to[2 * i + 1] = eu[i];
        next[2 * i + 1] = head[ev[i]];
        head[ev[i]] = 2 * i + 1;
    }
    depth[1] = 0;
    long long frontier_len = 1;
    frontier[0] = 1;
    long long d = 0;
    while (frontier_len > 0) {
        long long upcoming_len = 0;
        for (long long i = 0;
             i < frontier_len; i++) {
            long long u = frontier[i];
            for (long long e = head[u];
                 e != -1; e = next[e]) {
                long long v = to[e];
                if (depth[v] == -1) {
                    depth[v] = d + 1;
                    upcoming[upcoming_len++] = v;
                }
            }
        }
        if (upcoming_len > 0) d += 1;
        long long *swap = frontier;
        frontier = upcoming;
        upcoming = swap;
        frontier_len = upcoming_len;
    }
    free(head);
    free(to);
    free(next);
    free(depth);
    free(frontier);
    free(upcoming);
    return pow_mod(2, d - 1);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3558;
    long long check = 0;
    long long *eu = malloc(
        19999 * sizeof(long long));
    long long *ev = malloc(
        19999 * sizeof(long long));
    for (long long c = 0; c < 20; c++) {
        for (long long i = 2; i <= 20000; i++) {
            long long parent =
                1 + next_random(&seed) % (i - 1);
            eu[i - 2] = parent;
            ev[i - 2] = i;
        }
        long long got = assign_edge_weights(
            eu, ev, 19999);
        check = (check * 131 + got + 1)
            % 1000000007LL;
    }
    free(eu);
    free(ev);
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
