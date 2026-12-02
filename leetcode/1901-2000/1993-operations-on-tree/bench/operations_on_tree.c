// LeetCode #1993: Operations on Tree -- bench, the ★ arm in C
#include <stdio.h>
#include <stdlib.h>

#define N 2000

typedef struct {
    long long parent[N];
    int *children[N];
    int nchild[N];
    int cap[N];
    long long locked[N];
} LockingTree;

static void tree_init(LockingTree *t, const long long *parent) {
    for (int i = 0; i < N; i++) {
        t->parent[i] = parent[i];
        t->children[i] = NULL;
        t->nchild[i] = 0;
        t->cap[i] = 0;
        t->locked[i] = 0;
    }
    for (int i = 1; i < N; i++) {
        int p = (int)parent[i];
        if (t->nchild[p] == t->cap[p]) {
            t->cap[p] = t->cap[p] ? t->cap[p] * 2 : 4;
            t->children[p] = realloc(t->children[p], sizeof(int) * t->cap[p]);
        }
        t->children[p][t->nchild[p]++] = i;
    }
}

static void tree_free(LockingTree *t) {
    for (int i = 0; i < N; i++) free(t->children[i]);
}

static int tree_lock(LockingTree *t, int num, long long user) {
    if (t->locked[num] != 0) return 0;
    t->locked[num] = user;
    return 1;
}

static int tree_unlock(LockingTree *t, int num, long long user) {
    if (t->locked[num] != user) return 0;
    t->locked[num] = 0;
    return 1;
}

static int stack[N];

static int tree_upgrade(LockingTree *t, int num, long long user) {
    if (t->locked[num] != 0) return 0;
    long long p = t->parent[num];
    while (p != -1) {
        if (t->locked[p] != 0) return 0;
        p = t->parent[p];
    }
    int found = 0, top = 0;
    stack[top++] = num;
    while (top > 0) {
        int x = stack[--top];
        for (int k = 0; k < t->nchild[x]; k++) {
            int c = t->children[x][k];
            if (t->locked[c] != 0) {
                t->locked[c] = 0;
                found = 1;
            }
            stack[top++] = c;
        }
    }
    if (!found) return 0;
    t->locked[num] = user;
    return 1;
}

static long long seed = 1993;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static long long trees[10][N];
static long long calls[10][N][3];
static LockingTree tree;

int main(void) {
    for (int t = 0; t < 10; t++) {
        for (long long i = 0; i < N; i++) {
            trees[t][i] = i == 0 ? -1 : i - 1 - next_random() % (i < 3 ? i : 3);
        }
        for (int j = 0; j < N; j++) {
            long long k = next_random() % 5;
            calls[t][j][0] = k < 2 ? 0 : (k < 3 ? 1 : 2);
            calls[t][j][1] = next_random() % 2000;
            calls[t][j][2] = 1 + next_random() % 10;
        }
    }
    long long check = 0;
    for (int r = 0; r < 2000; r++) {
        int pick = (int)(check % 10);
        tree_init(&tree, trees[pick]);
        for (int j = 0; j < N; j++) {
            long long kind = calls[pick][j][0];
            int num = (int)calls[pick][j][1];
            long long user = calls[pick][j][2];
            int ok = kind == 0 ? tree_lock(&tree, num, user)
                   : kind == 1 ? tree_unlock(&tree, num, user)
                               : tree_upgrade(&tree, num, user);
            check = (check * 31 + (ok ? 2 : 1)) % 1000000007;
        }
        tree_free(&tree);
    }
    printf("2000 runs: checksum %lld\n", check);
    return 0;
}
