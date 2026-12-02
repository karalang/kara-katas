// LeetCode #3137 -- the ★ arm in C: n / k blocks less the count of the
// most frequent block. C has no map, so the blocks are tallied in an
// open-addressing table keyed by an owned copy of the block's text,
// hashed with FNV-1a and compared with memcmp.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t minimum_operations_to_make_k_periodic(const char *word, int64_t n, int64_t k) {
    int64_t blocks = n / k;
    int64_t cap = 1;
    while (cap < 2 * blocks) cap <<= 1;
    char **keys = calloc(cap, sizeof(char *));
    int64_t *counts = calloc(cap, sizeof(int64_t));
    int64_t best = 0;
    for (int64_t b = 0; b < blocks; b++) {
        const char *piece = word + b * k;
        uint64_t h = 1469598103934665603ULL;
        for (int64_t i = 0; i < k; i++) h = (h ^ (unsigned char)piece[i]) * 1099511628211ULL;
        uint64_t s = h & (cap - 1);
        while (keys[s] && memcmp(keys[s], piece, k) != 0) s = (s + 1) & (cap - 1);
        if (!keys[s]) {
            keys[s] = malloc(k);
            memcpy(keys[s], piece, k);
        }
        if (++counts[s] > best) best = counts[s];
    }
    for (int64_t s = 0; s < cap; s++) free(keys[s]);
    free(keys);
    free(counts);
    return blocks - best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static char *word(int64_t blocks, int64_t k, int64_t kinds, int64_t letters, int64_t *seed) {
    char *pool = malloc(kinds * k);
    for (int64_t p = 0; p < kinds; p++)
        for (int64_t i = 0; i < k; i++) pool[p * k + i] = (char)(97 + next_random(seed) % letters);
    char *out = malloc(blocks * k);
    for (int64_t b = 0; b < blocks; b++) memcpy(out + b * k, pool + (next_random(seed) % kinds) * k, k);
    free(pool);
    return out;
}

int main(void) {
    const int64_t ks[12] = {1, 2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100};
    int64_t seed = 3137;
    char *words[12];
    for (int w = 0; w < 12; w++) words[w] = word(100000 / ks[w], ks[w], 20, 3, &seed);
    int64_t check = 0;
    for (int r = 0; r < 120; r++)
        for (int w = 0; w < 12; w++)
            check = (check * 31 + minimum_operations_to_make_k_periodic(words[w], 100000 / ks[w] * ks[w], ks[w])) % 1000000007;
    printf("12 words of 100000 letters, 120 rounds: checksum %lld\n", (long long)check);
    for (int w = 0; w < 12; w++) free(words[w]);
    return 0;
}
