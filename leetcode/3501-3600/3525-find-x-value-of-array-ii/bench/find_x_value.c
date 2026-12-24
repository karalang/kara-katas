// LeetCode #3525 bench -- C: the star
// arm (iterative segment tree over
// residues, node = segment product mod k
// plus per-residue prefix counts) on 20
// rounds of n = 50000, k = 5, 20000
// queries (the constraint maximum) with
// values in 1..=1000 from the LCG (seed
// 3525). Per round generation draws the
// array first, then per query index,
// value, start, x; generation is inside
// the timed region. The checksum folds in
// every query answer.
#include <stdio.h>
#include <string.h>

#define N 50000
#define Q 20000
#define SIZE 65536
#define K 5

static long long nums[N];
static long long queries[4 * Q];
static long long prod[2 * SIZE];
static long long cnt[2 * SIZE][5];
static long long ans[Q];

static void merge_nodes(long long lp, long long *lc,
                        long long rp, long long *rc,
                        long long *out_p, long long *out_c) {
    memcpy(out_c, lc, 5 * sizeof(long long));
    for (long long r = 0; r < K; r++)
        out_c[(lp * r) % K] += rc[r];
    *out_p = (lp * rp) % K;
}

static void find_x_value(void) {
    for (int i = 0; i < 2 * SIZE; i++) {
        prod[i] = 1 % K;
        memset(cnt[i], 0, 5 * sizeof(long long));
    }
    for (int i = 0; i < N; i++) {
        long long v = nums[i] % K;
        prod[SIZE + i] = v;
        cnt[SIZE + i][v] = 1;
    }
    for (int node = SIZE - 1; node >= 1; node--)
        merge_nodes(prod[2 * node], cnt[2 * node],
                    prod[2 * node + 1], cnt[2 * node + 1],
                    &prod[node], cnt[node]);
    for (int qi = 0; qi < Q; qi++) {
        long long index = queries[4 * qi];
        long long value = queries[4 * qi + 1];
        long long start = queries[4 * qi + 2];
        long long x = queries[4 * qi + 3];
        int leaf = SIZE + (int)index;
        long long v = value % K;
        prod[leaf] = v;
        memset(cnt[leaf], 0, 5 * sizeof(long long));
        cnt[leaf][v] = 1;
        for (int up = leaf / 2; up >= 1; up /= 2)
            merge_nodes(prod[2 * up], cnt[2 * up],
                        prod[2 * up + 1], cnt[2 * up + 1],
                        &prod[up], cnt[up]);
        long long left_prod = 1 % K, right_prod = 1 % K;
        long long left_cnt[5] = {0}, right_cnt[5] = {0};
        long long tmp_c[5];
        int l = SIZE + (int)start, r = SIZE + N;
        while (l < r) {
            if (l % 2 == 1) {
                merge_nodes(left_prod, left_cnt,
                            prod[l], cnt[l],
                            &left_prod, tmp_c);
                memcpy(left_cnt, tmp_c, sizeof tmp_c);
                l++;
            }
            if (r % 2 == 1) {
                r--;
                merge_nodes(prod[r], cnt[r],
                            right_prod, right_cnt,
                            &right_prod, tmp_c);
                memcpy(right_cnt, tmp_c, sizeof tmp_c);
            }
            l /= 2;
            r /= 2;
        }
        long long p;
        merge_nodes(left_prod, left_cnt,
                    right_prod, right_cnt, &p, tmp_c);
        ans[qi] = tmp_c[x];
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3525;
    long long check = 0;
    for (int round = 0; round < 20; round++) {
        for (int i = 0; i < N; i++)
            nums[i] = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < Q; i++) {
            queries[4 * i] = next_random(&seed) % 50000;
            queries[4 * i + 1] = 1 + next_random(&seed) % 1000;
            queries[4 * i + 2] = next_random(&seed) % 50000;
            queries[4 * i + 3] = next_random(&seed) % 5;
        }
        find_x_value();
        for (int i = 0; i < Q; i++)
            check = (check * 131 + ans[i]) % 1000000007;
    }
    printf("20 rounds: checksum %lld\n", check);
    return 0;
}
