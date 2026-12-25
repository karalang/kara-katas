// LeetCode #3544 bench -- C: the
// star arm (memoized DFS over (node,
// since, parity)) on 12 random
// recursive trees generated in the
// loop from the LCG (seed 3544).
// Each case has n = 20000: for i >=
// 1 one draw for the parent in 0..i,
// then n values in -50000..=50000;
// the arm is asked k = 50, so its
// table is n * 51 * 2 states.
// Generation is inside the timed
// region. The checksum folds in
// every answer as check = (check *
// 131 + got + 1) % 1000000007.
#include <stdio.h>
#include <string.h>

#define MAXN 20000
#define MAXK 50

static long long memo[MAXN * (MAXK + 1) * 2];
static unsigned char seen[MAXN * (MAXK + 1) * 2];
static long long head_adj[MAXN];
static long long to_adj[2 * MAXN];
static long long next_adj[2 * MAXN];
static long long nums_g[MAXN];
static long long k_g;

static long long best_subtree(long long node,
                              long long parent,
                              long long since,
                              long long parity) {
    long long idx =
        (node * (k_g + 1) + since) * 2 + parity;
    if (seen[idx]) return memo[idx];
    long long own =
        parity == 1 ? -nums_g[node] : nums_g[node];
    long long child_since =
        since + 1 < k_g ? since + 1 : k_g;
    long long best = own;
    for (long long e = head_adj[node]; e != -1;
         e = next_adj[e]) {
        long long nb = to_adj[e];
        if (nb != parent)
            best += best_subtree(nb, node,
                                 child_since,
                                 parity);
    }
    if (since >= k_g) {
        long long inv_since = k_g < 1 ? k_g : 1;
        long long flipped = -own;
        for (long long e = head_adj[node];
             e != -1; e = next_adj[e]) {
            long long nb = to_adj[e];
            if (nb != parent)
                flipped += best_subtree(
                    nb, node, inv_since,
                    1 - parity);
        }
        if (flipped > best) best = flipped;
    }
    memo[idx] = best;
    seen[idx] = 1;
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long n = 20000;
    long long seed = 3544;
    long long check = 0;
    k_g = 50;
    for (long long c = 0; c < 12; c++) {
        for (long long i = 0; i < n; i++)
            head_adj[i] = -1;
        long long m = 0;
        for (long long i = 1; i < n; i++) {
            long long parent =
                next_random(&seed) % i;
            to_adj[m] = i;
            next_adj[m] = head_adj[parent];
            head_adj[parent] = m++;
            to_adj[m] = parent;
            next_adj[m] = head_adj[i];
            head_adj[i] = m++;
        }
        for (long long i = 0; i < n; i++)
            nums_g[i] = next_random(&seed)
                % 100001 - 50000;
        memset(seen, 0, (size_t)(n * (k_g + 1) * 2));
        long long got = best_subtree(0, -1, k_g, 0);
        check = (check * 131 + got + 1) % 1000000007;
    }
    printf("12 cases: checksum %lld\n", check);
    return 0;
}
