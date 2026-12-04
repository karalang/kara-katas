// LeetCode #3331 -- the bench in C, the ★ arm: one walk keeps, for each
// letter, the stack of ancestors that carry it, and a node's new parent
// is the top of its letter's stack, or its old parent; a second walk over
// the new tree adds up the sizes. 22 trees of 100000 nodes. Children are
// kept as arrays from a count per node, filled in increasing order, and
// each letter's stack is an array as deep as the tree can be.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t *start, *list;
} Kids;

static Kids kids_of(const int64_t *parent, int64_t n) {
    Kids k = { calloc(n + 1, sizeof(int64_t)), malloc((n > 1 ? n : 1) * sizeof(int64_t)) };
    for (int64_t i = 1; i < n; i++) k.start[parent[i] + 1]++;
    for (int64_t i = 0; i < n; i++) k.start[i + 1] += k.start[i];
    int64_t *fill = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) fill[i] = k.start[i];
    for (int64_t i = 1; i < n; i++) k.list[fill[parent[i]]++] = i;
    free(fill);
    return k;
}

static Kids children;
static const char *letters;
static const int64_t *old_parent;
static int64_t *stacks[26], depth[26], *new_parent;

static void reparent(int64_t x) {
    int letter = letters[x] - 'a';
    if (x > 0) new_parent[x] = depth[letter] == 0 ? old_parent[x] : stacks[letter][depth[letter] - 1];
    stacks[letter][depth[letter]++] = x;
    for (int64_t k = children.start[x]; k < children.start[x + 1]; k++) reparent(children.list[k]);
    depth[letter]--;
}

static Kids changed;
static int64_t *sizes;

static int64_t size_of(int64_t x) {
    int64_t total = 1;
    for (int64_t k = changed.start[x]; k < changed.start[x + 1]; k++) total += size_of(changed.list[k]);
    sizes[x] = total;
    return total;
}

static void find_subtree_sizes(const int64_t *parent, const char *s, int64_t n, int64_t *out) {
    children = kids_of(parent, n);
    letters = s;
    old_parent = parent;
    for (int c = 0; c < 26; c++) {
        stacks[c] = malloc(n * sizeof(int64_t));
        depth[c] = 0;
    }
    new_parent = malloc(n * sizeof(int64_t));
    new_parent[0] = -1;
    reparent(0);
    changed = kids_of(new_parent, n);
    sizes = out;
    size_of(0);
    for (int c = 0; c < 26; c++) free(stacks[c]);
    free(new_parent);
    free(children.start);
    free(children.list);
    free(changed.start);
    free(changed.list);
}

static int64_t seed = 3331;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 22 trees of 100000 nodes, the constraints' most, all drawn before
    // any is answered: by turns each node's parent drawn from all the
    // nodes before it, or from the three just before it, so the tree is
    // deep; letters from the first 1 to 26
    enum { TREES = 22, N = 100000 };
    static int64_t parents[TREES][N], out[N];
    static char text[TREES][N + 1];
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    for (int t = 0; t < TREES; t++) {
        for (int64_t i = 0; i < N; i++) {
            if (i == 0) parents[t][i] = -1;
            else if (t % 2 == 0) parents[t][i] = next_random() % i;
            else {
                int64_t p = i - 1 - next_random() % 3;
                parents[t][i] = p < 0 ? 0 : p;
            }
        }
        int64_t top = 1 + next_random() % 26;
        for (int64_t i = 0; i < N; i++) text[t][i] = alphabet[next_random() % top];
        text[t][N] = 0;
    }
    int64_t total = 0, check = 0;
    for (int t = 0; t < TREES; t++) {
        find_subtree_sizes(parents[t], text[t], N, out);
        for (int64_t x = 0; x < N; x++) {
            total += out[x];
            check = (check * 31 + out[x]) % 1000000007;
        }
    }
    printf("%d trees of 100000 nodes: sum %lld, checksum %lld\n", TREES, (long long)total,
           (long long)check);
    return 0;
}
