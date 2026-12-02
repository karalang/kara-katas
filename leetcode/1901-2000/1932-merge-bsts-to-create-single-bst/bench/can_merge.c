// bench: LeetCode #1932 Merge BSTs to Create Single BST, the ★ arm in C:
// malloc'd nodes, freed after each call, and open-addressing hash tables
// for the map of roots and the set of leaves. The same workload as
// can_merge.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct TreeNode {
    int32_t val;
    struct TreeNode *left, *right;
} TreeNode;

// a table keyed by value: 0 is empty, as values start at 1
typedef struct {
    int32_t *keys;
    TreeNode **vals;
    int64_t cap, count;
} Table;

static void table_new(Table *t, int64_t want) {
    t->cap = 16;
    while (t->cap < want * 2) t->cap *= 2;
    t->keys = calloc(t->cap, sizeof(int32_t));
    t->vals = calloc(t->cap, sizeof(TreeNode *));
    t->count = 0;
}

static void table_free(Table *t) {
    free(t->keys);
    free(t->vals);
}

static int64_t slot(const Table *t, int32_t key) {
    uint64_t h = (uint64_t)(uint32_t)key * 0x9E3779B97F4A7C15ull;
    int64_t i = (int64_t)(h >> 32) & (t->cap - 1);
    while (t->keys[i] != 0 && t->keys[i] != key) i = (i + 1) & (t->cap - 1);
    return i;
}

static void table_put(Table *t, int32_t key, TreeNode *v) {
    int64_t i = slot(t, key);
    if (t->keys[i] == 0) {
        t->keys[i] = key;
        t->count++;
    }
    t->vals[i] = v;
}

static int table_has(const Table *t, int32_t key) { return t->keys[slot(t, key)] == key; }

// removes the key and hands back its value, NULL when absent; the run
// after it is shifted back so later lookups still find their keys
static TreeNode *table_take(Table *t, int32_t key) {
    int64_t i = slot(t, key);
    if (t->keys[i] != key) return NULL;
    TreeNode *v = t->vals[i];
    t->keys[i] = 0;
    t->count--;
    int64_t j = i;
    for (;;) {
        j = (j + 1) & (t->cap - 1);
        if (t->keys[j] == 0) break;
        uint64_t h = (uint64_t)(uint32_t)t->keys[j] * 0x9E3779B97F4A7C15ull;
        int64_t home = (int64_t)(h >> 32) & (t->cap - 1);
        int64_t dist_j = (j - home) & (t->cap - 1);
        int64_t dist_i = (i - home) & (t->cap - 1);
        if (dist_i < dist_j) {
            t->keys[i] = t->keys[j];
            t->vals[i] = t->vals[j];
            t->keys[j] = 0;
            i = j;
        }
    }
    return v;
}

static int grow(TreeNode *node, int64_t lo, int64_t hi, Table *by_root) {
    int64_t v = node->val;
    if (v <= lo || v >= hi) return 0;
    if (!node->left && !node->right) {
        TreeNode *t = table_take(by_root, node->val);
        if (t) {
            node->left = t->left;
            node->right = t->right;
        }
    }
    if (node->left && !grow(node->left, lo, v, by_root)) return 0;
    return node->right ? grow(node->right, v, hi, by_root) : 1;
}

static TreeNode *can_merge(TreeNode **trees, int64_t n) {
    Table by_root, leaves;
    table_new(&by_root, n);
    table_new(&leaves, 2 * n);
    for (int64_t i = 0; i < n; i++) {
        TreeNode *t = trees[i];
        table_put(&by_root, t->val, t);
        if (t->left) table_put(&leaves, t->left->val, NULL);
        if (t->right) table_put(&leaves, t->right->val, NULL);
    }
    TreeNode *top = NULL;
    int two = 0;
    for (int64_t i = 0; i < n && !two; i++) {
        if (!table_has(&leaves, trees[i]->val)) {
            if (top) two = 1;
            else top = trees[i];
        }
    }
    TreeNode *answer = NULL;
    if (top && !two) {
        table_take(&by_root, top->val);
        if (grow(top, INT64_MIN, INT64_MAX, &by_root) && by_root.count == 0) answer = top;
    }
    table_free(&by_root);
    table_free(&leaves);
    return answer;
}

