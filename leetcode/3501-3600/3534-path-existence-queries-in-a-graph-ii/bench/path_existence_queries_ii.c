// LeetCode #3534 bench -- C: the star
// arm (sort by value, farthest-reach
// binary lifting) on 10 rounds of
// n = 50000 nodes whose values are the
// even numbers 0..99998 in permuted
// order -- nums[i] = ((start + i *
// 49999) % 50000) * 2, with start drawn
// per round from the LCG (seed 3534);
// 49999 is coprime to 50000, so the
// values are a permutation. With
// max_diff = 7 one edge advances at
// most 3 sorted positions, so distant
// queries need up to ~16666 edges and
// the lifting table does real work.
// Each round then draws 50000 query
// endpoint pairs from the same LCG.
// Generation is inside the timed
// region. The checksum folds in every
// answer. Nodes, queries and the
// lifting table live in flat arrays.
#include <stdio.h>
#include <stdlib.h>

#define N 50000
#define QUERIES 50000
#define LEVELS 16

static int nums[N];
static int query_a[QUERIES];
static int query_b[QUERIES];
static int answers[QUERIES];

typedef struct {
    int value;
    int index;
} Pair;

static Pair pairs[N];
static int vals[N];
static int pos[N];
static int comp[N];
static int up[LEVELS][N];

static int pair_cmp(const void *a, const void *b) {
    const Pair *pa = (const Pair *)a;
    const Pair *pb = (const Pair *)b;
    if (pa->value != pb->value)
        return pa->value < pb->value ? -1 : 1;
    if (pa->index != pb->index)
        return pa->index < pb->index ? -1 : 1;
    return 0;
}

static void path_existence_queries_ii(int max_diff) {
    for (int i = 0; i < N; i++) {
        pairs[i].value = nums[i];
        pairs[i].index = i;
    }
    qsort(pairs, N, sizeof(Pair), pair_cmp);
    for (int p = 0; p < N; p++) {
        vals[p] = pairs[p].value;
        pos[pairs[p].index] = p;
    }
    int r = 0;
    for (int p = 0; p < N; p++) {
        if (p == 0)
            comp[p] = 0;
        else if (vals[p] - vals[p - 1] > max_diff)
            comp[p] = comp[p - 1] + 1;
        else
            comp[p] = comp[p - 1];
        if (r < p)
            r = p;
        while (r + 1 < N
               && vals[r + 1] - vals[p] <= max_diff)
            r++;
        up[0][p] = r;
    }
    int levels = 1;
    int power = 2;
    while (power <= N) {
        levels++;
        power *= 2;
    }
    for (int k = 1; k < levels; k++)
        for (int p = 0; p < N; p++)
            up[k][p] = up[k - 1][up[k - 1][p]];
    for (int i = 0; i < QUERIES; i++) {
        int lo = pos[query_a[i]];
        int hi = pos[query_b[i]];
        if (lo > hi) {
            int tmp = lo;
            lo = hi;
            hi = tmp;
        }
        if (lo == hi) {
            answers[i] = 0;
        } else if (comp[lo] != comp[hi]) {
            answers[i] = -1;
        } else {
            int cur = lo;
            int steps = 0;
            for (int kk = 0; kk < levels; kk++) {
                int k = levels - 1 - kk;
                if (up[k][cur] < hi) {
                    cur = up[k][cur];
                    steps += 1 << k;
                }
            }
            answers[i] = steps + 1;
        }
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold_answer(long long check,
                             long long answer) {
    return (check * 131 + answer + 2) % 1000000007;
}

int main(void) {
    long long seed = 3534;
    long long check = 0;
    for (int round = 0; round < 10; round++) {
        long long start = next_random(&seed) % 50000;
        for (int i = 0; i < N; i++)
            nums[i] = (int)(((start + (long long)i * 49999)
                             % 50000) * 2);
        for (int i = 0; i < QUERIES; i++) {
            query_a[i] = (int)(next_random(&seed) % 50000);
            query_b[i] = (int)(next_random(&seed) % 50000);
        }
        path_existence_queries_ii(7);
        for (int i = 0; i < QUERIES; i++)
            check = fold_answer(check, answers[i]);
    }
    printf("10 rounds: checksum %lld\n", check);
    return 0;
}
