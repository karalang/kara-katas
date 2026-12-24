/* LeetCode #2479 bench -- C: the star arm (subtree sums
   plus a binary trie of finished, disjoint subtrees,
   queried before descending and inserted after) on 24
   random cases from the LCG: 500..1999 nodes each, node
   i > 0 hung on a uniform earlier parent, values
   1 + (hi % 30000) * 32768 + lo from two LCG draws, so
   up to about 10^9 as in the constraints. The arrays live
   in fixed buffers where the others allocate a vector per
   case; adjacency is CSR (degree counts, offsets, flat
   neighbours) and the trie is two flat child arrays. */
#include <stdio.h>

#define MAXN 1999
#define MAXTRIE (1 + MAXN * 48)

static long long ea[MAXN], eb[MAXN], values[MAXN];
static long long degree_[MAXN], offset_[MAXN + 1], cursor_[MAXN];
static long long neighbours[2 * MAXN];
static long long parent_[MAXN], order_[MAXN], sums[MAXN];
static long long stack_[MAXN];
static long long nodes_[2 * MAXN], parents_[2 * MAXN], states_[2 * MAXN];
static long long next0[MAXTRIE], next1[MAXTRIE];

static void trie_insert(long long *trie_len, long long x) {
    long long node = 0;
    for (long long bit = 47; bit >= 0; bit--) {
        if (((x >> bit) & 1) == 0) {
            if (next0[node] < 0) {
                next0[node] = *trie_len;
                next0[*trie_len] = -1;
                next1[*trie_len] = -1;
                (*trie_len)++;
            }
            node = next0[node];
        } else {
            if (next1[node] < 0) {
                next1[node] = *trie_len;
                next0[*trie_len] = -1;
                next1[*trie_len] = -1;
                (*trie_len)++;
            }
            node = next1[node];
        }
    }
}

static long long trie_query(long long x) {
    long long node = 0;
    long long best = 0;
    for (long long bit = 47; bit >= 0; bit--) {
        if (((x >> bit) & 1) == 0) {
            if (next1[node] >= 0) {
                best |= 1LL << bit;
                node = next1[node];
            } else {
                node = next0[node];
            }
        } else {
            if (next0[node] >= 0) {
                best |= 1LL << bit;
                node = next0[node];
            } else {
                node = next1[node];
            }
        }
    }
    return best;
}

static long long max_xor(long long n) {
    if (n < 2) return 0;
    for (long long i = 0; i < n; i++) degree_[i] = 0;
    for (long long e = 0; e + 1 < n; e++) {
        degree_[ea[e]]++;
        degree_[eb[e]]++;
    }
    offset_[0] = 0;
    for (long long i = 0; i < n; i++) {
        offset_[i + 1] = offset_[i] + degree_[i];
        cursor_[i] = offset_[i];
    }
    for (long long e = 0; e + 1 < n; e++) {
        neighbours[cursor_[ea[e]]++] = eb[e];
        neighbours[cursor_[eb[e]]++] = ea[e];
    }
    for (long long i = 0; i < n; i++) {
        parent_[i] = -1;
        sums[i] = values[i];
    }
    long long order_len = 0, sp = 0;
    parent_[0] = 0;
    stack_[sp++] = 0;
    while (sp > 0) {
        long long node = stack_[--sp];
        order_[order_len++] = node;
        for (long long k = offset_[node]; k < offset_[node + 1]; k++) {
            long long child = neighbours[k];
            if (parent_[child] < 0) {
                parent_[child] = node;
                stack_[sp++] = child;
            }
        }
    }
    for (long long i = order_len - 1; i >= 0; i--) {
        long long node = order_[i];
        if (node != 0) sums[parent_[node]] += sums[node];
    }
    long long trie_len = 1;
    next0[0] = -1;
    next1[0] = -1;
    long long inserted = 0, best = 0, top = 0;
    nodes_[top] = 0;
    parents_[top] = -1;
    states_[top] = 0;
    top++;
    while (top > 0) {
        top--;
        long long node = nodes_[top];
        long long par = parents_[top];
        long long state = states_[top];
        if (state == 1) {
            trie_insert(&trie_len, sums[node]);
            inserted++;
        } else {
            if (inserted > 0) {
                long long got = trie_query(sums[node]);
                if (got > best) best = got;
            }
            nodes_[top] = node;
            parents_[top] = par;
            states_[top] = 1;
            top++;
            for (long long k = offset_[node]; k < offset_[node + 1]; k++) {
                long long child = neighbours[k];
                if (child != par) {
                    nodes_[top] = child;
                    parents_[top] = node;
                    states_[top] = 0;
                    top++;
                }
            }
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2479;
    long long check = 0;
    for (int c = 0; c < 24; c++) {
        long long n = 500 + next_random(&seed) % 1500;
        for (long long i = 1; i < n; i++) {
            ea[i - 1] = next_random(&seed) % i;
            eb[i - 1] = i;
        }
        for (long long i = 0; i < n; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            values[i] = 1 + (hi % 30000) * 32768 + lo;
        }
        long long got = max_xor(n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("24 random cases: checksum %lld\n", check);
    return 0;
}
