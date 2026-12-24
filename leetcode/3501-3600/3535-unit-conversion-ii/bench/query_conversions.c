// LeetCode #3535 bench -- C: the star arm
// (root potentials plus a modular-inverse
// ratio per query) on 10 trees of 50000
// units with 50000 queries each. Each
// tree is a random recursive tree from
// the LCG (seed 3535): unit i picks a
// parent below i and a factor in
// 1..=10^9 from two draws, then the
// edges are shuffled, then each query
// end is drawn from two LCG draws
// combined modulo 50000. Generation is
// inside the timed region. The checksum
// folds in every query answer, then the
// answer length, per tree. C's adjacency
// is flat arrays with a head/next linked
// list per unit instead of a vector of
// vectors; the shuffled edge arrays and
// the query arrays are built exactly as
// in the other mirrors so the LCG draws
// match.
#include <stdio.h>

#define N 50000
#define M (N - 1)
#define Q 50000

static int src[M];
static int dst[M];
static long long factor[M];
static int qa[Q];
static int qb[Q];
static int head[N];
static int nxt[M];
static int to[M];
static long long weight[M];
static long long pot[N];
static long long ans[Q];
static int stack[N];
static unsigned char seen[N];

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long pow_mod(long long base,
                         long long exp) {
    long long result = 1;
    long long b = base % 1000000007;
    long long e = exp;
    while (e > 0) {
        if (e % 2 == 1)
            result = result * b % 1000000007;
        b = b * b % 1000000007;
        e /= 2;
    }
    return result;
}

static void shuffle_edges(long long *seed) {
    for (int i = M - 1; i > 0; i--) {
        int j = (int)(next_random(seed) % (i + 1));
        int held_src = src[i];
        int held_dst = dst[i];
        long long held_factor = factor[i];
        src[i] = src[j];
        dst[i] = dst[j];
        factor[i] = factor[j];
        src[j] = held_src;
        dst[j] = held_dst;
        factor[j] = held_factor;
    }
}

static void query_conversions(void) {
    for (int i = 0; i < N; i++) {
        head[i] = -1;
        pot[i] = 0;
        seen[i] = 0;
    }
    for (int e = 0; e < M; e++) {
        to[e] = dst[e];
        weight[e] = factor[e];
        nxt[e] = head[src[e]];
        head[src[e]] = e;
    }
    pot[0] = 1;
    seen[0] = 1;
    int top = 0;
    stack[top++] = 0;
    while (top > 0) {
        int unit = stack[--top];
        for (int e = head[unit]; e != -1;
             e = nxt[e]) {
            if (!seen[to[e]]) {
                seen[to[e]] = 1;
                pot[to[e]] = pot[unit] * weight[e]
                             % 1000000007;
                stack[top++] = to[e];
            }
        }
    }
    for (int i = 0; i < Q; i++)
        ans[i] = pot[qb[i]]
                 * pow_mod(pot[qa[i]], 1000000005)
                 % 1000000007;
}

static long long fold_answer(long long check) {
    long long folded = check;
    for (int i = 0; i < Q; i++)
        folded = (folded * 131 + ans[i])
                 % 1000000007;
    return (folded * 131 + Q) % 1000000007;
}

int main(void) {
    long long seed = 3535;
    long long check = 0;
    for (int tree = 0; tree < 10; tree++) {
        for (int unit = 1; unit < N; unit++) {
            int e = unit - 1;
            src[e] =
                (int)(next_random(&seed) % unit);
            dst[e] = unit;
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            factor[e] = 1 + (hi * 32768 + lo)
                                % 1000000000;
        }
        shuffle_edges(&seed);
        for (int i = 0; i < Q; i++) {
            long long hi_a = next_random(&seed);
            long long lo_a = next_random(&seed);
            qa[i] = (int)((hi_a * 32768 + lo_a)
                          % 50000);
            long long hi_b = next_random(&seed);
            long long lo_b = next_random(&seed);
            qb[i] = (int)((hi_b * 32768 + lo_b)
                          % 50000);
        }
        query_conversions();
        check = fold_answer(check);
    }
    printf("10 trees: checksum %lld\n", check);
    return 0;
}
