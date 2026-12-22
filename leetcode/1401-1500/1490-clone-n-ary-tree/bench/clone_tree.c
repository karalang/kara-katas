// LeetCode #1490 bench -- C: the star arm on 20 rounds of a
// 100000-node arity-3 heap-shaped tree, values from the LCG. The
// clone is a fresh arena array of values (children are implicit in
// the heap shape); serialization walks a queue of clone indices
// emitting level-order tokens, trailing separators trimmed.
#include <stdio.h>
#include <string.h>

#define N 100000

static int val[N];
static int cval[N];
static int queue[N];
static int tokens[2 * N + 2];

int main(void) {
    long long seed = 1490;
    long long check = 0;
    for (int round = 0; round < 20; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            val[i] = (int)((seed / 65536) % 1000);
        }
        memcpy(cval, val, sizeof val);
        int t = 0;
        tokens[t++] = cval[0];
        tokens[t++] = -1;
        int qh = 0, qt = 0;
        queue[qt++] = 0;
        while (qh < qt) {
            int level_end = qt;
            while (qh < level_end) {
                int node = queue[qh++];
                for (int k = 1; k < 4; k++) {
                    int c = 3 * node + k;
                    if (c < N) {
                        tokens[t++] = cval[c];
                        queue[qt++] = c;
                    }
                }
                tokens[t++] = -1;
            }
        }
        while (t > 0 && tokens[t - 1] == -1) t--;
        check = (check * 131 + t + 2) % 1000000007;
        for (int i = 0; i < t; i++) {
            check = (check * 131 + tokens[i] + 2) % 1000000007;
        }
    }
    printf("20 rounds of 100000 nodes: checksum %lld\n", check);
    return 0;
}
