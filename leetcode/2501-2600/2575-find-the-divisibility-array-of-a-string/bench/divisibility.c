/* LeetCode #2575: Find the Divisibility Array of a String -- the ★ arm's
 * running remainder, benched; mirrors divisibility.kara. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 100
#define N 5000

static int64_t seed = 2575;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

/* a fresh array of the n marks, as the other languages return */
static int64_t *divisibility_array(const char *word, int n, int64_t m) {
    int64_t *div = malloc(sizeof(int64_t) * n);
    int64_t rest = 0;
    for (int i = 0; i < n; i++) {
        rest = (rest * 10 + (word[i] - '0')) % m;
        div[i] = rest == 0 ? 1 : 0;
    }
    return div;
}

int main(void) {
    static char words[COUNT][N + 1];
    for (int a = 0; a < COUNT; a++) {
        for (int i = 0; i < N; i++) words[a][i] = (char)('0' + next_random() % 10);
        words[a][N] = 0;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++) {
            int64_t m = next_random() % 1000 + 1;
            int64_t *div = divisibility_array(words[(start + i) % COUNT], N, m);
            int64_t sum = 0;
            for (int j = 0; j < N; j++) sum += div[j] * (j + 1);
            free(div);
            check = (check * 31 + sum + pass) % 1000000007;
        }
    }
    printf("200 passes over 100 words of 5000 digits: checksum %lld\n", (long long)check);
    return 0;
}
