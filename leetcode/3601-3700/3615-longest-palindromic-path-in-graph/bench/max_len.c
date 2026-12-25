/*
 * Bench for LeetCode #3615: the
 * star arm on 100 queries, each
 * n = 14 with labels over
 * {a, b, c, d} and each pair an
 * edge with probability 35/100,
 * generated in the loop from the
 * LCG seeded 3615 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state /
 * 65536 -- continuing across
 * queries. Labels are drawn
 * first (draw % 4), then one
 * draw per pair i < j in order
 * (edge when draw % 100 < 35).
 * Generation is inside the timed
 * region for every
 * implementation. The sink folds
 * every answer as check =
 * (check * 131 + ans) %
 * 1000000007 and prints
 * "100 cases: checksum N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

static void star_push(char *seen, i64 *qmask,
        i64 *qu, i64 *qv, i64 *qlen, i64 n,
        i64 mask, i64 u, i64 v) {
    i64 x = u < v ? u : v;
    i64 y = u > v ? u : v;
    i64 idx = (mask * n + x) * n + y;
    if (!seen[idx]) {
        seen[idx] = 1;
        qmask[*qlen] = mask;
        qu[*qlen] = x;
        qv[*qlen] = y;
        (*qlen)++;
    }
}

static i64 max_len(i64 n, const i64 *eu,
        const i64 *ev, i64 m,
        const char *label) {
    if (n < 1) {
        return 0;
    }
    i64 adj[14][14];
    i64 deg[14] = {0};
    for (i64 i = 0; i < m; i++) {
        adj[eu[i]][deg[eu[i]]++] = ev[i];
        adj[ev[i]][deg[ev[i]]++] = eu[i];
    }
    i64 total = 1LL << n;
    i64 states = total * n * n;
    char *seen = calloc((size_t)states, 1);
    i64 *qmask = malloc(
        (size_t)states * sizeof(i64));
    i64 *qu = malloc(
        (size_t)states * sizeof(i64));
    i64 *qv = malloc(
        (size_t)states * sizeof(i64));
    i64 qlen = 0;
    for (i64 u = 0; u < n; u++) {
        star_push(seen, qmask, qu, qv, &qlen,
            n, 1LL << u, u, u);
    }
    for (i64 i = 0; i < m; i++) {
        if (label[eu[i]] == label[ev[i]]) {
            star_push(seen, qmask, qu, qv,
                &qlen, n,
                (1LL << eu[i])
                    | (1LL << ev[i]),
                eu[i], ev[i]);
        }
    }
    i64 ans = 1;
    for (i64 head = 0; head < qlen; head++) {
        i64 mask = qmask[head];
        i64 u = qu[head];
        i64 v = qv[head];
        i64 pc = 0;
        for (i64 i = 0; i < n; i++) {
            if (mask & (1LL << i)) {
                pc++;
            }
        }
        if (pc > ans) {
            ans = pc;
        }
        for (i64 ai = 0; ai < deg[u]; ai++) {
            i64 a = adj[u][ai];
            if (mask & (1LL << a)) {
                continue;
            }
            for (i64 bi = 0; bi < deg[v];
                    bi++) {
                i64 b = adj[v][bi];
                if (b != a
                        && !(mask & (1LL << b))
                        && label[a] == label[b]) {
                    star_push(seen, qmask, qu,
                        qv, &qlen, n,
                        mask | (1LL << a)
                            | (1LL << b),
                        a, b);
                }
            }
        }
    }
    free(seen);
    free(qmask);
    free(qu);
    free(qv);
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 state = 3615;
    i64 check = 0;
    for (int q = 0; q < 100; q++) {
        i64 n = 14;
        char label[14];
        for (i64 i = 0; i < n; i++) {
            label[i] = (char)('a'
                + next_random(&state) % 4);
        }
        i64 eu[91];
        i64 ev[91];
        i64 m = 0;
        for (i64 i = 0; i < n; i++) {
            for (i64 j = i + 1; j < n; j++) {
                if (next_random(&state) % 100
                        < 35) {
                    eu[m] = i;
                    ev[m] = j;
                    m++;
                }
            }
        }
        check = (check * 131
            + max_len(n, eu, ev, m, label))
            % 1000000007LL;
    }
    printf("100 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
