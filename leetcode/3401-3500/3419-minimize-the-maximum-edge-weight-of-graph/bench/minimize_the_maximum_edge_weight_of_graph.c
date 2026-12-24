// LeetCode #3419 bench -- C: the star arm (binary
// search the weight cap, DFS reachability on the
// reversed graph per cap) on 3 graphs from the LCG,
// each n = 20000 with 100000 edges (the constraint
// maximum): a chain i -> i - 1 so the answer always
// exists, plus 80001 random edges. Weights are
// 1 + next % 1000000, so at most 32768 from this
// LCG. Threshold is 1. The reversed adjacency is
// CSR. The checksum folds in each answer.
// Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int reachable(const long long *off, const long long *to,
                     const long long *wt, long long n, long long cap,
                     char *seen, long long *stack) {
    memset(seen, 0, n);
    long long sp = 0;
    stack[sp++] = 0;
    seen[0] = 1;
    long long count = 1;
    while (sp > 0) {
        long long u = stack[--sp];
        for (long long i = off[u]; i < off[u + 1]; i++) {
            long long a = to[i];
            if (wt[i] <= cap && !seen[a]) {
                seen[a] = 1;
                count++;
                stack[sp++] = a;
            }
        }
    }
    return count == n;
}

static long long min_max_weight(long long n, const long long *edges,
                                long long m, long long threshold) {
    if (n <= 1) {
        return 0;
    }
    if (threshold == 0) {
        return -1;
    }
    long long *off = calloc(n + 1, sizeof(long long));
    long long max_w = 0;
    for (long long i = 0; i < m; i++) {
        off[edges[3 * i + 1] + 1]++;
        if (edges[3 * i + 2] > max_w) {
            max_w = edges[3 * i + 2];
        }
    }
    for (long long v = 0; v < n; v++) {
        off[v + 1] += off[v];
    }
    long long *to = malloc(m * sizeof(long long));
    long long *wt = malloc(m * sizeof(long long));
    long long *fill = malloc(n * sizeof(long long));
    memcpy(fill, off, n * sizeof(long long));
    for (long long i = 0; i < m; i++) {
        long long b = edges[3 * i + 1];
        to[fill[b]] = edges[3 * i];
        wt[fill[b]] = edges[3 * i + 2];
        fill[b]++;
    }
    char *seen = malloc(n);
    long long *stack = malloc(n * sizeof(long long));
    long long ans;
    if (!reachable(off, to, wt, n, max_w, seen, stack)) {
        ans = -1;
    } else {
        long long lo = 0, hi = max_w;
        while (lo < hi) {
            long long mid = (lo + hi) / 2;
            if (reachable(off, to, wt, n, mid, seen, stack)) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        ans = lo;
    }
    free(off);
    free(to);
    free(wt);
    free(fill);
    free(seen);
    free(stack);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const long long n = 20000;
    const long long m = 100000;
    long long seed = 3419;
    long long check = 0;
    long long *edges = malloc(3 * m * sizeof(long long));
    for (int q = 0; q < 3; q++) {
        long long idx = 0;
        for (long long i = 1; i < n; i++) {
            edges[3 * idx] = i;
            edges[3 * idx + 1] = i - 1;
            edges[3 * idx + 2] = 1 + next_random(&seed) % 1000000;
            idx++;
        }
        for (long long i = 0; i < 80001; i++) {
            edges[3 * idx] = next_random(&seed) % n;
            edges[3 * idx + 1] = next_random(&seed) % n;
            edges[3 * idx + 2] = 1 + next_random(&seed) % 1000000;
            idx++;
        }
        long long got = min_max_weight(n, edges, m, 1);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    free(edges);
    printf("3 queries: checksum %lld\n", check);
    return 0;
}
