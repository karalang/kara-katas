// LeetCode #3227 -- Alice wins exactly when there is a vowel. With none
// she cannot move. With an odd count she takes the whole string; with an
// even count she takes all but the last vowel, and whatever Bob then
// takes leaves a vowel for her to take with everything else. O(n)
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static bool does_alice_win(const char *s) {
    for (; *s; s++)
        if (strchr("aeiou", *s)) return true;
    return false;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const char *consonants = "bcdfghklmnprstxyz";
    const char *vowels = "aeiou";
    int64_t seed = 3227;
    char *strings[20];
    for (int r = 0; r < 20; r++) {
        int64_t at = -1;
        if (next_random(&seed) % 2 == 0) {
            int64_t a = next_random(&seed);
            at = (a * 32768 + next_random(&seed)) % 100000;
        }
        char *s = malloc(100001);
        for (int i = 0; i < 100000; i++) s[i] = i == at ? vowels[next_random(&seed) % 5] : consonants[next_random(&seed) % 17];
        s[100000] = 0;
        strings[r] = s;
    }
    int64_t wins = 0, check = 0;
    for (int round = 0; round < 100; round++) {
        for (int i = 0; i < 20; i++) {
            bool won = does_alice_win(strings[i]);
            if (won) wins++;
            check = (check * 31 + (won ? i + 1 : 0)) % 1000000007;
        }
    }
    printf("20 strings of 100000 letters, 100 rounds: Alice wins %lld, checksum %lld\n", (long long)wins, (long long)check);
    for (int i = 0; i < 20; i++) free(strings[i]);
    return 0;
}
