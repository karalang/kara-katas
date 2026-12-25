/*
 * Bench for LeetCode #3604: the star
 * arm on 120 cases generated in the
 * loop. Each case has n = 1000 nodes
 * and m = 6999 edges drawn from the
 * LCG seeded 3604 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across cases. First a chain of 999
 * edges (i, i + 1) with window [4i,
 * 4i + 3], which the traveller rides
 * arriving at node i at time 4i - 3
 * and at the destination at 3993.
 * Then 6000 random edges: u uniform in
 * 0..999, v = (u + 1 + draw % 999) %
 * 1000 so v != u, window start max(0,
 * 4v - 10 + draw % 8) and end start +
 * draw % 64. Windows open in node
 * order, a little before the chain
 * reaches their head, so earliest
 * arrivals sweep essentially the whole
 * graph before the destination settles
 * and the random edges compete with
 * the chain for every label.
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

static i64 edges[M][4];
static i64 head[N];
static i64 nxt[M];
static i64 dist[N];
static i64 heap_t[M + 1];
static i64 heap_u[M + 1];
static i64 heap_len;

static void heap_push(i64 t, i64 u) {
    i64 i = heap_len++;
    heap_t[i] = t;
    heap_u[i] = u;
    while (i > 0) {
        i64 p = (i - 1) / 2;
        if (heap_t[p] < heap_t[i]
                || (heap_t[p] == heap_t[i]
                    && heap_u[p] <= heap_u[i])) {
            break;
        }
        i64 tt = heap_t[p];
        heap_t[p] = heap_t[i];
        heap_t[i] = tt;
        i64 uu = heap_u[p];
        heap_u[p] = heap_u[i];
        heap_u[i] = uu;
        i = p;
    }
}

static void heap_pop(i64 *t, i64 *u) {
    *t = heap_t[0];
    *u = heap_u[0];
    heap_len--;
    heap_t[0] = heap_t[heap_len];
    heap_u[0] = heap_u[heap_len];
    i64 i = 0;
    for (;;) {
        i64 l = 2 * i + 1;
        i64 r = 2 * i + 2;
        i64 s = i;
        if (l < heap_len
                && (heap_t[l] < heap_t[s]
                    || (heap_t[l] == heap_t[s]
                        && heap_u[l] < heap_u[s]))) {
            s = l;
        }
        if (r < heap_len
                && (heap_t[r] < heap_t[s]
                    || (heap_t[r] == heap_t[s]
                        && heap_u[r] < heap_u[s]))) {
            s = r;
        }
        if (s == i) break;
        i64 tt = heap_t[s];
        heap_t[s] = heap_t[i];
        heap_t[i] = tt;
        i64 uu = heap_u[s];
        heap_u[s] = heap_u[i];
        heap_u[i] = uu;
        i = s;
    }
}

static i64 min_time(i64 n, i64 m) {
    if (n < 1) return -1;
    if (n == 1) return 0;
    for (i64 i = 0; i < n; i++) {
        head[i] = -1;
        dist[i] = 4000000000LL;
    }
    for (i64 i = 0; i < m; i++) {
        nxt[i] = head[edges[i][0]];
        head[edges[i][0]] = i;
    }
    dist[0] = 0;
    heap_len = 0;
    heap_push(0, 0);
    while (heap_len > 0) {
        i64 t, u;
        heap_pop(&t, &u);
        if (t != dist[u]) continue;
        if (u == n - 1) return t;
        for (i64 e = head[u]; e != -1;
                e = nxt[e]) {
            i64 v = edges[e][1];
            i64 depart = t > edges[e][2]
                ? t : edges[e][2];
            if (depart <= edges[e][3]
                    && depart + 1 < dist[v]) {
                dist[v] = depart + 1;
                heap_push(depart + 1, v);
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
    i64 state = 3604;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        i64 m = 0;
        for (i64 i = 0; i < 999; i++) {
            edges[m][0] = i;
            edges[m][1] = i + 1;
            edges[m][2] = 4 * i;
            edges[m][3] = 4 * i + 3;
            m++;
        }
        for (i64 e = 0; e < 6000; e++) {
            i64 u = next_random(&state) % 1000;
            i64 v = (u + 1
                + next_random(&state) % 999)
                % 1000;
            i64 raw = 4 * v - 10
                + next_random(&state) % 8;
            i64 start = raw < 0 ? 0 : raw;
            i64 end = start
                + next_random(&state) % 64;
            edges[m][0] = u;
            edges[m][1] = v;
            edges[m][2] = start;
            edges[m][3] = end;
            m++;
        }
        i64 ans = min_time(N, m);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    printf("120 cases: checksum %lld\n", check);
    return 0;
}
