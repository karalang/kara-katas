/* LeetCode #2473 bench -- C: the star arm (one
   multi-source Dijkstra seeded at every city's apple
   price, roads priced (k + 1) times their cost) on 300
   random cases from the LCG at the constraint limits:
   1000 cities, 2000 road attempts (self-loops skipped,
   repeats allowed), road costs and apple prices
   1..32768 (the LCG output range, shifted by one),
   k 1..100. The arrays live in fixed buffers where the
   others allocate a vector per case, and the heap is
   written out by hand. */
#include <stdio.h>

#define MAXN 1000
#define MAXE 4000
#define MAXH 65536

static long long head_[MAXN];
static long long to_[MAXE];
static long long cost_[MAXE];
static long long next_[MAXE];
static long long heap_d[MAXH];
static long long heap_u[MAXH];

static void heap_push(long long *size, long long d, long long u) {
    long long i = (*size)++;
    heap_d[i] = d;
    heap_u[i] = u;
    while (i > 0) {
        long long p = (i - 1) / 2;
        if (heap_d[p] < heap_d[i] ||
            (heap_d[p] == heap_d[i] && heap_u[p] <= heap_u[i])) break;
        long long td = heap_d[p]; heap_d[p] = heap_d[i]; heap_d[i] = td;
        long long tu = heap_u[p]; heap_u[p] = heap_u[i]; heap_u[i] = tu;
        i = p;
    }
}

static void heap_pop(long long *size, long long *d, long long *u) {
    *d = heap_d[0];
    *u = heap_u[0];
    (*size)--;
    heap_d[0] = heap_d[*size];
    heap_u[0] = heap_u[*size];
    long long i = 0;
    for (;;) {
        long long l = 2 * i + 1, r = 2 * i + 2, m = i;
        if (l < *size && (heap_d[l] < heap_d[m] ||
            (heap_d[l] == heap_d[m] && heap_u[l] < heap_u[m]))) m = l;
        if (r < *size && (heap_d[r] < heap_d[m] ||
            (heap_d[r] == heap_d[m] && heap_u[r] < heap_u[m]))) m = r;
        if (m == i) break;
        long long td = heap_d[m]; heap_d[m] = heap_d[i]; heap_d[i] = td;
        long long tu = heap_u[m]; heap_u[m] = heap_u[i]; heap_u[i] = tu;
        i = m;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2473;
    long long check = 0;
    static long long roads[2000][3];
    static long long answer[MAXN];
    for (int c = 0; c < 300; c++) {
        long long n = 1000;
        long long m = 0;
        for (int i = 0; i < 2000; i++) {
            long long a = 1 + next_random(&seed) % n;
            long long b = 1 + next_random(&seed) % n;
            long long w = 1 + next_random(&seed);
            if (a != b) {
                roads[m][0] = a;
                roads[m][1] = b;
                roads[m][2] = w;
                m++;
            }
        }
        for (long long i = 0; i < n; i++) {
            answer[i] = 1 + next_random(&seed);
        }
        long long k = 1 + next_random(&seed) % 100;
        for (long long i = 0; i < n; i++) head_[i] = -1;
        long long e = 0;
        for (long long i = 0; i < m; i++) {
            long long a = roads[i][0] - 1, b = roads[i][1] - 1, w = roads[i][2];
            to_[e] = b; cost_[e] = w; next_[e] = head_[a]; head_[a] = e++;
            to_[e] = a; cost_[e] = w; next_[e] = head_[b]; head_[b] = e++;
        }
        long long size = 0;
        for (long long i = 0; i < n; i++) heap_push(&size, answer[i], i);
        while (size > 0) {
            long long d, u;
            heap_pop(&size, &d, &u);
            if (d == answer[u]) {
                for (long long ei = head_[u]; ei >= 0; ei = next_[ei]) {
                    long long nd = d + (k + 1) * cost_[ei];
                    if (nd < answer[to_[ei]]) {
                        answer[to_[ei]] = nd;
                        heap_push(&size, nd, to_[ei]);
                    }
                }
            }
        }
        for (long long i = 0; i < n; i++) {
            check = (check * 131 + answer[i]) % 1000000007;
        }
    }
    printf("300 random cases: checksum %lld\n", check);
    return 0;
}
