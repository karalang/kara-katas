/* Bench for LeetCode #3715: the star arm
 * on 50 cases generated in the loop, each
 * a 3000-node random recursive tree
 * (parent of i drawn from 0..i, edge
 * direction drawn) with values from a
 * 20-value pool, from the LCG seeded
 * 3715 (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536), continuing across cases. Each
 * case sieves smallest prime factors,
 * reduces values to squarefree kernels
 * and runs the iterative DFS path map
 * (a small open-addressing hash table);
 * generation is inside the timed region
 * for every implementation. The sink
 * folds each answer with fold(check,
 * ans) = (check * 131 + ans) %
 * 1000000007 and prints "50 cases:
 * checksum N". */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 3000
#define HT_SIZE 1024

typedef struct {
    long long key;
    long long val;
    int used;
} Slot;

static long long *map_slot(Slot *ht,
                           long long key) {
    unsigned long long h =
        (unsigned long long)key * 2654435761ULL;
    int idx = (int)(h & (HT_SIZE - 1));
    while (ht[idx].used && ht[idx].key != key)
        idx = (idx + 1) & (HT_SIZE - 1);
    if (!ht[idx].used) {
        ht[idx].used = 1;
        ht[idx].key = key;
        ht[idx].val = 0;
    }
    return &ht[idx].val;
}

static long long sum_of_ancestors(
        long long edges[][2],
        long long *nums) {
    long long maxv = 1;
    for (int i = 0; i < N; i++)
        if (nums[i] > maxv) maxv = nums[i];
    long long *spf =
        calloc((size_t)(maxv + 1),
               sizeof(long long));
    if (maxv >= 1) spf[1] = 1;
    for (long long i = 2; i <= maxv; i++) {
        if (spf[i] == 0) {
            spf[i] = i;
            for (long long j = i * i;
                 j <= maxv; j += i)
                if (spf[j] == 0) spf[j] = i;
        }
    }
    long long kernels[N];
    for (int i = 0; i < N; i++) {
        long long rest = nums[i];
        long long kernel = 1;
        while (rest > 1) {
            long long p = spf[rest];
            if (kernel % p == 0)
                kernel /= p;
            else
                kernel *= p;
            rest /= p;
        }
        kernels[i] = kernel;
    }
    free(spf);
    int deg[N];
    memset(deg, 0, sizeof(deg));
    for (int i = 0; i < N - 1; i++) {
        deg[edges[i][0]]++;
        deg[edges[i][1]]++;
    }
    long long *adj[N];
    int fill[N];
    for (int i = 0; i < N; i++) {
        adj[i] = malloc(sizeof(long long)
                        * (size_t)(deg[i] > 0
                                       ? deg[i]
                                       : 1));
        fill[i] = 0;
    }
    for (int i = 0; i < N - 1; i++) {
        long long u = edges[i][0];
        long long v = edges[i][1];
        adj[u][fill[u]++] = v;
        adj[v][fill[v]++] = u;
    }
    Slot *ht = calloc(HT_SIZE, sizeof(Slot));
    long long stack[2 * N][3];
    int sp = 0;
    stack[sp][0] = 0;
    stack[sp][1] = -1;
    stack[sp][2] = 0;
    sp++;
    long long ans = 0;
    while (sp > 0) {
        sp--;
        long long node = stack[sp][0];
        long long parent = stack[sp][1];
        long long stage = stack[sp][2];
        long long k = kernels[node];
        if (stage == 1) {
            *map_slot(ht, k) -= 1;
        } else {
            ans += *map_slot(ht, k);
            *map_slot(ht, k) += 1;
            stack[sp][0] = node;
            stack[sp][1] = parent;
            stack[sp][2] = 1;
            sp++;
            for (int t = 0; t < deg[node];
                 t++) {
                long long v = adj[node][t];
                if (v != parent) {
                    stack[sp][0] = v;
                    stack[sp][1] = node;
                    stack[sp][2] = 0;
                    sp++;
                }
            }
        }
    }
    free(ht);
    for (int i = 0; i < N; i++) free(adj[i]);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long pool[] = {1, 2, 3, 4, 6, 8, 9,
        12, 16, 18, 25, 27, 32, 36, 49, 50,
        72, 98, 100, 192};
    long long seed = 3715;
    long long check = 0;
    static long long edges[N - 1][2];
    long long nums[N];
    for (int c = 0; c < 50; c++) {
        for (int i = 1; i < N; i++) {
            long long parent =
                next_random(&seed) % i;
            if (next_random(&seed) % 2 == 0) {
                edges[i - 1][0] = parent;
                edges[i - 1][1] = i;
            } else {
                edges[i - 1][0] = i;
                edges[i - 1][1] = parent;
            }
        }
        for (int t = 0; t < N; t++)
            nums[t] = pool[next_random(&seed)
                           % 20];
        check = (check * 131
                 + sum_of_ancestors(edges,
                                    nums))
                % 1000000007LL;
    }
    printf("50 cases: checksum %lld\n", check);
    return 0;
}
