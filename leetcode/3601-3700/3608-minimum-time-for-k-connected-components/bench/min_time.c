/*
 * Bench for LeetCode #3608: the
 * star arm on 8 cases generated in
 * the loop. Each case has n =
 * 20000 nodes and m = 30000 edges
 * drawn from the LCG seeded 3608
 * -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state
 * / 65536 -- continuing across
 * cases. First k is drawn uniform
 * in 1..n. Then each edge draws u
 * and v uniform in 0..n-1 and a
 * time 1 + (draw * 32768 + draw) %
 * 1000000000, two draws, so times
 * lie in 1..1000000000.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + ans) %
 * 1000000007 and prints "8 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

#define N 20000
#define M 30000

static i64 edges[M][3];
static i64 sorted_edges[M][3];
static i64 parent[N];
static i64 comp_size[N];

static int cmp_desc(const void *a,
                    const void *b) {
    i64 ta = ((const i64 *)a)[2];
    i64 tb = ((const i64 *)b)[2];
    if (ta < tb) return 1;
    if (ta > tb) return -1;
    return 0;
}

static i64 star_find(i64 x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static i64 min_time(i64 n, i64 m, i64 k) {
    if (n <= 0 || k <= 1) return 0;
    i64 target = k > n ? n : k;
    i64 cnt = 0;
    for (i64 e = 0; e < m; e++) {
        i64 u = edges[e][0];
        i64 v = edges[e][1];
        if (u >= 0 && u < n && v >= 0
                && v < n && u != v) {
            sorted_edges[cnt][0] = u;
            sorted_edges[cnt][1] = v;
            sorted_edges[cnt][2] =
                edges[e][2];
            cnt++;
        }
    }
    qsort(sorted_edges, cnt,
          sizeof(sorted_edges[0]),
          cmp_desc);
    for (i64 i = 0; i < n; i++) {
        parent[i] = i;
        comp_size[i] = 1;
    }
    i64 comps = n;
    i64 i = 0;
    while (i < cnt) {
        i64 t = sorted_edges[i][2];
        i64 j = i;
        while (j < cnt
                && sorted_edges[j][2] == t) {
            i64 ru =
                star_find(sorted_edges[j][0]);
            i64 rv =
                star_find(sorted_edges[j][1]);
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
            }
            j++;
        }
        i = j;
        if (comps < target) {
            return t < 0 ? 0 : t;
        }
    }
    return 0;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3608;
    i64 check = 0;
    for (i64 c = 0; c < 8; c++) {
        i64 k = 1 + next_random(&state) % N;
        for (i64 e = 0; e < M; e++) {
            i64 u = next_random(&state) % N;
            i64 v = next_random(&state) % N;
            i64 hi = next_random(&state);
            i64 lo = next_random(&state);
            edges[e][0] = u;
            edges[e][1] = v;
            edges[e][2] = 1
                + (hi * 32768 + lo)
                    % 1000000000;
        }
        i64 ans = min_time(N, M, k);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("8 cases: checksum %lld\n", check);
    return 0;
}
