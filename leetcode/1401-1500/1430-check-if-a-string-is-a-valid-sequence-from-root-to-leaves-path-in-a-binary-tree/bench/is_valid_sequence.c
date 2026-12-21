// LeetCode #1430 bench -- C: the star arm (DFS stack) on 50 rounds of
// a 100000-node heap tree with 0/1 values against a fixed 17-long
// sequence, LCG-drawn.
#include <stdio.h>

static int val[100000];
static int left[100000];
static int right[100000];
static int stack_node[100000];
static int stack_index[100000];

int main(void) {
    long long seed = 1430;
    int arr[17];
    for (int i = 0; i < 17; i++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        arr[i] = (int)((seed / 65536) % 2);
    }
    int n = 100000;
    for (int i = 0; i < n; i++) {
        left[i] = 2 * i + 1 < n ? 2 * i + 1 : -1;
        right[i] = 2 * i + 2 < n ? 2 * i + 2 : -1;
    }
    long long check = 0;
    for (int round = 0; round < 50; round++) {
        for (int i = 0; i < n; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            val[i] = (int)((seed / 65536) % 2);
        }
        int sp = 0;
        stack_node[sp] = 0;
        stack_index[sp] = 0;
        sp++;
        int found = 0;
        while (sp > 0 && !found) {
            sp--;
            int node = stack_node[sp];
            int index = stack_index[sp];
            if (val[node] != arr[index]) continue;
            int is_leaf = left[node] == -1 && right[node] == -1;
            if (is_leaf) {
                if (index == 16) found = 1;
                continue;
            }
            if (index == 16) continue;
            if (left[node] != -1) {
                stack_node[sp] = left[node];
                stack_index[sp] = index + 1;
                sp++;
            }
            if (right[node] != -1) {
                stack_node[sp] = right[node];
                stack_index[sp] = index + 1;
                sp++;
            }
        }
        check = (check * 131 + found) % 1000000007;
    }
    printf("50 rounds of 100000 nodes: checksum %lld\n", check);
    return 0;
}
