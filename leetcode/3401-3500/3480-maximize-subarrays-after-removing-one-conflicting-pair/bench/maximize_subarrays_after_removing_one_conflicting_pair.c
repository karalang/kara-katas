// LeetCode #3480 bench -- C: the star arm (bucket
// normalised pairs by smaller end, sweep the left end
// right to left maintaining the smallest and second-
// smallest larger ends, base count plus the largest
// per-pair removal credit) on 50 random instances of
// n = 30000 with m = 60000 = 2n pairs from the LCG
// (each pair two distinct values in 1..n: a drawn
// first, then b in 1..n-1 shifted past a). Pairs and
// buckets live in flat static arrays where the other
// mirrors allocate a vector per pair and per bucket.
// The checksum folds in each answer.
#include <stdio.h>
#include <string.h>

#define N 30000
#define M 60000

static long long pair_a[M];
static long long pair_b[M];
static long long bucket_head[N + 2];
static long long bucket_next[M];
static long long credit[M];

static long long max_subarrays(void) {
    for (int i = 0; i < N + 2; i++) bucket_head[i] = -1;
    for (int id = 0; id < M; id++) {
        long long x = pair_a[id], y = pair_b[id];
        long long lo = x < y ? x : y;
        bucket_next[id] = bucket_head[lo];
        bucket_head[lo] = id;
        credit[id] = 0;
    }
    long long b1 = N + 1, b2 = N + 1, id1 = -1, base = 0;
    for (long long l = N; l >= 1; l--) {
        for (long long id = bucket_head[l]; id >= 0; id = bucket_next[id]) {
            long long x = pair_a[id], y = pair_b[id];
            long long b = x > y ? x : y;
            if (b < b1) {
                b2 = b1;
                b1 = b;
                id1 = id;
            } else if (b < b2) {
                b2 = b;
            }
        }
        long long cap1 = b1 < N + 1 ? b1 : N + 1;
        base += cap1 - l;
        if (id1 >= 0) {
            long long cap2 = b2 < N + 1 ? b2 : N + 1;
            credit[id1] += cap2 - cap1;
        }
    }
    long long best = 0;
    for (int id = 0; id < M; id++)
        if (credit[id] > best) best = credit[id];
    return base + best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3480;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < M; i++) {
            long long a = 1 + next_random(&seed) % N;
            long long b = 1 + next_random(&seed) % (N - 1);
            if (b >= a) b += 1;
            pair_a[i] = a;
            pair_b[i] = b;
        }
        check = (check * 131 + max_subarrays()) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
