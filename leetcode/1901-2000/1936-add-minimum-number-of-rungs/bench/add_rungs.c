// bench: LeetCode #1936 Add Minimum Number of Rungs, the ★ arm in C. The
// same workload as add_rungs.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t add_rungs(const int64_t *rungs, int64_t n, int64_t dist) {
    int64_t below = 0, added = 0;
    for (int64_t i = 0; i < n; i++) {
        added += (rungs[i] - below - 1) / dist;
        below = rungs[i];
    }
    return added;
}

static int64_t seed = 1936;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t ladders[10][100000];

int main(void) {
    for (int l = 0; l < 10; l++) {
        int64_t top = 0;
        for (int i = 0; i < 100000; i++) {
            top += 1 + next_random() % 19999;
            ladders[l][i] = top;
        }
    }
    int64_t check = 0;
    for (int call = 0; call < 1000; call++) {
        int64_t dist = 1 + check % 10000;
        check = (check * 31 + add_rungs(ladders[check % 10], 100000, dist) + 1) % 1000000007;
    }
    printf("1000 calls: checksum %lld\n", (long long)check);
    return 0;
}
