// Bench for LeetCode #3620: the star
// arm on 20 queries, each a DAG of n
// = 50000 nodes (the constraint
// ceiling) and m = 100000 edges (the
// constraint ceiling) generated in
// the loop from the LCG seeded 3620
// -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// A draw is only 15 bits, so node
// indices and costs use a wide draw,
// draw * 32768 + draw. Per query:
// each intermediate node is offline
// when draw % 10 == 0; the chain
// edges i -> i + 1 for i in 0..n-2
// with cost wide % 10^9; then random
// forward edges u -> v (u = wide % (n
// - 1), v = u + 1 + wide % (n - 1 -
// u), cost wide % 10^9) until there
// are 100000 edges. The budget is
// fixed at k = 10^12. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans) % 1000000007 (modulus
// added back for a -1 answer) and
// prints "20 cases: checksum N".

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int64_t to;
    int64_t cost;
    int64_t next;
} Link;

/* Kahn cycle check over all edges. */
static int valid(const int64_t *eu,
                 const int64_t *ev,
                 const int64_t *ec, int64_t m,
                 const char *online, int64_t n,
                 int64_t k) {
    if (n < 2 || k < 0 || !online[0] ||
        !online[n - 1]) {
        return 0;
    }
    int64_t *head =
        malloc(sizeof(int64_t) * (size_t)n);
    int64_t *indeg =
        calloc((size_t)n, sizeof(int64_t));
    Link *links =
        malloc(sizeof(Link) *
               (size_t)(m > 0 ? m : 1));
    for (int64_t i = 0; i < n; i++) {
        head[i] = -1;
    }
    for (int64_t i = 0; i < m; i++) {
        int64_t u = eu[i], v = ev[i];
        if (u < 0 || u >= n || v < 0 ||
            v >= n || u == v || ec[i] < 0) {
            free(head);
            free(indeg);
            free(links);
            return 0;
        }
        links[i].to = v;
        links[i].cost = ec[i];
        links[i].next = head[u];
        head[u] = i;
        indeg[v]++;
    }
    int64_t *stack =
        malloc(sizeof(int64_t) * (size_t)n);
    int64_t sp = 0;
    for (int64_t i = 0; i < n; i++) {
        if (indeg[i] == 0) {
            stack[sp++] = i;
        }
    }
    int64_t seen = 0;
    while (sp > 0) {
        int64_t u = stack[--sp];
        seen++;
        for (int64_t e = head[u]; e != -1;
             e = links[e].next) {
            int64_t v = links[e].to;
            if (--indeg[v] == 0) {
                stack[sp++] = v;
            }
        }
    }
    free(head);
    free(indeg);
    free(links);
    free(stack);
    return seen == n;
}

static int feasible(const int64_t *head,
                    const Link *links,
                    const int64_t *topo,
                    int64_t n, int64_t x,
                    int64_t k) {
    const int64_t inf =
        INT64_C(4000000000000000000);
    int64_t *dist =
        malloc(sizeof(int64_t) * (size_t)n);
    for (int64_t i = 0; i < n; i++) {
        dist[i] = inf;
    }
    dist[0] = 0;
    for (int64_t ti = 0; ti < n; ti++) {
        int64_t u = topo[ti];
        if (dist[u] <= k) {
            for (int64_t e = head[u]; e != -1;
                 e = links[e].next) {
                int64_t c = links[e].cost;
                int64_t v = links[e].to;
                if (c >= x &&
                    c <= k - dist[u] &&
                    dist[u] + c < dist[v]) {
                    dist[v] = dist[u] + c;
                }
            }
        }
    }
    int ok = dist[n - 1] <= k;
    free(dist);
    return ok;
}

