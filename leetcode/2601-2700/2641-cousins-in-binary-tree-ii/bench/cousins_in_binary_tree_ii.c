/* LeetCode #2641 bench -- C: the star arm (breadth-first
 * level sums with sibling/family sums, the queue a plain
 * array with a head index) on 100 rounds of 32767-slot
 * complete trees with values 1..9 from the LCG at seed
 * 2641, each round's length and every output slot
 * (shifted by one) folded into the checksum. Generation
 * is inside the timed region. */

#include <stdint.h>
#include <stdio.h>

#define N 32767

static int64_t level[N];
static int64_t out[N];
static int queue[N];

static void replace_value_in_tree(void) {
    for (int i = 0; i < N; i++) out[i] = level[i];
    if (level[0] == -1) return;
    out[0] = 0;
    int head = 0, tail = 0;
    queue[tail++] = 0;
    while (head < tail) {
        int level_end = tail;
        int64_t next_total = 0;
        for (int k = head; k < level_end; k++) {
            int p = queue[k];
            for (int c = 2 * p + 1; c <= 2 * p + 2; c++) {
                if (c < N && level[c] != -1) next_total += level[c];
            }
        }
        for (int k = head; k < level_end; k++) {
            int p = queue[k];
            int64_t family = 0;
            for (int c = 2 * p + 1; c <= 2 * p + 2; c++) {
                if (c < N && level[c] != -1) family += level[c];
            }
            for (int c = 2 * p + 1; c <= 2 * p + 2; c++) {
                if (c < N && level[c] != -1) {
                    out[c] = next_total - family;
                    queue[tail++] = c;
                }
            }
        }
        head = level_end;
    }
}

int main(void) {
    int64_t seed = 2641;
    int64_t check = 0;
    for (int round = 0; round < 100; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            level[i] = (seed / 65536) % 9 + 1;
        }
        replace_value_in_tree();
        check = (check * 131 + N) % 1000000007;
        for (int i = 0; i < N; i++) {
            check = (check * 131 + out[i] + 1) % 1000000007;
        }
    }
    printf("100 rounds of 32767 complete-tree: checksum %lld\n",
           (long long)check);
    return 0;
}