static TreeNode *leaf(int64_t val) {
    TreeNode *t = malloc(sizeof(TreeNode));
    t->val = (int32_t)val;
    t->left = t->right = NULL;
    return t;
}

static int64_t seed = 1932;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

#define N 20000
#define TOP 50000

typedef struct {
    int64_t (*spec)[3];
    int64_t count;
} Set;

static void random_pieces(Set *s) {
    static int64_t values[N], left[N], right[N];
    static char taken[TOP + 1];
    for (int64_t i = 0; i <= TOP; i++) taken[i] = 0;
    int64_t len = 0;
    while (len < N) {
        int64_t a = next_random();
        int64_t b = next_random();
        int64_t v = 1 + (a * 32768 + b) % TOP;
        if (!taken[v]) {
            taken[v] = 1;
            values[len++] = v;
        }
    }
    for (int64_t i = 0; i < N; i++) left[i] = right[i] = -1;
    for (int64_t i = 1; i < N; i++) {
        int64_t at = 0;
        for (;;) {
            if (values[i] < values[at]) {
                if (left[at] == -1) {
                    left[at] = i;
                    break;
                }
                at = left[at];
            } else {
                if (right[at] == -1) {
                    right[at] = i;
                    break;
                }
                at = right[at];
            }
        }
    }
    s->spec = malloc(sizeof(int64_t[3]) * N);
    s->count = 0;
    for (int64_t i = 0; i < N; i++) {
        if (i == 0 || left[i] != -1 || right[i] != -1) {
            int64_t *p = s->spec[s->count++];
            p[0] = values[i];
            p[1] = left[i] == -1 ? -1 : values[left[i]];
            p[2] = right[i] == -1 ? -1 : values[right[i]];
        }
    }
    for (int64_t i = s->count - 1; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        for (int k = 0; k < 3; k++) {
            int64_t x = s->spec[i][k];
            s->spec[i][k] = s->spec[j][k];
            s->spec[j][k] = x;
        }
    }
    if (next_random() % 6 == 1) {
        int64_t p = next_random() % s->count;
        int64_t a = next_random();
        int64_t b = next_random();
        s->spec[p][1] = 1 + (a * 32768 + b) % (s->spec[p][0] - 1);
    }
}

static int64_t fold_tree(TreeNode *root) {
    static TreeNode *queue[2 * N];
    int64_t h = 0, head = 0, tail = 0;
    if (root) queue[tail++] = root;
    while (head < tail) {
        TreeNode *n = queue[head++];
        h = (h * 31 + n->val) % 1000000007;
        if (n->left) queue[tail++] = n->left;
        if (n->right) queue[tail++] = n->right;
    }
    return h;
}

int main(void) {
    static Set sets[10];
    for (int i = 0; i < 10; i++) random_pieces(&sets[i]);
    static TreeNode *trees[N], *nodes[3 * N];
    int64_t check = 0;
    for (int call = 0; call < 100; call++) {
        Set *s = &sets[check % 10];
        int64_t made = 0;
        for (int64_t i = 0; i < s->count; i++) {
            int64_t *p = s->spec[i];
            TreeNode *root = nodes[made++] = leaf(p[0]);
            if (p[1] != -1) root->left = nodes[made++] = leaf(p[1]);
            if (p[2] != -1) root->right = nodes[made++] = leaf(p[2]);
            trees[i] = root;
        }
        check = (check * 31 + fold_tree(can_merge(trees, s->count)) + 1) % 1000000007;
        for (int64_t i = 0; i < made; i++) free(nodes[i]);
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}
