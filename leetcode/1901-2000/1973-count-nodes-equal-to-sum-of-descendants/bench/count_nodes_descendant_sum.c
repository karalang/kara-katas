// LeetCode #1973 bench -- C: the star arm (build a malloc'd
// Node tree from the level-order array, then a post-order walk
// returning (subtree sum, matching count), freeing each node as
// the walk leaves it) on 100 rounds of 32767-slot complete
// trees, values in 0..5 from the LCG.
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    long long val;
    struct Node *left;
    struct Node *right;
} Node;

static Node *build(const long long *level, long long n, long long i) {
    if (i >= n || level[i] == -1) return NULL;
    Node *node = malloc(sizeof(Node));
    if (!node) exit(1);
    node->val = level[i];
    node->left = build(level, n, 2 * i + 1);
    node->right = build(level, n, 2 * i + 2);
    return node;
}

typedef struct {
    long long sum;
    long long count;
} Post;

static Post post(Node *node) {
    if (!node) return (Post){0, 0};
    Post l = post(node->left);
    Post r = post(node->right);
    long long hit = node->val == l.sum + r.sum ? 1 : 0;
    Post out = {node->val + l.sum + r.sum, l.count + r.count + hit};
    free(node);
    return out;
}

static long long count_nodes_descendant_sum(const long long *level, long long n) {
    return post(build(level, n, 0)).count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const long long n = 32767;
    long long *a = malloc((size_t)n * sizeof(long long));
    if (!a) return 1;
    long long seed = 1973;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        for (long long i = 0; i < n; i++) a[i] = next_random(&seed) % 6;
        long long got = count_nodes_descendant_sum(a, n);
        check = (check * 131 + got) % 1000000007;
    }
    free(a);
    printf("100 rounds of 32767 complete-tree: checksum %lld\n", check);
    return 0;
}
