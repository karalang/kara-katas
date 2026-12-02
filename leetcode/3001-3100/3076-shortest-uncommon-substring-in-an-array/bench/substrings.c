// LeetCode #3076 bench -- the ★ arm: each word's substrings by length,
// shortest first, and at the first length where any is found in no
// other word, the smallest of those.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define WORD 21

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

/* answer[i] receives the answer for arr[i] */
static void shortest_substrings(char (*arr)[WORD], int n, char (*answer)[WORD]) {
    char piece[WORD];
    for (int i = 0; i < n; i++) {
        int len = (int)strlen(arr[i]);
        answer[i][0] = '\0';
        for (int length = 1; length <= len; length++) {
            for (int start = 0; start + length <= len; start++) {
                memcpy(piece, arr[i] + start, length);
                piece[length] = '\0';
                int elsewhere = 0;
                for (int j = 0; j < n && !elsewhere; j++)
                    if (j != i && strstr(arr[j], piece)) elsewhere = 1;
                if (!elsewhere && (answer[i][0] == '\0' || strcmp(piece, answer[i]) < 0))
                    memcpy(answer[i], piece, length + 1);
            }
            if (answer[i][0] != '\0') break;
        }
    }
}

int main(void) {
    int count = 100, size = 100, length = 20, rounds = 3;
    const char *letters = "abcd";
    long long seed = 3076;
    char (*cases)[WORD] = malloc(sizeof(char[WORD]) * count * size);
    char (*answer)[WORD] = malloc(sizeof(char[WORD]) * size);
    for (int c = 0; c < count; c++)
        for (int w = 0; w < size; w++) {
            for (int k = 0; k < length; k++) cases[c * size + w][k] = letters[next_random(&seed) % 4];
            cases[c * size + w][length] = '\0';
        }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++) {
            shortest_substrings(cases + c * size, size, answer);
            for (int w = 0; w < size; w++) {
                for (const char *p = answer[w]; *p; p++) check = (check * 131 + (unsigned char)*p) % 1000000007;
                check = (check * 131 + 1 + round) % 1000000007;
            }
        }
    printf("%d arrays of %d words of %d letters, %d rounds: checksum %lld\n", count, size, length, rounds, check);
    free(cases);
    free(answer);
    return 0;
}
