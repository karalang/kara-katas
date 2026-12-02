// LeetCode #3078 bench -- the ★ arm: every top-left corner in row-major
// order, each window checked cell by cell with two tables, letter to
// digit and digit to letter.
#include <stdio.h>
#include <stdlib.h>

#define SIZE 50
#define PH 4
#define PW 4

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static void find_pattern(long long board[SIZE][SIZE], char pattern[PH][PW + 1], long long at[2]) {
    for (int r = 0; r + PH <= SIZE; r++)
        for (int c = 0; c + PW <= SIZE; c++) {
            long long digit_of[26], letter_of[10];
            for (int x = 0; x < 26; x++) digit_of[x] = -1;
            for (int x = 0; x < 10; x++) letter_of[x] = -1;
            int fits = 1;
            for (int i = 0; i < PH; i++)
                for (int j = 0; j < PW; j++) {
                    long long d = board[r + i][c + j];
                    char p = pattern[i][j];
                    if (p >= '0' && p <= '9') {
                        fits = fits && (p - '0') == d;
                    } else {
                        int l = p - 'a';
                        if (digit_of[l] == -1 && letter_of[d] == -1) {
                            digit_of[l] = d;
                            letter_of[d] = l;
                        }
                        fits = fits && digit_of[l] == d && letter_of[d] == l;
                    }
                }
            if (fits) {
                at[0] = r;
                at[1] = c;
                return;
            }
        }
    at[0] = -1;
    at[1] = -1;
}

int main(void) {
    int count = 100, rounds = 10;
    const char *letters = "abcdefghij";
    long long seed = 3078;
    long long (*boards)[SIZE][SIZE] = malloc(sizeof(long long[SIZE][SIZE]) * count);
    char (*patterns)[PH][PW + 1] = malloc(sizeof(char[PH][PW + 1]) * count);
    for (int k = 0; k < count; k++) {
        for (int i = 0; i < SIZE; i++)
            for (int j = 0; j < SIZE; j++) boards[k][i][j] = next_random(&seed) % 10;
        for (int i = 0; i < PH; i++) {
            for (int j = 0; j < PW; j++) patterns[k][i][j] = letters[boards[k][SIZE - PH + i][SIZE - PW + j]];
            patterns[k][i][PW] = '\0';
        }
    }
    long long check = 0, at[2];
    for (int round = 0; round < rounds; round++)
        for (int k = 0; k < count; k++) {
            find_pattern(boards[k], patterns[k], at);
            check = (check * 31 + at[0] * 64 + at[1] + round) % 1000000007;
        }
    printf("%d boards of %d x %d, %d rounds: checksum %lld\n", count, SIZE, SIZE, rounds, check);
    free(boards);
    free(patterns);
    return 0;
}
