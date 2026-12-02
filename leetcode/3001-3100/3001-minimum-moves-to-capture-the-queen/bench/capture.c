// LeetCode #3001: Minimum Moves to Capture The Queen -- the bench twin
// of capture.kara: 1 when the rook or the bishop reaches the queen now,
// unblocked by the other, else 2.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define ROUNDS 400

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }
static int64_t abs64(int64_t a) { return a < 0 ? -a : a; }

static bool between(int64_t a, int64_t m, int64_t b) { return min64(a, b) < m && m < max64(a, b); }

static int64_t min_moves_to_capture_the_queen(int64_t a, int64_t b, int64_t c, int64_t d, int64_t e, int64_t f) {
    bool rook = (a == e && !(c == a && between(b, d, f))) || (b == f && !(d == b && between(a, c, e)));
    bool bishop = abs64(c - e) == abs64(d - f) &&
                  !(abs64(a - c) == abs64(b - d) && abs64(a - e) == abs64(b - f) && between(c, a, e) && between(d, b, f));
    return rook || bishop ? 1 : 2;
}

int main(void) {
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int64_t rook = 0; rook < 64; rook++) {
            for (int64_t bishop = 0; bishop < 64; bishop++) {
                for (int64_t queen = 0; queen < 64; queen++) {
                    if (rook == bishop || rook == queen || bishop == queen) continue;
                    int64_t moves = min_moves_to_capture_the_queen(rook / 8 + 1, rook % 8 + 1, bishop / 8 + 1, bishop % 8 + 1, queen / 8 + 1, queen % 8 + 1);
                    check = (check * 31 + moves + round) % 1000000007;
                }
            }
        }
    }
    printf("249984 placements, %d rounds: checksum %lld\n", ROUNDS, (long long)check);
    return 0;
}
