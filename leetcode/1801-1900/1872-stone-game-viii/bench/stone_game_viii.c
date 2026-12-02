// LeetCode #1872: Stone Game VIII -- the bench in C: the same ★ algorithm
// and workload as stone_game_viii.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 1872;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t stone_game_viii(const int64_t *stones, int64_t n) {
    int64_t *prefix = malloc(n * sizeof(int64_t));
    memcpy(prefix, stones, n * sizeof(int64_t));
    for (int64_t i = 1; i < n; i++) prefix[i] += prefix[i - 1];
    int64_t best = prefix[n - 1];
    for (int64_t i = n - 2; i >= 1; i--) {
        int64_t here = prefix[i] - best;
        if (here > best) best = here;
    }
    free(prefix);
    return best;
}

int main(void) {
    static int64_t lists[200][10000];
    for (int k = 0; k < 200; k++)
        for (int i = 0; i < 10000; i++) lists[k][i] = next_random() % 20001 - 10000;
    int64_t check = 0;
    for (int64_t call = 0; call < 10000; call++) {
        int64_t diff = stone_game_viii(lists[(check * 7 + call) % 200], 10000);
        check = ((check * 31 + diff) % 1000000007 + 1000000007) % 1000000007;
    }
    printf("10000 calls: checksum %lld\n", (long long)check);
    return 0;
}
