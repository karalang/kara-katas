// LeetCode #3320 -- the bench in C, the ★ arm: a table by Bob's last
// creature and his lead over Alice, offset by n, `calloc`ed afresh each
// round as the ★ arm's is a fresh `Vec`; each state passes to the two
// creatures Bob may play next; at the end the states with a lead above 0
// are summed, modulo 10^9 + 7. 5 games of 1000 rounds.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t creature(char c) {
    return c == 'F' ? 0 : c == 'W' ? 1 : 2;
}

static int64_t point(int64_t bob, int64_t alice) {
    if (bob == alice) return 0;
    if (bob == (alice + 1) % 3) return 1;
    return -1;
}

static int64_t count_winning_sequences(const char *s, int64_t n) {
    const int64_t modulus = 1000000007;
    int64_t *alice = malloc(n * sizeof *alice);
    for (int64_t i = 0; i < n; i++) alice[i] = creature(s[i]);
    int64_t width = 2 * n + 1;
    int64_t *ways[3];
    for (int b = 0; b < 3; b++) ways[b] = calloc(width, sizeof(int64_t));
    for (int64_t b = 0; b < 3; b++) ways[b][n + point(b, alice[0])] = 1;
    for (int64_t i = 1; i < n; i++) {
        int64_t *next[3];
        for (int b = 0; b < 3; b++) next[b] = calloc(width, sizeof(int64_t));
        for (int64_t last = 0; last < 3; last++) {
            for (int64_t lead = 0; lead < width; lead++) {
                int64_t w = ways[last][lead];
                if (w == 0) continue;
                for (int64_t b = 0; b < 3; b++) {
                    if (b != last) {
                        int64_t to = lead + point(b, alice[i]);
                        next[b][to] = (next[b][to] + w) % modulus;
                    }
                }
            }
        }
        for (int b = 0; b < 3; b++) {
            free(ways[b]);
            ways[b] = next[b];
        }
    }
    int64_t total = 0;
    for (int b = 0; b < 3; b++) {
        for (int64_t lead = n + 1; lead < width; lead++) total = (total + ways[b][lead]) % modulus;
        free(ways[b]);
    }
    free(alice);
    return total;
}

static int64_t seed = 3320;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 5 games of 1000 rounds, the constraints' most, drawn at random, all
    // before any is answered
    enum { GAMES = 5, ROUNDS = 1000 };
    static char games[GAMES][ROUNDS + 1];
    const char letters[] = "FWE";
    for (int g = 0; g < GAMES; g++) {
        for (int i = 0; i < ROUNDS; i++) games[g][i] = letters[next_random() % 3];
        games[g][ROUNDS] = 0;
    }
    int64_t total = 0, check = 0;
    for (int g = 0; g < GAMES; g++) {
        int64_t ways = count_winning_sequences(games[g], ROUNDS);
        total += ways;
        check = (check * 31 + ways) % 1000000007;
    }
    printf("%d games of 1000 rounds: sum %lld, checksum %lld\n", GAMES, (long long)total,
           (long long)check);
    return 0;
}
