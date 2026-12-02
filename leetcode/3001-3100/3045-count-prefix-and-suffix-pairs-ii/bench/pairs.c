// LeetCode #3045 -- the bench twin of pairs.kara in C: the trie's edges
// kept in one open addressing table keyed by (node, front, back), its
// nodes' end counts in an array, both cleared for every list.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 10
#define SIZE 50000
#define ROUNDS 3
#define LONGEST 10
#define TABLE (1 << 21)

static int64_t edge_key[TABLE];
static int32_t edge_child[TABLE];
static int64_t ends[SIZE * LONGEST + 1];
static int32_t node_count;

static int32_t step(int32_t at, uint8_t front, uint8_t back) {
    int64_t key = ((int64_t)at << 16 | (int64_t)front << 8 | back) + 1;
    uint64_t slot = ((uint64_t)key * 0x9E3779B97F4A7C15ull) >> 43;
    while (edge_key[slot] != 0) {
        if (edge_key[slot] == key) return edge_child[slot];
        slot = (slot + 1) & (TABLE - 1);
    }
    edge_key[slot] = key;
    edge_child[slot] = node_count;
    ends[node_count] = 0;
    return node_count++;
}

static int64_t count_prefix_suffix_pairs(char words[SIZE][LONGEST + 1]) {
    memset(edge_key, 0, sizeof edge_key);
    node_count = 1;
    ends[0] = 0;
    int64_t count = 0;
    for (int i = 0; i < SIZE; i++) {
        const char *w = words[i];
        int n = (int)strlen(w);
        int32_t at = 0;
        for (int k = 0; k < n; k++) {
            at = step(at, (uint8_t)w[k], (uint8_t)w[n - 1 - k]);
            count += ends[at];
        }
        ends[at]++;
    }
    return count;
}

static int64_t seed = 3045;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    char (*cases)[SIZE][LONGEST + 1] = malloc(sizeof(char) * COUNT * SIZE * (LONGEST + 1));
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < SIZE; i++) {
            int64_t len = 1 + next_random() % LONGEST;
            for (int64_t k = 0; k < len; k++) cases[c][i][k] = next_random() % 4 == 0 ? 'b' : 'a';
            cases[c][i][len] = 0;
        }
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + count_prefix_suffix_pairs(cases[c]) + round) % 1000000007;
    printf("%d lists of %d words, %d rounds: checksum %lld\n", COUNT, SIZE, ROUNDS, (long long)check);
    free(cases);
    return 0;
}
