// LeetCode #1889: Minimum Space Wasted From Packaging -- the bench in C: the
// same ★ algorithm and workload as min_wasted_space.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100000
#define M 1000
#define K 100
#define CASES 10

static int64_t packs[CASES][N];
static int64_t boxes[CASES][M][K];

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

// the first place in sorted `p` holding a value above `v`
static int64_t partition_point(const int64_t *p, int64_t n, int64_t v) {
    int64_t lo = 0, hi = n;
    while (lo < hi) {
        int64_t mid = lo + (hi - lo) / 2;
        if (p[mid] <= v) lo = mid + 1; else hi = mid;
    }
    return lo;
}

static int64_t min_wasted_space(const int64_t *packages, int64_t n, int64_t bx[M][K], int64_t m, int64_t k) {
    int64_t *p = malloc(sizeof(int64_t) * n);
    memcpy(p, packages, sizeof(int64_t) * n);
    qsort(p, n, sizeof(int64_t), cmp_i64);
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) total += p[i];
    int64_t largest = p[n - 1];
    int64_t best = -1;
    int64_t *b = malloc(sizeof(int64_t) * k);
    for (int64_t s = 0; s < m; s++) {
        memcpy(b, bx[s], sizeof(int64_t) * k);
        qsort(b, k, sizeof(int64_t), cmp_i64);
        if (b[k - 1] < largest) continue;
        int64_t space = 0, packed = 0;
        for (int64_t j = 0; j < k; j++) {
            int64_t upto = partition_point(p, n, b[j]);
            space += b[j] * (upto - packed);
            packed = upto;
        }
        if (best < 0 || space < best) best = space;
    }
    free(b);
    free(p);
    return best < 0 ? -1 : (best - total) % 1000000007;
}

static int64_t seed = 1889;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < N; i++) packs[c][i] = 1 + next_random() % 100000;
        for (int s = 0; s < M; s++)
            for (int j = 0; j < K; j++) boxes[c][s][j] = 1 + next_random() % 100000;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 100; call++) {
        int64_t c = (check * 7 + call) % CASES;
        check = (check * 31 + min_wasted_space(packs[c], N, boxes[c], M, K) + 1) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}
