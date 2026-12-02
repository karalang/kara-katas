// LeetCode #1976 bench: ten road maps of 200 intersections and 4000 roads
// of times from 1 to 3 drawn once; then 2000 calls of the ★ arm, each on
// the map the checksum so far picks.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define N 200
#define ROADS 4000

typedef struct { int64_t d; int u; } Item;

static void heap_push(Item *h, int *len, Item x) {
    int i = (*len)++;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (h[p].d < x.d || (h[p].d == x.d && h[p].u <= x.u)) break;
        h[i] = h[p];
        i = p;
    }
    h[i] = x;
}

static Item heap_pop(Item *h, int *len) {
    Item top = h[0], x = h[--*len];
    int i = 0;
    for (;;) {
        int c = 2 * i + 1;
        if (c >= *len) break;
        if (c + 1 < *len && (h[c + 1].d < h[c].d || (h[c + 1].d == h[c].d && h[c + 1].u < h[c].u))) c++;
        if (x.d < h[c].d || (x.d == h[c].d && x.u <= h[c].u)) break;
        h[i] = h[c];
        i = c;
    }
    h[i] = x;
    return top;
}

// Dijkstra from 0 over a smallest-first heap of (time, node); each node's
// ways are the sum of the ways of the nodes it is reached from at its
// shortest time, settled before it, as a road has a positive time
static int64_t count_paths(int n, int64_t (*roads)[3], int m) {
    int *deg = calloc(n + 1, sizeof(int));
    for (int i = 0; i < m; i++) { deg[roads[i][0] + 1]++; deg[roads[i][1] + 1]++; }
    for (int i = 0; i < n; i++) deg[i + 1] += deg[i];
    int *to = malloc(2 * m * sizeof(int));
    int64_t *tt = malloc(2 * m * sizeof(int64_t));
    int *fill = malloc(n * sizeof(int));
    memcpy(fill, deg, n * sizeof(int));
    for (int i = 0; i < m; i++) {
        int a = roads[i][0], b = roads[i][1];
        to[fill[a]] = b; tt[fill[a]++] = roads[i][2];
        to[fill[b]] = a; tt[fill[b]++] = roads[i][2];
    }
    int64_t *dist = malloc(n * sizeof(int64_t));
    int64_t *ways = calloc(n, sizeof(int64_t));
    for (int i = 0; i < n; i++) dist[i] = INT64_MAX;
    dist[0] = 0;
    ways[0] = 1;
    Item *heap = malloc((2 * m + 1) * sizeof(Item));
    int len = 0;
    heap_push(heap, &len, (Item){0, 0});
    while (len > 0) {
        Item it = heap_pop(heap, &len);
        int64_t d = it.d;
        int u = it.u;
        if (d > dist[u]) continue;
        for (int k = deg[u]; k < deg[u + 1]; k++) {
            int v = to[k];
            int64_t reach = d + tt[k];
            if (reach < dist[v]) {
                dist[v] = reach;
                ways[v] = ways[u];
                heap_push(heap, &len, (Item){reach, v});
            } else if (reach == dist[v]) {
                ways[v] = (ways[v] + ways[u]) % MOD;
            }
        }
    }
    int64_t answer = ways[n - 1];
    free(deg); free(to); free(tt); free(fill); free(dist); free(ways); free(heap);
    return answer;
}

static int64_t seed = 1976;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

// a connected road map: each node from 1 up joined to a random one before
// it, then `extra` more roads between pairs not yet joined
static void random_roads(int64_t (*roads)[3], int n, int extra, int most) {
    bool *seen = calloc(n * n, sizeof(bool));
    int m = 0;
    for (int v = 1; v < n; v++) {
        int64_t u = next_random() % v;
        seen[u * n + v] = true;
        roads[m][0] = v; roads[m][1] = u; roads[m][2] = 1 + next_random() % most;
        m++;
    }
    int left = extra;
    while (left > 0) {
        int64_t a = next_random() % n;
        int64_t b = next_random() % n;
        int64_t key = (a < b ? a : b) * n + (a < b ? b : a);
        if (a != b && !seen[key]) {
            seen[key] = true;
            roads[m][0] = a; roads[m][1] = b; roads[m][2] = 1 + next_random() % most;
            m++;
            left--;
        }
    }
    free(seen);
}

int main(void) {
    static int64_t maps[10][ROADS][3];
    for (int k = 0; k < 10; k++) random_roads(maps[k], N, ROADS - (N - 1), 3);
    int64_t check = 0;
    for (int i = 0; i < 2000; i++) {
        check = (check * 31 + count_paths(N, maps[check % 10], ROADS)) % MOD;
    }
    printf("2000 calls: checksum %lld\n", (long long)check);
    return 0;
}
