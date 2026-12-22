// LeetCode #1488 bench -- C: the star arm (greedy claim of the
// smallest dry day after the last rain) on 20 rounds of 100000
// days: 50000 rain/dry pairs, lakes 1..10000 from the LCG. The
// ordered dry-day set is a disjoint-set "next free dry day" array
// (rain days pre-unioned to the next day); last rain is an array
// over the lake range.
#include <stdio.h>
#include <string.h>

#define N 100000
#define LAKES 10000

static int rains[N];
static int ans[N];
static int parent[N + 1];
static int last[LAKES + 1];

static int find_next(int x) {
    int root = x;
    while (parent[root] != root) root = parent[root];
    while (parent[x] != root) {
        int nxt = parent[x];
        parent[x] = root;
        x = nxt;
    }
    return root;
}

int main(void) {
    long long seed = 1488;
    long long check = 0;
    for (int round = 0; round < 20; round++) {
        for (int i = 0; i < N; i += 2) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            rains[i] = 1 + (int)((seed / 65536) % LAKES);
            rains[i + 1] = 0;
        }
        for (int i = 0; i < N; i++) {
            ans[i] = rains[i] == 0 ? 1 : -1;
            parent[i] = rains[i] == 0 ? i : i + 1;
        }
        parent[N] = N;
        memset(last, -1, sizeof last);
        int ok = 1;
        for (int i = 0; i < N && ok; i++) {
            int lake = rains[i];
            if (lake > 0) {
                int prev = last[lake];
                if (prev >= 0) {
                    int d = find_next(prev + 1);
                    if (d >= i) {
                        ok = 0;
                        break;
                    }
                    ans[d] = lake;
                    parent[d] = find_next(d + 1);
                }
                last[lake] = i;
            }
        }
        int len = ok ? N : 0;
        check = (check * 131 + len + 2) % 1000000007;
        for (int i = 0; i < len; i++) {
            check = (check * 131 + ans[i] + 2) % 1000000007;
        }
    }
    printf("20 rounds of 100000 days: checksum %lld\n", check);
    return 0;
}
