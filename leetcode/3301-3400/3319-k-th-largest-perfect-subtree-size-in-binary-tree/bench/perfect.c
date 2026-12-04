// LeetCode #3319 -- the bench in C, the ★ arm over `malloc`ed nodes:
// after the children, a node heads a perfect subtree when both children
// do with the same height; the sizes go in a growing array, are sorted
// falling and the k-th read off, or -1. 1500 trees of 2000 nodes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct TreeNode {
    int val;
    struct TreeNode *left, *right;
} TreeNode;

typedef struct {
    int64_t *v;
    size_t len, cap;
} Sizes;

static void push(Sizes *s, int64_t x) {
    if (s->len == s->cap) {
        s->cap = s->cap ? s->cap * 2 : 16;
        s->v = realloc(s->v, s->cap * sizeof *s->v);
    }
    s->v[s->len++] = x;
}

static int64_t perfect_height(TreeNode *node, Sizes *sizes) {
    if (!node) return 0;
    int64_t left = perfect_height(node->left, sizes);
    int64_t right = perfect_height(node->right, sizes);
    if (left < 0 || left != right) return -1;
    push(sizes, ((int64_t)1 << (left + 1)) - 1);
    return left + 1;
}

static int falling(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x < y) - (x > y);
}

static int64_t kth_largest_perfect_subtree(TreeNode *root, int64_t k) {
    Sizes sizes = {0};
    perfect_height(root, &sizes);
    qsort(sizes.v, sizes.len, sizeof *sizes.v, falling);
    int64_t r = k <= (int64_t)sizes.len ? sizes.v[k - 1] : -1;
    free(sizes.v);
    return r;
}

static int64_t seed = 3319;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static TreeNode *new_node(int64_t val) {
    TreeNode *n = malloc(sizeof *n);
    n->val = (int)val;
    n->left = n->right = NULL;
    return n;
}

static TreeNode *random_tree(TreeNode **queue, size_t count, int64_t percent) {
    TreeNode *root = new_node(1 + next_random() % 2000);
    size_t len = 0, head = 0;
    queue[len++] = root;
    while (head < len && len < count) {
        TreeNode *node = queue[head++];
        if (next_random() % 100 < percent) {
            node->left = new_node(1 + next_random() % 2000);
            queue[len++] = node->left;
        }
        if (len < count && next_random() % 100 < percent) {
            node->right = new_node(1 + next_random() % 2000);
            queue[len++] = node->right;
        }
    }
    return root;
}

static void free_tree(TreeNode *n) {
    if (!n) return;
    free_tree(n->left);
    free_tree(n->right);
    free(n);
}

int main(void) {
    // 1500 trees of 2000 nodes, the constraints' most, each child present
    // with chance 90 to 99 in 100, each asked for k from 1 to 1024, all
    // drawn before any is answered
    enum { CASES = 1500 };
    static TreeNode *trees[CASES];
    static int64_t ks[CASES];
    TreeNode **queue = malloc(2000 * sizeof *queue);
    for (int i = 0; i < CASES; i++) {
        int64_t percent = 90 + next_random() % 10;
        trees[i] = random_tree(queue, 2000, percent);
        ks[i] = 1 + next_random() % 1024;
    }
    free(queue);
    int64_t total = 0, check = 0;
    for (int i = 0; i < CASES; i++) {
        int64_t size = kth_largest_perfect_subtree(trees[i], ks[i]);
        total += size;
        check = (check * 31 + size + 1) % 1000000007;
    }
    printf("%d trees of 2000 nodes: sum %lld, checksum %lld\n", CASES, (long long)total,
           (long long)check);
    for (int i = 0; i < CASES; i++) free_tree(trees[i]);
    return 0;
}
