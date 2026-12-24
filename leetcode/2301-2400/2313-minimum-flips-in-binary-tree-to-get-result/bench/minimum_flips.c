/* LeetCode #2313 bench -- C: the star arm (build a Node tree
   from the level-order array, post-order (cost0, cost1) DP,
   freeing the tree after each case) on 100000 random cases
   from the LCG: depth 2..6, leaf budget 2..12, target drawn
   last. */
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    long long val;
    struct Node *left;
    struct Node *right;
} Node;

static Node *build(long long *level, long long n, long long i) {
    if (i >= n || level[i] == -1) return NULL;
    Node *node = malloc(sizeof(Node));
    node->val = level[i];
    node->left = build(level, n, 2 * i + 1);
    node->right = build(level, n, 2 * i + 2);
    return node;
}

static void free_tree(Node *node) {
    if (!node) return;
    free_tree(node->left);
    free_tree(node->right);
    free(node);
}

static long long min2(long long a, long long b) { return a < b ? a : b; }

static void post(Node *node, long long *cost0, long long *cost1) {
    if (!node) {
        /* an absent child of a NOT node: unreachable in a valid
           tree, priced out of every minimum below */
        *cost0 = 1000000;
        *cost1 = 1000000;
        return;
    }
    if (node->val == 0) {
        *cost0 = 0;
        *cost1 = 1;
        return;
    }
    if (node->val == 1) {
        *cost0 = 1;
        *cost1 = 0;
        return;
    }
    if (node->val == 5) {
        long long c0, c1;
        post(node->left ? node->left : node->right, &c0, &c1);
        *cost0 = c1;
        *cost1 = c0;
        return;
    }
    long long l0, l1, r0, r1;
    post(node->left, &l0, &l1);
    post(node->right, &r0, &r1);
    if (node->val == 2) {
        *cost0 = l0 + r0;
        *cost1 = min2(min2(l1 + r0, l0 + r1), l1 + r1);
    } else if (node->val == 3) {
        *cost0 = min2(min2(l0 + r0, l0 + r1), l1 + r0);
        *cost1 = l1 + r1;
    } else {
        *cost0 = min2(l0 + r0, l1 + r1);
        *cost1 = min2(l0 + r1, l1 + r0);
    }
}

static long long minimum_flips(long long *level, long long n, int result) {
    Node *root = build(level, n, 0);
    long long cost0, cost1;
    post(root, &cost0, &cost1);
    free_tree(root);
    return result ? cost1 : cost0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static void fill(long long *seed, long long *a, long long i,
                 long long depth, long long budget) {
    if (depth == 0 || budget == 1) {
        a[i] = next_random(seed) % 2;
        return;
    }
    long long k = next_random(seed) % 8;
    if (k == 0) {
        a[i] = next_random(seed) % 2;
    } else if (k == 1) {
        a[i] = 5;
        long long side = next_random(seed) % 2;
        fill(seed, a, 2 * i + 1 + side, depth - 1, budget);
    } else {
        a[i] = 2 + (k - 2) % 3;
        long long left_budget = 1 + next_random(seed) % (budget - 1);
        fill(seed, a, 2 * i + 1, depth - 1, left_budget);
        fill(seed, a, 2 * i + 2, depth - 1, budget - left_budget);
    }
}

int main(void) {
    long long seed = 2313;
    long long check = 0;
    for (int c = 0; c < 100000; c++) {
        long long depth = 2 + next_random(&seed) % 5;
        long long budget = 2 + next_random(&seed) % 11;
        long long slots = 1;
        for (long long d = 0; d < depth + 1; d++) slots *= 2;
        long long a[127];
        for (long long i = 0; i < slots - 1; i++) a[i] = -1;
        fill(&seed, a, 0, depth, budget);
        int result = next_random(&seed) % 2 == 1;
        long long got = minimum_flips(a, slots - 1, result);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100000 random cases: checksum %lld\n", check);
    return 0;
}
