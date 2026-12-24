// LeetCode #3526 bench -- C: the star
// arm (implicit treap with lazy
// reversal) on 10 cases of n = 20000
// elements and q = 20000 queries from
// the LCG (seed 3526). Values are
// (r * 32749) % 1000000000; each query
// draws type, two positions and a
// value. Generation is inside the
// timed region. The checksum folds in
// each recorded answer.
#include <stdio.h>
#include <stdlib.h>

#define N 20000
#define Q 20000

typedef struct Node {
    long long val;
    long long prio;
    long long sz;
    long long xorsum;
    int rev;
    struct Node *left;
    struct Node *right;
} Node;

static long long nums[N];
static long long queries[Q][3];

static long long get_sz(Node *t) {
    return t ? t->sz : 0;
}

static long long get_xor(Node *t) {
    return t ? t->xorsum : 0;
}

static void upd(Node *t) {
    t->sz = 1 + get_sz(t->left) + get_sz(t->right);
    t->xorsum = get_xor(t->left) ^ t->val
        ^ get_xor(t->right);
}

static void push(Node *t) {
    if (t->rev) {
        Node *tmp = t->left;
        t->left = t->right;
        t->right = tmp;
        if (t->left) t->left->rev = !t->left->rev;
        if (t->right) t->right->rev = !t->right->rev;
        t->rev = 0;
    }
}

/* Cut after the first k elements. */
static void split(Node *t, long long k,
                  Node **l, Node **r) {
    if (!t) {
        *l = *r = NULL;
        return;
    }
    push(t);
    if (get_sz(t->left) >= k) {
        split(t->left, k, l, &t->left);
        upd(t);
        *r = t;
    } else {
        split(t->right,
              k - get_sz(t->left) - 1,
              &t->right, r);
        upd(t);
        *l = t;
    }
}

static Node *merge(Node *a, Node *b) {
    if (!a) return b;
    if (!b) return a;
    if (a->prio < b->prio) {
        push(a);
        a->right = merge(a->right, b);
        upd(a);
        return a;
    }
    push(b);
    b->left = merge(a, b->left);
    upd(b);
    return b;
}

static void free_tree(Node *t) {
    if (!t) return;
    free_tree(t->left);
    free_tree(t->right);
    free(t);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3526;
    long long check = 0;
    for (int c = 0; c < 10; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = (next_random(&seed) * 32749)
                % 1000000000;
        for (int i = 0; i < Q; i++) {
            long long t = 1 + next_random(&seed) % 3;
            long long x = next_random(&seed);
            long long y = next_random(&seed);
            long long v = next_random(&seed);
            if (t == 1) {
                queries[i][0] = 1;
                queries[i][1] = x % N;
                queries[i][2] = (v * 32749)
                    % 1000000000;
            } else {
                long long lo = x % N;
                long long hi = y % N;
                if (lo > hi) {
                    long long tmp = lo;
                    lo = hi;
                    hi = tmp;
                }
                queries[i][0] = t;
                queries[i][1] = lo;
                queries[i][2] = hi;
            }
        }
        Node *root = NULL;
        for (int i = 0; i < N; i++) {
            Node *node = malloc(sizeof(Node));
            node->val = nums[i];
            node->prio = ((long long)(i + 1)
                * 2654435761LL) % 2147483647LL;
            node->sz = 1;
            node->xorsum = nums[i];
            node->rev = 0;
            node->left = node->right = NULL;
            root = merge(root, node);
        }
        for (int i = 0; i < Q; i++) {
            long long t = queries[i][0];
            long long a1 = queries[i][1];
            long long a2 = queries[i][2];
            Node *a, *bc, *b, *rest;
            if (t == 1) {
                split(root, a1, &a, &bc);
                split(bc, 1, &b, &rest);
                if (b) {
                    b->val = a2;
                    upd(b);
                }
                root = merge(a, merge(b, rest));
            } else if (t == 2) {
                split(root, a1, &a, &bc);
                split(bc, a2 - a1 + 1, &b, &rest);
                check = (check * 131 + get_xor(b))
                    % 1000000007;
                root = merge(a, merge(b, rest));
            } else {
                split(root, a1, &a, &bc);
                split(bc, a2 - a1 + 1, &b, &rest);
                if (b) b->rev = !b->rev;
                root = merge(a, merge(b, rest));
            }
        }
        free_tree(root);
    }
    printf("10 cases: checksum %lld\n", check);
    return 0;
}
