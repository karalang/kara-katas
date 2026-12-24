// LeetCode #1902 bench -- C: the star arm (predecessor and
// successor depths in a treap keyed by value, C having no
// ordered map) on 40 rounds of a shuffled permutation of 20000
// from the LCG.
#include <stdio.h>

#define N 20000

static long long key[N];
static long long depth_of[N];
static unsigned prio[N];
static int left[N];
static int right[N];
static int nodes;

static int rot_right(int t) {
    int l = left[t];
    left[t] = right[l];
    right[l] = t;
    return l;
}

static int rot_left(int t) {
    int r = right[t];
    right[t] = left[r];
    left[r] = t;
    return r;
}

static int insert(int t, int nd) {
    if (t == -1) return nd;
    if (prio[nd] < prio[t]) {
        if (key[nd] < key[t]) {
            left[t] = insert(left[t], nd);
            return rot_right(t);
        }
        right[t] = insert(right[t], nd);
        return rot_left(t);
    }
    if (key[nd] < key[t]) {
        left[t] = insert(left[t], nd);
    } else {
        right[t] = insert(right[t], nd);
    }
    return t;
}

static long long bst_depth(long long *order) {
    nodes = 0;
    int root = -1;
    long long best = 0;
    for (int i = 0; i < N; i++) {
        long long v = order[i];
        long long d = 1;
        int t = root;
        int pred = -1, succ = -1;
        while (t != -1) {
            if (v < key[t]) {
                succ = t;
                t = left[t];
            } else {
                pred = t;
                t = right[t];
            }
        }
        if (pred != -1 && depth_of[pred] + 1 > d) d = depth_of[pred] + 1;
        if (succ != -1 && depth_of[succ] + 1 > d) d = depth_of[succ] + 1;
        int nd = nodes++;
        key[nd] = v;
        depth_of[nd] = d;
        prio[nd] = (unsigned)(nd + 1) * 2654435761u;
        left[nd] = right[nd] = -1;
        root = insert(root, nd);
        if (d > best) best = d;
    }
    return best;
}

int main(void) {
    long long seed = 1902;
    long long check = 0;
    static long long a[N];
    for (int round = 0; round < 40; round++) {
        for (int i = 0; i < N; i++) a[i] = i + 1;
        for (int i = N - 1; i > 0; i--) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            long long r1 = seed / 65536;
            seed = (seed * 1103515245 + 12345) % 2147483648;
            int j = (int)((r1 * 32768 + seed / 65536) % (i + 1));
            long long tmp = a[i];
            a[i] = a[j];
            a[j] = tmp;
        }
        long long got = bst_depth(a);
        check = (check * 131 + got) % 1000000007;
    }
    printf("40 rounds of 20000 shuffled: checksum %lld\n", check);
    return 0;
}
