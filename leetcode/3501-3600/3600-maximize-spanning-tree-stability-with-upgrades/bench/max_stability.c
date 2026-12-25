/*
 * Bench for LeetCode #3600: the star
 * arm on 80 cases generated in the
 * loop. Each case has n = 600 nodes
 * and m = 2400 edges drawn from the
 * LCG seeded 3600 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across cases. First k is drawn
 * uniform in 0..50. Then a chain of
 * 599 edges (i, i + 1), each with
 * strength 1 + draw % 100000 (so
 * 1..32768, the draw range) and must
 * with probability 1/8, which keeps
 * the graph connected and the must
 * edges acyclic. Then 1801 random
 * optional edges: u uniform in
 * 0..599, v = (u + 1 + draw % 599) %
 * 600 so v != u, strength as above.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + ans + 2) %
 * 1000000007 and prints "80 cases:
 * checksum N".
 */

#include <stdio.h>

typedef long long i64;

#define N 600
#define M 2400

static i64 edges[M][4];

static i64 uf_find(i64 *parent, i64 x0) {
    i64 x = x0;
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static int uf_union(i64 *parent,
                    i64 a, i64 b) {
    i64 ra = uf_find(parent, a);
    i64 rb = uf_find(parent, b);
    if (ra == rb) return 0;
    parent[ra] = rb;
    return 1;
}

static int star_feasible(i64 n, i64 m,
                         i64 k, i64 lim) {
    static i64 parent[N];
    for (i64 i = 0; i < n; i++) {
        parent[i] = i;
    }
    i64 unions = 0;
    for (i64 i = 0; i < m; i++) {
        if (edges[i][3] == 1) {
            if (edges[i][2] < lim) return 0;
            if (!uf_union(parent, edges[i][0],
                          edges[i][1])) {
                return 0;
            }
            unions++;
        }
    }
    for (i64 i = 0; i < m; i++) {
        if (edges[i][3] != 1
                && edges[i][2] >= lim) {
            if (uf_union(parent, edges[i][0],
                         edges[i][1])) {
                unions++;
            }
        }
    }
    i64 used = 0;
    for (i64 i = 0; i < m; i++) {
        if (edges[i][3] != 1
                && edges[i][2] < lim
                && 2 * edges[i][2] >= lim) {
            if (uf_union(parent, edges[i][0],
                         edges[i][1])) {
                unions++;
                used++;
                if (used > k) return 0;
            }
        }
    }
    return unions == n - 1;
}

static i64 max_stability(i64 n, i64 m,
                         i64 k) {
    if (n < 2 || k < 0 || m == 0) return -1;
    int has_must = 0;
    i64 min_must = 0;
    i64 max_opt = 0;
    for (i64 i = 0; i < m; i++) {
        if (edges[i][3] == 1) {
            if (!has_must
                    || edges[i][2] < min_must) {
                min_must = edges[i][2];
            }
            has_must = 1;
        } else if (edges[i][2] > max_opt) {
            max_opt = edges[i][2];
        }
    }
    i64 hi = has_must ? min_must
                      : 2 * max_opt;
    i64 lo = 1;
    i64 ans = -1;
    while (lo <= hi) {
        i64 mid = lo + (hi - lo) / 2;
        if (star_feasible(n, m, k, mid)) {
            ans = mid;
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3600;
    i64 check = 0;
    for (i64 c = 0; c < 80; c++) {
        i64 k = next_random(&state) % 51;
        i64 m = 0;
        for (i64 i = 0; i < 599; i++) {
            i64 s = 1
                + next_random(&state) % 100000;
            i64 must =
                next_random(&state) % 8 == 0
                    ? 1 : 0;
            edges[m][0] = i;
            edges[m][1] = i + 1;
            edges[m][2] = s;
            edges[m][3] = must;
            m++;
        }
        for (i64 e = 0; e < 1801; e++) {
            i64 u = next_random(&state) % 600;
            i64 v = (u + 1
                + next_random(&state) % 599)
                % 600;
            i64 s = 1
                + next_random(&state) % 100000;
            edges[m][0] = u;
            edges[m][1] = v;
            edges[m][2] = s;
            edges[m][3] = 0;
            m++;
        }
        i64 ans = max_stability(N, m, k);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    printf("80 cases: checksum %lld\n", check);
    return 0;
}
