// LeetCode #2646: Minimize the Total Price of the Trips -- the ★ arm in
// C, benched: each trip's path counted by a depth-first search that
// reports whether it reached the end, the cheapest cost of every subtree
// with its root at full price or halved (the neighbours in compressed
// adjacency arrays), and the same workload as price.kara.

#include <stdint.h>
#include <stdio.h>

#define N 5000

static int64_t seed = 2646;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int edge_a[N], edge_b[N], start[N + 1], nbr[2 * N], fill[N];
static int64_t price[N], count[N], cost[N];
static int trip_a[100], trip_b[100];

static int walk(int v, int parent, int end) {
    if (v == end) {
        count[v]++;
        return 1;
    }
    for (int k = start[v]; k < start[v + 1]; k++) {
        int u = nbr[k];
        if (u != parent && walk(u, v, end)) {
            count[v]++;
            return 1;
        }
    }
    return 0;
}

static void cheapest(int v, int parent, int64_t *full, int64_t *half) {
    *full = cost[v];
    *half = cost[v] / 2;
    for (int k = start[v]; k < start[v + 1]; k++) {
        int u = nbr[k];
        if (u != parent) {
            int64_t f, h;
            cheapest(u, v, &f, &h);
            *full += f < h ? f : h;
            *half += f;
        }
    }
}

static int64_t minimum_total_price(void) {
    for (int v = 0; v <= N; v++) start[v] = 0;
    for (int k = 0; k < N - 1; k++) {
        start[edge_a[k] + 1]++;
        start[edge_b[k] + 1]++;
    }
    for (int v = 0; v < N; v++) start[v + 1] += start[v];
    for (int v = 0; v < N; v++) fill[v] = start[v];
    for (int k = 0; k < N - 1; k++) {
        nbr[fill[edge_a[k]]++] = edge_b[k];
        nbr[fill[edge_b[k]]++] = edge_a[k];
    }
    for (int v = 0; v < N; v++) count[v] = 0;
    for (int t = 0; t < 100; t++) walk(trip_a[t], -1, trip_b[t]);
    for (int v = 0; v < N; v++) cost[v] = count[v] * price[v];
    int64_t full, half;
    cheapest(0, -1, &full, &half);
    return full < half ? full : half;
}

int main(void) {
    for (int v = 1; v < N; v++) {
        int64_t hi = next_random();
        edge_a[v - 1] = (int)((hi * 32768 + next_random()) % v);
        edge_b[v - 1] = v;
    }
    for (int v = 0; v < N; v++) price[v] = 2 * (next_random() % 500 + 1);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int k = 0; k < 10; k++) {
            int64_t v = next_random() % N;
            price[v] = 2 * (next_random() % 500 + 1);
        }
        for (int t = 0; t < 100; t++) {
            trip_a[t] = (int)(next_random() % N);
            trip_b[t] = (int)(next_random() % N);
        }
        check = (check * 1009 + minimum_total_price() + pass) % 1000000007;
    }
    printf("200 passes over a tree of 5000 nodes: checksum %lld\n", (long long)check);
    return 0;
}
