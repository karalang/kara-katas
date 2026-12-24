// LeetCode #2297 bench -- C: the star arm (monotonic stacks build
// the at-most-two-edges-per-index jump graph, then Dijkstra with a
// binary heap) on 500 random cases from the LCG: n = 2000, values
// and costs in 0..999, interleaved draws. Fixed stack arrays where
// the others allocate per case.
#include <stdio.h>

#define N 2000

static long long min_cost(const long long *nums, const long long *costs, long long n) {
    static long long next_ge[N], next_lt[N], dist[N];
    static long long ge_stack[N], lt_stack[N];
    static long long heap_d[2 * N + 1], heap_u[2 * N + 1];
    if (n <= 1) return 0;
    long long ge_top = 0, lt_top = 0;
    for (long long i = n - 1; i >= 0; i--) {
        while (ge_top > 0 && nums[ge_stack[ge_top - 1]] < nums[i]) ge_top--;
        next_ge[i] = ge_top > 0 ? ge_stack[ge_top - 1] : -1;
        ge_stack[ge_top++] = i;
        while (lt_top > 0 && nums[lt_stack[lt_top - 1]] >= nums[i]) lt_top--;
        next_lt[i] = lt_top > 0 ? lt_stack[lt_top - 1] : -1;
        lt_stack[lt_top++] = i;
    }
    for (long long i = 0; i < n; i++) dist[i] = 100000000000000LL;
    dist[0] = 0;
    long long heap_len = 0;
    heap_d[heap_len] = 0;
    heap_u[heap_len] = 0;
    heap_len++;
    while (heap_len > 0) {
        long long d = heap_d[0], u = heap_u[0];
        heap_len--;
        if (heap_len > 0) {
            heap_d[0] = heap_d[heap_len];
            heap_u[0] = heap_u[heap_len];
            long long p = 0;
            for (;;) {
                long long l = 2 * p + 1, r = l + 1, m = p;
                if (l < heap_len && heap_d[l] < heap_d[m]) m = l;
                if (r < heap_len && heap_d[r] < heap_d[m]) m = r;
                if (m == p) break;
                long long td = heap_d[p]; heap_d[p] = heap_d[m]; heap_d[m] = td;
                long long tu = heap_u[p]; heap_u[p] = heap_u[m]; heap_u[m] = tu;
                p = m;
            }
        }
        if (d != dist[u]) continue;
        if (u == n - 1) return d;
        long long targets[2] = {next_ge[u], next_lt[u]};
        for (int t = 0; t < 2; t++) {
            long long v = targets[t];
            if (v >= 0) {
                long long nd = d + costs[v];
                if (nd < dist[v]) {
                    dist[v] = nd;
                    long long p = heap_len++;
                    heap_d[p] = nd;
                    heap_u[p] = v;
                    while (p > 0) {
                        long long parent = (p - 1) / 2;
                        if (heap_d[parent] <= heap_d[p]) break;
                        long long td = heap_d[p]; heap_d[p] = heap_d[parent]; heap_d[parent] = td;
                        long long tu = heap_u[p]; heap_u[p] = heap_u[parent]; heap_u[parent] = tu;
                        p = parent;
                    }
                }
            }
        }
    }
    return dist[n - 1];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long nums[N], costs[N];
    long long seed = 2297;
    long long check = 0;
    for (int c = 0; c < 500; c++) {
        for (int i = 0; i < N; i++) {
            nums[i] = next_random(&seed) % 1000;
            costs[i] = next_random(&seed) % 1000;
        }
        long long got = min_cost(nums, costs, N);
        check = (check * 131 + got) % 1000000007;
    }
    printf("500 random cases: checksum %lld\n", check);
    return 0;
}
