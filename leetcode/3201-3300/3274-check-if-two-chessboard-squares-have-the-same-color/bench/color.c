// LeetCode #3274 -- the bench, in C, the same as color.kara: a square's
// colour is the parity of its file plus its rank, and two squares match
// when the parities do.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 4000000

static int64_t parity(const char *square) {
    return ((square[0] - 'a') + (square[1] - '1')) % 2;
}

static int check_two_chessboards(const char *coordinate1, const char *coordinate2) {
    return parity(coordinate1) == parity(coordinate2);
}

static int64_t seed = 3274;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 4000000 random pairs of the 64 squares, all drawn before any is
    // answered
    char squares[64][3];
    for (int i = 0; i < 64; i++) {
        squares[i][0] = (char)('a' + i / 8);
        squares[i][1] = (char)('1' + i % 8);
        squares[i][2] = 0;
    }
    int64_t *pairs = malloc(sizeof(int64_t) * 2 * COUNT);
    for (int64_t i = 0; i < COUNT; i++) {
        int64_t a = next_random() % 64;
        int64_t b = next_random() % 64;
        pairs[2 * i] = a;
        pairs[2 * i + 1] = b;
    }
    int64_t same = 0, check = 0;
    for (int64_t i = 0; i < COUNT; i++) {
        int64_t bit = check_two_chessboards(squares[pairs[2 * i]], squares[pairs[2 * i + 1]]) ? 1 : 0;
        same += bit;
        check = (check * 2 + bit) % 1000000007;
    }
    free(pairs);
    printf("4000000 random pairs: %lld the same colour, checksum %lld\n", (long long)same, (long long)check);
    return 0;
}
