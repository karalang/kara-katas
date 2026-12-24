// LeetCode #3437 bench -- C: the star arm
// (backtracking over the parity class each position
// requires) on 300 queries from the LCG, n in 8..10,
// permutations held in a flat static buffer. The
// checksum folds in the permutation count and every
// entry of every permutation. Generation is inside
// the timed region.
#include <stdio.h>

static int out[30000][10];
static int path[10];
static int count;

static void dfs(int n, int used, int depth) {
    if (depth == n) {
        for (int i = 0; i < n; i++) {
            out[count][i] = path[i];
        }
        count++;
        return;
    }
    int need = depth == 0 ? 2 : 1 - path[depth - 1] % 2;
    for (int v = 1; v <= n; v++) {
        if (used >> v & 1) {
            continue;
        }
        if (need != 2 && v % 2 != need) {
            continue;
        }
        path[depth] = v;
        dfs(n, used | (1 << v), depth + 1);
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3437;
    long long check = 0;
    for (int q = 0; q < 300; q++) {
        int n = 8 + (int)(next_random(&seed) % 3);
        count = 0;
        dfs(n, 0, 0);
        check = (check * 131 + count) % 1000000007;
        for (int i = 0; i < count; i++) {
            for (int j = 0; j < n; j++) {
                check = (check * 131 + out[i][j]) % 1000000007;
            }
        }
    }
    printf("300 queries: checksum %lld\n", check);
    return 0;
}
