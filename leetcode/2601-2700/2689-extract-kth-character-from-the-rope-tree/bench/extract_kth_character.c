/* LeetCode #2689 bench -- C: the star arm (iterative
 * descent on the stored lengths) on one balanced rope of
 * 8192 leaves of 8 lowercase letters each from the LCG at
 * seed 2689 (65536 characters), built once, then 500000
 * random k queries from the same LCG stream; each query
 * folds k and the answer's character code into the checksum.
 * Generation and tree building are inside the timed region.
 * Nodes are malloc'd and not freed (the process exits). */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct Node {
    int64_t len;
    char val[9];
    struct Node *left;
    struct Node *right;
} Node;

static char leaves[8192][9];

static Node *leaf(const char *s) {
    Node *node = malloc(sizeof *node);
    node->len = 0;
    strcpy(node->val, s);
    node->left = NULL;
    node->right = NULL;
    return node;
}

static int64_t subtree_len(const Node *node) {
    return node->len > 0 ? node->len
                         : (int64_t)strlen(node->val);
}

static Node *internal(Node *left, Node *right) {
    Node *node = malloc(sizeof *node);
    int64_t total = 0;
    if (left) total += subtree_len(left);
    if (right) total += subtree_len(right);
    node->len = total;
    node->val[0] = '\0';
    node->left = left;
    node->right = right;
    return node;
}

static Node *build_balanced(int lo, int hi) {
    if (hi - lo == 1) return leaf(leaves[lo]);
    int mid = (lo + hi) / 2;
    return internal(build_balanced(lo, mid),
                    build_balanced(mid, hi));
}

static char get_kth_character(const Node *root, int64_t k) {
    const Node *node = root;
    for (;;) {
        if (node->len == 0) return node->val[k - 1];
        int64_t left_len = node->left
            ? subtree_len(node->left) : 0;
        if (k <= left_len) {
            node = node->left;
        } else {
            k -= left_len;
            node = node->right;
        }
    }
}

static int64_t seed = 2689;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t fold(int64_t check, int64_t got) {
    return (check * 131 + got) % 1000000007;
}

int main(void) {
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    for (int i = 0; i < 8192; i++) {
        for (int j = 0; j < 8; j++) {
            leaves[i][j] = alphabet[next_random() % 26];
        }
        leaves[i][8] = '\0';
    }
    Node *root = build_balanced(0, 8192);
    int64_t check = 0;
    for (int q = 0; q < 500000; q++) {
        int64_t k = 1 + next_random() % 65536;
        check = fold(fold(check, k),
                     (unsigned char)get_kth_character(root, k));
    }
    printf("8192 leaves, 500000 queries: checksum %lld\n",
           (long long)check);
    return 0;
}
