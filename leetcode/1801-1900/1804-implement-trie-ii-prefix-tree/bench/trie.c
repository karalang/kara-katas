/* LeetCode #1804 bench -- C: the star arm: an arena trie. All nodes live
 * in one array; children are node indices (root is node 0), here a fixed
 * child slot per letter of the bench's 8-letter alphabet instead of a
 * per-node map. Each node counts how many inserted words pass through it
 * and how many end exactly there. */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ALPHA 8
#define NWORDS 100000

typedef struct {
    int children[ALPHA];
    long long pass;
    long long ends;
} TrieNode;

typedef struct {
    TrieNode *nodes;
    size_t len;
    size_t cap;
} Trie;

static void trie_init(Trie *t) {
    t->cap = 1024;
    t->len = 1;
    t->nodes = malloc(t->cap * sizeof(TrieNode));
    for (int i = 0; i < ALPHA; i++) t->nodes[0].children[i] = -1;
    t->nodes[0].pass = 0;
    t->nodes[0].ends = 0;
}

static int trie_new_node(Trie *t) {
    if (t->len == t->cap) {
        t->cap *= 2;
        t->nodes = realloc(t->nodes, t->cap * sizeof(TrieNode));
    }
    int idx = (int)t->len++;
    for (int i = 0; i < ALPHA; i++) t->nodes[idx].children[i] = -1;
    t->nodes[idx].pass = 0;
    t->nodes[idx].ends = 0;
    return idx;
}

static void trie_insert(Trie *t, const char *word) {
    int cur = 0;
    t->nodes[cur].pass += 1;
    for (const char *p = word; *p; p++) {
        int c = *p - 'a';
        int child = t->nodes[cur].children[c];
        if (child < 0) {
            child = trie_new_node(t);
            t->nodes[cur].children[c] = child;
        }
        cur = child;
        t->nodes[cur].pass += 1;
    }
    t->nodes[cur].ends += 1;
}

/* Node reached by walking s, or -1 if an edge is missing. */
static int trie_walk(const Trie *t, const char *s) {
    int cur = 0;
    for (const char *p = s; *p; p++) {
        cur = t->nodes[cur].children[*p - 'a'];
        if (cur < 0) return -1;
    }
    return cur;
}

static long long trie_count_equal(const Trie *t, const char *word) {
    int node = trie_walk(t, word);
    return node < 0 ? 0 : t->nodes[node].ends;
}

static long long trie_count_prefix(const Trie *t, const char *prefix) {
    int node = trie_walk(t, prefix);
    return node < 0 ? 0 : t->nodes[node].pass;
}

static void trie_erase(Trie *t, const char *word) {
    /* LeetCode guarantees the word is present. */
    int cur = 0;
    t->nodes[cur].pass -= 1;
    for (const char *p = word; *p; p++) {
        cur = t->nodes[cur].children[*p - 'a'];
        t->nodes[cur].pass -= 1;
    }
    t->nodes[cur].ends -= 1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    /* 100000 drawn words over 8 letters; insert all, count prefixes for
     * all, erase half, count again. Checksum folds every answer. */
    static char words[NWORDS][11];
    long long seed = 1804;
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    for (int i = 0; i < NWORDS; i++) {
        long long n = 1 + next_random(&seed) % 10;
        for (long long j = 0; j < n; j++)
            words[i][j] = letters[next_random(&seed) % ALPHA];
        words[i][n] = '\0';
    }
    Trie trie;
    trie_init(&trie);
    for (int i = 0; i < NWORDS; i++) trie_insert(&trie, words[i]);
    long long check = 0;
    for (int i = 0; i < NWORDS; i++)
        check = (check * 131 + trie_count_prefix(&trie, words[i])) % 1000000007LL;
    for (int i = 0; i < 50000; i++) trie_erase(&trie, words[i]);
    for (int i = 50000; i < NWORDS; i++)
        check = (check * 131 + trie_count_equal(&trie, words[i])) % 1000000007LL;
    printf("100000 words inserted, counted, half erased: checksum %lld\n", check);
    free(trie.nodes);
    return 0;
}
