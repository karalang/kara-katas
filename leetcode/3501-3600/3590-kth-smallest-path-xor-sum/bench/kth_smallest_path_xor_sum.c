/*
 * Bench for LeetCode #3590: the star arm on
 * 10 cases of n = q = 20000, generated in
 * the loop. For case c and node i >= 1,
 * par[i] = ((i * 2654435761 + c * 40503) /
 * 65536) % i -- a hash-shaped tree about 13
 * deep on average, so the small-to-large
 * merging moves sets through many levels --
 * vals[i] = (i * 37 + c * 101) % 100001, and
 * query i is [u, k] with u = (i * 104729 +
 * c * 7919) % 20000 and k = 1 + (i * 31 + c)
 * % 8. Generation is inside the timed region
 * for every implementation. The sink folds
 * every answer as check = (check * 131 +
 * (got + 1) % 1000000007) % 1000000007 and
 * prints "10 cases: checksum N".
 *
 * A subtree's distinct set is a sorted
 * unique int array. The largest child's
 * array is taken over as the base and each
 * smaller child's array is merged into it
 * with a two-pointer merge into a fresh
 * buffer (the node's own path XOR merges in
 * as a singleton), where the other mirrors
 * insert element by element into a tree or
 * hash set. Children and queries-per-node
 * are flat CSR arrays over the generated
 * par/vals/query arrays, so the C time is
 * not like-for-like with the list-of-lists
 * arms.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

typedef struct {
    int *a;
    int n;
} Set;

static Set merge_sets(Set x, Set y) {
    Set out;
    out.a = malloc(sizeof(int) * (x.n + y.n + 1));
    out.n = 0;
    int i = 0, j = 0;
    while (i < x.n && j < y.n) {
        if (x.a[i] < y.a[j]) {
            out.a[out.n++] = x.a[i++];
        } else if (y.a[j] < x.a[i]) {
            out.a[out.n++] = y.a[j++];
        } else {
            out.a[out.n++] = x.a[i];
            i++;
            j++;
        }
    }
    while (i < x.n) out.a[out.n++] = x.a[i++];
    while (j < y.n) out.a[out.n++] = y.a[j++];
    return out;
}

#define N 20000
#define Q 20000

static void run_case(const i64 *par,
                     const i64 *vals,
                     const i64 *qu,
                     const i64 *qk,
                     i64 *ans) {
    /* children CSR */
    int *child_off = calloc(N + 1, sizeof(int));
    for (int i = 1; i < N; i++) {
        child_off[par[i] + 1]++;
    }
    for (int i = 0; i < N; i++) {
        child_off[i + 1] += child_off[i];
    }
    int *children = malloc(sizeof(int) * N);
    int *fill = malloc(sizeof(int) * N);
    memcpy(fill, child_off, sizeof(int) * N);
    for (int i = 1; i < N; i++) {
        children[fill[par[i]]++] = i;
    }
    /* queries-per-node CSR */
    int *q_off = calloc(N + 1, sizeof(int));
    for (int i = 0; i < Q; i++) {
        q_off[qu[i] + 1]++;
        ans[i] = -1;
    }
    for (int i = 0; i < N; i++) {
        q_off[i + 1] += q_off[i];
    }
    int *q_idx = malloc(sizeof(int) * Q);
    memcpy(fill, q_off, sizeof(int) * N);
    for (int i = 0; i < Q; i++) {
        q_idx[fill[qu[i]]++] = i;
    }
    /* preorder with path XORs */
    int *pref = malloc(sizeof(int) * N);
    int *order = malloc(sizeof(int) * N);
    int *stack = malloc(sizeof(int) * N);
    int order_n = 0, stack_n = 0;
    pref[0] = (int)vals[0];
    stack[stack_n++] = 0;
    while (stack_n > 0) {
        int u = stack[--stack_n];
        order[order_n++] = u;
        for (int ci = child_off[u];
             ci < child_off[u + 1]; ci++) {
            int child = children[ci];
            pref[child] = pref[u] ^ (int)vals[child];
            stack[stack_n++] = child;
        }
    }
    Set *sets = calloc(N, sizeof(Set));
    for (int oi = order_n - 1; oi >= 0; oi--) {
        int u = order[oi];
        int big = -1, big_size = -1;
        for (int ci = child_off[u];
             ci < child_off[u + 1]; ci++) {
            int child = children[ci];
            if (sets[child].n > big_size) {
                big_size = sets[child].n;
                big = child;
            }
        }
        Set base = {NULL, 0};
        if (big >= 0) {
            base = sets[big];
            sets[big].a = NULL;
            sets[big].n = 0;
        }
        int own = pref[u];
        Set singleton = {&own, 1};
        Set merged = merge_sets(base, singleton);
        free(base.a);
        base = merged;
        for (int ci = child_off[u];
             ci < child_off[u + 1]; ci++) {
            int child = children[ci];
            if (child != big) {
                merged = merge_sets(base,
                                    sets[child]);
                free(base.a);
                free(sets[child].a);
                sets[child].a = NULL;
                sets[child].n = 0;
                base = merged;
            }
        }
        sets[u] = base;
        for (int qi = q_off[u];
             qi < q_off[u + 1]; qi++) {
            int idx = q_idx[qi];
            if (qk[idx] >= 1 && qk[idx] <= base.n) {
                ans[idx] = base.a[qk[idx] - 1];
            }
        }
    }
    free(sets[0].a);
    free(sets);
    free(child_off);
    free(children);
    free(q_off);
    free(q_idx);
    free(fill);
    free(pref);
    free(order);
    free(stack);
}

int main(void) {
    i64 *par = malloc(sizeof(i64) * N);
    i64 *vals = malloc(sizeof(i64) * N);
    i64 *qu = malloc(sizeof(i64) * Q);
    i64 *qk = malloc(sizeof(i64) * Q);
    i64 *ans = malloc(sizeof(i64) * Q);
    i64 check = 0;
    for (i64 c = 0; c < 10; c++) {
        par[0] = -1;
        vals[0] = (c * 101) % 100001;
        for (i64 i = 1; i < N; i++) {
            par[i] = ((i * 2654435761LL
                       + c * 40503) / 65536) % i;
            vals[i] = (i * 37 + c * 101) % 100001;
        }
        for (i64 i = 0; i < Q; i++) {
            qu[i] = (i * 104729 + c * 7919) % 20000;
            qk[i] = 1 + (i * 31 + c) % 8;
        }
        run_case(par, vals, qu, qk, ans);
        for (int i = 0; i < Q; i++) {
            check = (check * 131
                     + (ans[i] + 1) % 1000000007)
                    % 1000000007;
        }
    }
    printf("10 cases: checksum %lld\n", check);
    free(par);
    free(vals);
    free(qu);
    free(qk);
    free(ans);
    return 0;
}
