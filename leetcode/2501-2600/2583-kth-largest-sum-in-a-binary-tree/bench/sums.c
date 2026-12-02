// LeetCode #2583: Kth Largest Sum in a Binary Tree -- the ★ arm in C,
// benched: the same level walk and the same workload as sums.kara, each
// level a fresh array of node pointers and the sums sorted with `qsort`.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct TreeNode {
    int32_t val;
    struct TreeNode *left, *right;
} TreeNode;

static int descending(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x < y) - (x > y);
}

static int64_t kth_largest_level_sum(TreeNode *root, int64_t k) {
    size_t cap = 16, count = 0;
    int64_t *sums = malloc(cap * sizeof *sums);
    size_t len = 0;
    TreeNode **level = malloc(sizeof *level);
    if (root) level[len++] = root;
    while (len > 0) {
        int64_t sum = 0;
        TreeNode **next = malloc(2 * len * sizeof *next);
        size_t next_len = 0;
        for (size_t i = 0; i < len; i++) {
            TreeNode *node = level[i];
            sum += node->val;
            if (node->left) next[next_len++] = node->left;
            if (node->right) next[next_len++] = node->right;
        }
        if (count == cap) sums = realloc(sums, (cap *= 2) * sizeof *sums);
        sums[count++] = sum;
        free(level);
        level = next;
        len = next_len;
    }
    free(level);
    int64_t answer = -1;
    if ((int64_t)count >= k) {
        qsort(sums, count, sizeof *sums, descending);
        answer = sums[k - 1];
    }
    free(sums);
    return answer;
}

static int64_t seed = 2583;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static TreeNode *random_nodes(int64_t n) {
    TreeNode *nodes = calloc(n, sizeof *nodes);
    for (int64_t i = 0; i < n; i++) nodes[i].val = (int32_t)(wide() % 1000000 + 1);
    for (int64_t k = 1; k < n; k++) {
        TreeNode *at = &nodes[wide() % k];
        for (;;) {
            if (next_random() % 2 == 0) {
                if (at->left) at = at->left;
                else { at->left = &nodes[k]; break; }
            } else {
                if (at->right) at = at->right;
                else { at->right = &nodes[k]; break; }
            }
        }
    }
    return nodes;
}

int main(void) {
    TreeNode *trees[4];
    for (int t = 0; t < 4; t++) trees[t] = random_nodes(100000);
    int64_t count = 4, check = 0;
    for (int64_t pass = 0; pass < 40; pass++) {
        for (int t = 0; t < 4; t++) {
            TreeNode *node = &trees[t][wide() % 100000];
            node->val = (int32_t)(wide() % 1000000 + 1);
        }
        int64_t start = check % count;
        for (int64_t i = 0; i < count; i++) {
            int64_t k = next_random() % 20 + 1;
            int64_t sum = kth_largest_level_sum(&trees[(start + i) % count][0], k);
            check = (check * 31 + sum + 1 + pass) % 1000000007;
        }
    }
    printf("40 passes over 4 trees of 100000 nodes: checksum %lld\n", (long long)check);
    for (int t = 0; t < 4; t++) free(trees[t]);
    return 0;
}
