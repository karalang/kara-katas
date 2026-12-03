// LeetCode #3222 -- count the turns: a turn takes exactly one 75 and
// four 10s, the only way to make 115, so the game lasts min(x, y / 4)
// turns, and Alice, who moves first, wins when that count is odd. O(1)
// The name is returned as a fresh heap string, as the other languages'
// String is, and freed by the caller.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *losing_player(int64_t x, int64_t y) {
    int64_t turns = x < y / 4 ? x : y / 4;
    return strdup(turns % 2 == 1 ? "Alice" : "Bob");
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 3222;
    enum { GAMES = 100000 };
    static int64_t xs[GAMES], ys[GAMES];
    for (int g = 0; g < GAMES; g++) {
        xs[g] = 1 + next_random(&seed) % 100;
        ys[g] = 1 + next_random(&seed) % 100;
    }
    int64_t alice = 0, check = 0;
    for (int r = 0; r < 250; r++) {
        for (int g = 0; g < GAMES; g++) {
            char *name = losing_player(xs[g], ys[g]);
            if (strcmp(name, "Alice") == 0) alice++;
            check = (check * 31 + (int64_t)strlen(name)) % 1000000007;
            free(name);
        }
    }
    printf("100000 games, 250 rounds: Alice wins %lld, checksum %lld\n", (long long)alice, (long long)check);
    return 0;
}
