/*
 * Bench for LeetCode #3650: the star
 * arm on 120 cases generated in the
 * loop. Each case has n = 1000 nodes
 * and m = 6999 edges drawn from the
 * LCG seeded 3650 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across cases. First a chain of 999
 * edges (i, i + 1) of weight 10, which
 * alone would cost 9990. Then 6000
 * random edges spanning forward: u
 * uniform in 0..949, span uniform in
 * 1..50, v = u + span. Half point
 * forward, u -> v with weight
 * max(1, 10 * span - draw % 30); half
 * point backward, v -> u with weight
 * max(1, 5 * span - draw % 15), so the
 * cheap way along them is the reversal
 * u -> v at twice the weight. Either
 * way a random edge undercuts the chain
 * over its span by a little, never by
 * enough to settle the destination
 * early: labels sweep essentially the
 * whole graph, forward traversals and
 * reversals competing for every label,
 * and answers land near 5900.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + ans + 2) %
 * 1000000007 and prints "120 cases:
 * checksum N".
 */

#include <stdio.h>

typedef long long i64;

#define N 1000
#define M 6999

static i64 edges[M][3];
static i64 head[N];
static i64 nxt[2 * M];
static i64 to[2 * M];
static i64 cost[2 * M];
static i64 dist[N];
static i64 heap_d[2 * M + 1];
static i64 heap_u[2 * M + 1];
static i64 heap_len;

static void heap_push(i64 d, i64 u) {
    i64 i = heap_len++;
    heap_d[i] = d;
    heap_u[i] = u;
    while (i > 0) {
        i64 p = (i - 1) / 2;
        if (heap_d[p] < heap_d[i]
                || (heap_d[p] == heap_d[i]
                    && heap_u[p] <= heap_u[i])) {
            break;
        }
        i64 td = heap_d[p];
        heap_d[p] = heap_d[i];
        heap_d[i] = td;
        i64 tu = heap_u[p];
        heap_u[p] = heap_u[i];
        heap_u[i] = tu;
        i = p;
    }
}

static void heap_pop(i64 *d, i64 *u) {
    *d = heap_d[0];
    *u = heap_u[0];
    heap_len--;
    heap_d[0] = heap_d[heap_len];
    heap_u[0] = heap_u[heap_len];
    i64 i = 0;
    for (;;) {
        i64 l = 2 * i + 1;
        i64 r = 2 * i + 2;
        i64 s = i;
        if (l < heap_len
                && (heap_d[l] < heap_d[s]
                    || (heap_d[l] == heap_d[s]
                        && heap_u[l] < heap_u[s]))) {
            s = l;
        }
        if (r < heap_len
                && (heap_d[r] < heap_d[s]
                    || (heap_d[r] == heap_d[s]
                        && heap_u[r] < heap_u[s]))) {
            s = r;
        }
        if (s == i) break;
        i64 td = heap_d[s];
        heap_d[s] = heap_d[i];
        heap_d[i] = td;
        i64 tu = heap_u[s];
        heap_u[s] = heap_u[i];
        heap_u[i] = tu;
        i = s;
    }
}

static i64 min_cost(i64 n, i64 m) {
    if (n < 1) return -1;
    if (n == 1) return 0;
    for (i64 i = 0; i < n; i++) {
        head[i] = -1;
        dist[i] = 4000000000LL;
    }
    for (i64 i = 0; i < m; i++) {
        i64 u = edges[i][0];
        i64 v = edges[i][1];
        i64 w = edges[i][2];
        to[2 * i] = v;
        cost[2 * i] = w;
        nxt[2 * i] = head[u];
        head[u] = 2 * i;
        to[2 * i + 1] = u;
        cost[2 * i + 1] = 2 * w;
        nxt[2 * i + 1] = head[v];
        head[v] = 2 * i + 1;
    }
    dist[0] = 0;
    heap_len = 0;
    heap_push(0, 0);
    while (heap_len > 0) {
        i64 d, u;
        heap_pop(&d, &u);
        if (d != dist[u]) continue;
        if (u == n - 1) return d;
        for (i64 e = head[u]; e != -1;
                e = nxt[e]) {
            i64 v = to[e];
            if (d + cost[e] < dist[v]) {
                dist[v] = d + cost[e];
                heap_push(d + cost[e], v);
            }
        }
    }
    return -1;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3650;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        i64 m = 0;
        for (i64 i = 0; i < 999; i++) {
            edges[m][0] = i;
            edges[m][1] = i + 1;
            edges[m][2] = 10;
            m++;
        }
        for (i64 e = 0; e < 6000; e++) {
            i64 u = next_random(&state) % 950;
            i64 span = 1
                + next_random(&state) % 50;
            i64 v = u + span;
            i64 kind = next_random(&state) % 2;
            i64 jit = next_random(&state);
            if (kind == 0) {
                i64 w = 10 * span - jit % 30;
                if (w < 1) w = 1;
                edges[m][0] = u;
                edges[m][1] = v;
                edges[m][2] = w;
            } else {
                i64 w = 5 * span - jit % 15;
                if (w < 1) w = 1;
                edges[m][0] = v;
                edges[m][1] = u;
                edges[m][2] = w;
            }
            m++;
        }
        i64 ans = min_cost(N, m);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    printf("120 cases: checksum %lld\n", check);
    return 0;
}
