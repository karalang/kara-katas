// LeetCode #3093 bench -- the ★ arm's mirror: a trie of the container
// words read back to front, each node holding its best word.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { long long next[26]; } Node;

static long long *string_indices(char **container, long n, char **queries, long q) {
    long cap = 1024, used = 1;
    Node *nodes = malloc(sizeof(Node) * cap);
    long long *best = malloc(sizeof(long long) * cap);
    memset(nodes[0].next, -1, sizeof(nodes[0].next));
    best[0] = 0;
    long *lengths = malloc(sizeof(long) * n);
    for (long i = 0; i < n; i++) lengths[i] = (long)strlen(container[i]);
    for (long index = 0; index < n; index++) {
        long node = 0;
        if (lengths[index] < lengths[best[0]]) best[0] = index;
        for (long j = lengths[index] - 1; j >= 0; j--) {
            int c = container[index][j] - 'a';
            if (nodes[node].next[c] < 0) {
                if (used == cap) {
                    cap *= 2;
                    nodes = realloc(nodes, sizeof(Node) * cap);
                    best = realloc(best, sizeof(long long) * cap);
                }
                nodes[node].next[c] = used;
                memset(nodes[used].next, -1, sizeof(nodes[used].next));
                best[used] = index;
                used++;
            }
            node = nodes[node].next[c];
            if (lengths[index] < lengths[best[node]]) best[node] = index;
        }
    }
    long long *ans = malloc(sizeof(long long) * q);
    for (long k = 0; k < q; k++) {
        long node = 0;
        for (long j = (long)strlen(queries[k]) - 1; j >= 0; j--) {
            long long next = nodes[node].next[queries[k][j] - 'a'];
            if (next < 0) break;
            node = next;
        }
        ans[k] = best[node];
    }
    free(nodes);
    free(best);
    free(lengths);
    return ans;
}

static long long seed = 3093;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char **words(long count, long long longest, long long size) {
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    char **out = malloc(sizeof(char *) * count);
    for (long i = 0; i < count; i++) {
        long long n = 1 + next_random() % longest;
        out[i] = malloc(n + 1);
        for (long long j = 0; j < n; j++) out[i][j] = letters[next_random() % size];
        out[i][n] = 0;
    }
    return out;
}

int main(void) {
    const long count = 150000;
    const long long longest = 30, size = 4;
    char **container = words(count, longest, size);
    char **queries = words(count, longest, size);
    long long *ans = string_indices(container, count, queries, count);
    long long check = 0;
    for (long i = 0; i < count; i++) check = (check * 31 + ans[i]) % 1000000007;
    printf("%ld words and %ld queries of 1 to %lld letters: checksum %lld\n", count, count, longest, check);
    for (long i = 0; i < count; i++) { free(container[i]); free(queries[i]); }
    free(container); free(queries); free(ans);
    return 0;
}