static int cmp_i64(const void *a,
                   const void *b) {
    int64_t x = *(const int64_t *)a;
    int64_t y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t network_recovery(
    const int64_t *eu, const int64_t *ev,
    const int64_t *ec, int64_t m,
    const char *online, int64_t n,
    int64_t k) {
    if (!valid(eu, ev, ec, m, online, n, k)) {
        return -1;
    }
    int64_t *head =
        malloc(sizeof(int64_t) * (size_t)n);
    int64_t *indeg =
        calloc((size_t)n, sizeof(int64_t));
    Link *links =
        malloc(sizeof(Link) *
               (size_t)(m > 0 ? m : 1));
    int64_t *costs =
        malloc(sizeof(int64_t) *
               (size_t)(m > 0 ? m : 1));
    for (int64_t i = 0; i < n; i++) {
        head[i] = -1;
    }
    int64_t used = 0;
    for (int64_t i = 0; i < m; i++) {
        int64_t u = eu[i], v = ev[i];
        int u_ok = u == 0 || online[u];
        int v_ok = v == n - 1 || online[v];
        if (u_ok && v_ok) {
            links[used].to = v;
            links[used].cost = ec[i];
            links[used].next = head[u];
            head[u] = used;
            indeg[v]++;
            costs[used] = ec[i];
            used++;
        }
    }
    int64_t *stack =
        malloc(sizeof(int64_t) * (size_t)n);
    int64_t *topo =
        malloc(sizeof(int64_t) * (size_t)n);
    int64_t sp = 0, tn = 0;
    for (int64_t i = 0; i < n; i++) {
        if (indeg[i] == 0) {
            stack[sp++] = i;
        }
    }
    while (sp > 0) {
        int64_t u = stack[--sp];
        topo[tn++] = u;
        for (int64_t e = head[u]; e != -1;
             e = links[e].next) {
            int64_t v = links[e].to;
            if (--indeg[v] == 0) {
                stack[sp++] = v;
            }
        }
    }
    qsort(costs, (size_t)used,
          sizeof(int64_t), cmp_i64);
    int64_t uniq = 0;
    for (int64_t i = 0; i < used; i++) {
        if (i == 0 || costs[i] != costs[i - 1]) {
            costs[uniq++] = costs[i];
        }
    }
    int64_t lo = 0, hi = uniq - 1, ans = -1;
    while (lo <= hi) {
        int64_t mid = (lo + hi) / 2;
        if (feasible(head, links, topo, n,
                     costs[mid], k)) {
            ans = costs[mid];
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    free(head);
    free(indeg);
    free(links);
    free(costs);
    free(stack);
    free(topo);
    return ans;
}

static int64_t seed_state = 3620;

static int64_t next_random(void) {
    seed_state =
        (seed_state * 1103515245 + 12345) %
        2147483648;
    return seed_state / 65536;
}

static int64_t next_wide(void) {
    return next_random() * 32768 +
           next_random();
}

int main(void) {
    const int64_t n = 50000, m = 100000;
    char *online = malloc((size_t)n);
    int64_t *eu =
        malloc(sizeof(int64_t) * (size_t)m);
    int64_t *ev =
        malloc(sizeof(int64_t) * (size_t)m);
    int64_t *ec =
        malloc(sizeof(int64_t) * (size_t)m);
    int64_t check = 0;
    for (int q = 0; q < 20; q++) {
        online[0] = 1;
        for (int64_t i = 1; i < 49999; i++) {
            online[i] =
                next_random() % 10 != 0;
        }
        online[n - 1] = 1;
        int64_t used = 0;
        for (int64_t i = 0; i < 49999; i++) {
            eu[used] = i;
            ev[used] = i + 1;
            ec[used] = next_wide() % 1000000000;
            used++;
        }
        while (used < m) {
            int64_t u = next_wide() % 49999;
            int64_t v =
                u + 1 + next_wide() % (49999 - u);
            eu[used] = u;
            ev[used] = v;
            ec[used] = next_wide() % 1000000000;
            used++;
        }
        int64_t ans = network_recovery(
            eu, ev, ec, m, online, n,
            INT64_C(1000000000000));
        check = ((check * 131 + ans) %
                     1000000007 +
                 1000000007) %
                1000000007;
    }
    printf("20 cases: checksum %lld\n",
           (long long)check);
    free(online);
    free(eu);
    free(ev);
    free(ec);
    return 0;
}
