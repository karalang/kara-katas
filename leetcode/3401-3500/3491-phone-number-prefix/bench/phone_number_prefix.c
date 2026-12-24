// LeetCode #3491 bench -- C: the star arm
// (digit-trie arena, children rows of 10 plus
// terminal flags; insert each number, detecting a
// walk through a terminal node, a duplicate end,
// or an end on a node with children) on 200 cases
// of n = 5000 length-10 digit strings from the LCG
// (seed 3491; equal-length strings can only
// conflict by being equal, so prefix collisions
// are rare and the full trie is built).
// Generation is inside the timed region. The
// checksum folds in each answer as 1 or 0.
#include <stdio.h>
#include <string.h>

#define N 5000
#define LEN 10
#define MAX_NODES (1 + N * LEN)

static char numbers[N][LEN + 1];
static int children[MAX_NODES][10];
static unsigned char terminal[MAX_NODES];
static int node_count;

static void init_node(int node) {
    for (int d = 0; d < 10; d++) children[node][d] = -1;
    terminal[node] = 0;
}

static int phone_prefix(void) {
    node_count = 1;
    init_node(0);
    for (int i = 0; i < N; i++) {
        int node = 0;
        for (int j = 0; j < LEN; j++) {
            if (terminal[node]) return 0;
            int d = numbers[i][j] - '0';
            if (children[node][d] == -1) {
                children[node][d] = node_count;
                init_node(node_count);
                node_count++;
            }
            node = children[node][d];
        }
        if (terminal[node]) return 0;
        for (int d = 0; d < 10; d++) {
            if (children[node][d] != -1) return 0;
        }
        terminal[node] = 1;
    }
    return 1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3491;
    long long check = 0;
    for (int c = 0; c < 200; c++) {
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < LEN; j++) {
                numbers[i][j] = (char)('0' + next_random(&seed) % 10);
            }
            numbers[i][LEN] = '\0';
        }
        long long bit = phone_prefix() ? 1 : 0;
        check = (check * 131 + bit) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
