// LeetCode #1383 bench -- C: the ★ arm: the engineers taken from the
// most efficient down; the fastest k so far kept in a min-heap that gives
// up its slowest when a k + 1-th joins.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int speed[N], efficiency[N], order[N];
static int64_t heap[N + 1];

static int by_efficiency(const void *a, const void *b) {
    int x = efficiency[*(const int *)a], y = efficiency[*(const int *)b];
    return (y > x) - (y < x);
}

static int max_performance(int n, int k) {
    for (int i = 0; i < n; i++) order[i] = i;
    qsort(order, n, sizeof(int), by_efficiency);
    int size = 0;
    int64_t total = 0, best = 0;
    for (int o = 0; o < n; o++) {
        int i = order[o];
        // push
        int at = size++;
        heap[at] = speed[i];
        while (at > 0 && heap[(at - 1) / 2] > heap[at]) {
            int64_t t = heap[at];
            heap[at] = heap[(at - 1) / 2];
            heap[(at - 1) / 2] = t;
            at = (at - 1) / 2;
        }
        total += speed[i];
        if (size > k) {
            // pop the least
            total -= heap[0];
            heap[0] = heap[--size];
            at = 0;
            for (;;) {
                int l = 2 * at + 1, r = l + 1, m = at;
                if (l < size && heap[l] < heap[m]) m = l;
                if (r < size && heap[r] < heap[m]) m = r;
                if (m == at) break;
                int64_t t = heap[at];
                heap[at] = heap[m];
                heap[m] = t;
                at = m;
            }
        }
        int64_t p = total * efficiency[i];
        if (p > best) best = p;
    }
    return (int)(best % 1000000007);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t wide_random(int64_t *seed) {
    int64_t a = next_random(seed);
    return a * 32768 + next_random(seed);
}

int main(void) {
    int64_t seed = 1383;
    for (int i = 0; i < N; i++) {
        speed[i] = (int)(1 + next_random(&seed) % 100000);
        efficiency[i] = (int)(1 + wide_random(&seed) % 100000000);
    }
    int64_t check = 0;
    for (int round = 0; round < 40; round++) {
        seed = (seed + check) % 2147483648LL;
        int who = (int)(wide_random(&seed) % N);
        speed[who] = (int)(1 + next_random(&seed) % 100000);
        efficiency[who] = (int)(1 + wide_random(&seed) % 100000000);
        int k = (int)(1 + wide_random(&seed) % N);
        check = (check * 131 + max_performance(N, k)) % 1000000007;
    }
    printf("40 rounds over 10^5 engineers: checksum %lld\n", (long long)check);
    return 0;
}
