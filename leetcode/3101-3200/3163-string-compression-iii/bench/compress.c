// Mirror of compress.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 3163;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

#define N 200000

// writes the compressed text into comp (room for 2 n bytes, allocated per
// word as the other languages' strings are) and returns its length
static int64_t compressed_string(const char *word, int64_t n, char *comp) {
    int64_t len = 0;
    int64_t i = 0;
    while (i < n) {
        char c = word[i];
        int64_t run = 1;
        while (run < 9 && i + run < n && word[i + run] == c) {
            run++;
        }
        comp[len++] = (char)('0' + run);
        comp[len++] = c;
        i += run;
    }
    return len;
}

int main(void) {
    static char words[24][N];
    for (int64_t w = 0; w < 24; w++) {
        int64_t letters = 1 + (w * 5) % 26;
        int64_t stay = (w * 37) % 96;
        int64_t c = 0;
        for (int64_t k = 0; k < N; k++) {
            if (next_random() % 100 >= stay) {
                c = next_random() % letters;
            }
            words[w][k] = (char)('a' + c);
        }
    }
    int64_t total = 0;
    int64_t check = 0;
    for (int r = 0; r < 3; r++) {
        for (int w = 0; w < 24; w++) {
            char *comp = malloc(2 * N);
            int64_t n = compressed_string(words[w], N, comp);
            total += n;
            check = (check * 31 + n + (unsigned char)comp[0] + (unsigned char)comp[n / 2] +
                     (unsigned char)comp[n - 1]) % 1000000007;
            free(comp);
        }
    }
    printf("24 words of 200000 letters, 3 rounds: %lld characters, checksum %lld\n",
           (long long)total, (long long)check);
    return 0;
}
