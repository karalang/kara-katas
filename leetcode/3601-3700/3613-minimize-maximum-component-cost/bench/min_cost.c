/*
 * Bench for LeetCode #3613: the
 * star arm on 100 cases generated
 * in the loop. Each case is a
 * connected graph on n = 2000
 * nodes with m = 6000 edges drawn
 * from the LCG seeded 3613 --
 * state = (state * 1103515245 +
 * 12345) % 2147483648, draw =
 * state / 65536 -- continuing
 * across cases. First k is drawn
 * uniform in 1..n. Then a random
 * spanning tree: node i (from 1)
 * joins a uniform earlier node.
 * Then extra edges with uniform
 * endpoints (self-loops and
 * duplicates allowed; the star arm
 * ignores self-loops) until there
 * are 6000 edges. Every weight is
 * 1 + (draw * 32768 + draw) %
 * 1000000, two draws, so weights
 * lie in 1..1000000. Generation
 * is inside the timed region for
 * every implementation. The sink
 * folds every answer as check =
 * (check * 131 + ans + 1) %
 * 1000000007 and prints "100
 * cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

#define N 2000
#define M 6000

static i64 edges[M][3];
static i64 sorted_edges[M][3];
static i64 parent[N];
static i64 comp_size[N];

static int cmp_asc(const void *a,
                   const void *b) {
    i64 wa = ((const i64 *)a)[2];
    i64 wb = ((const i64 *)b)[2];
    if (wa < wb) return -1;
    if (wa > wb) return 1;
    return 0;
}

static i64 star_find(i64 x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static i64 min_cost(i64 n, i64 m, i64 k) {
    if (n <= 0 || k >= n) return 0;
    i64 target = k < 1 ? 1 : k;
    i64 cnt = 0;
    i64 max_w = 0;
    for (i64 e = 0; e < m; e++) {
        i64 u = edges[e][0];
        i64 v = edges[e][1];
        i64 w = edges[e][2];
        if (u >= 0 && u < n && v >= 0
                && v < n && u != v) {
            sorted_edges[cnt][0] = u;
            sorted_edges[cnt][1] = v;
            sorted_edges[cnt][2] = w;
            cnt++;
            if (w > max_w) max_w = w;
        }
    }
    qsort(sorted_edges, cnt,
          sizeof(sorted_edges[0]),
          cmp_asc);
    for (i64 i = 0; i < n; i++) {
        parent[i] = i;
        comp_size[i] = 1;
    }
    i64 comps = n;
    i64 ans = 0;
    for (i64 e = 0; e < cnt; e++) {
        if (comps <= target) break;
        i64 ru = star_find(sorted_edges[e][0]);
        i64 rv = star_find(sorted_edges[e][1]);
        if (ru != rv) {
            if (comp_size[ru]
                    < comp_size[rv]) {
                parent[ru] = rv;
                comp_size[rv] +=
                    comp_size[ru];
            } else {
                parent[rv] = ru;
                comp_size[ru] +=
                    comp_size[rv];
            }
            comps--;
            ans = sorted_edges[e][2];
        }
    }
    if (comps > target) return max_w;
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

static i64 bench_weight(i64 *state) {
    i64 hi = next_random(state);
    i64 lo = next_random(state);
    return 1 + (hi * 32768 + lo) % 1000000;
}

int main(void) {
    i64 state = 3613;
    i64 check = 0;
    for (i64 c = 0; c < 100; c++) {
        i64 k = 1 + next_random(&state) % N;
        i64 m = 0;
        for (i64 i = 1; i < N; i++) {
            i64 p = next_random(&state) % i;
            i64 w = bench_weight(&state);
            edges[m][0] = i;
            edges[m][1] = p;
            edges[m][2] = w;
            m++;
        }
        while (m < M) {
            i64 u = next_random(&state) % N;
            i64 v = next_random(&state) % N;
            i64 w = bench_weight(&state);
            edges[m][0] = u;
            edges[m][1] = v;
            edges[m][2] = w;
            m++;
        }
        i64 ans = min_cost(N, M, k);
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    printf("100 cases: checksum %lld\n",
           check);
    return 0;
}
