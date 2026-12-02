// LeetCode #3083 bench -- the ★ arm: the two-letter pieces in a set,
// and true when any piece's mirror is there too. C has no set, so the
// pieces go into a small open-addressing hash set keyed by the pair.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SLOTS 2048

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

typedef struct {
    int keys[SLOTS];
    int used[SLOTS];
    int order[SLOTS];
    int size;
} PairSet;

static unsigned slot_of(int key) { return ((unsigned)key * 2654435761u) >> 21; }

static void set_insert(PairSet *set, int key) {
    unsigned i = slot_of(key) & (SLOTS - 1);
    while (set->used[i]) {
        if (set->keys[i] == key) return;
        i = (i + 1) & (SLOTS - 1);
    }
    set->used[i] = 1;
    set->keys[i] = key;
    set->order[set->size++] = key;
}

static int set_contains(const PairSet *set, int key) {
    unsigned i = slot_of(key) & (SLOTS - 1);
    while (set->used[i]) {
        if (set->keys[i] == key) return 1;
        i = (i + 1) & (SLOTS - 1);
    }
    return 0;
}

static int is_substring_present(const char *s, int n, PairSet *set) {
    memset(set, 0, sizeof(PairSet));
    for (int i = 1; i < n; i++) set_insert(set, (unsigned char)s[i - 1] * 256 + (unsigned char)s[i]);
    for (int p = 0; p < set->size; p++) {
        int key = set->order[p];
        if (set_contains(set, (key % 256) * 256 + key / 256)) return 1;
    }
    return 0;
}

int main(void) {
    int count = 100, size = 100000, rounds = 2;
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    long long seed = 3083;
    char *cases = malloc((size_t)count * size);
    PairSet *set = malloc(sizeof(PairSet));
    for (int c = 0; c < count; c++)
        for (int i = 0; i < size; i++)
            cases[(size_t)c * size + i] = c % 2 == 0 ? letters[i % 26] : letters[next_random(&seed) % 26];
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + is_substring_present(cases + (size_t)c * size, size, set) + 1 + round) % 1000000007;
    printf("%d strings of %d letters, %d rounds: checksum %lld\n", count, size, rounds, check);
    free(cases);
    free(set);
    return 0;
}
