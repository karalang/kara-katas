// Mirror of encrypted.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 1000
#define LEN 100

static int64_t seed = 3210;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// a fresh copy of the characters and a fresh answer, like the Kara arm
static char *get_encrypted_string(const char *s, int64_t k) {
    int64_t n = (int64_t)strlen(s);
    char *chars = malloc(n);
    memcpy(chars, s, n);
    char *out = malloc(n + 1);
    for (int64_t i = 0; i < n; i++) out[i] = chars[(i + k) % n];
    out[n] = 0;
    free(chars);
    return out;
}

int main(void) {
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    char *strings[COUNT];
    int64_t ks[COUNT];
    for (int t = 0; t < COUNT; t++) {
        strings[t] = malloc(LEN + 1);
        for (int i = 0; i < LEN; i++) strings[t][i] = alphabet[next_random() % 26];
        strings[t][LEN] = 0;
        ks[t] = 1 + next_random() % 10000;
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 500; round++) {
        for (int t = 0; t < COUNT; t++) {
            char *out = get_encrypted_string(strings[t], ks[t]);
            int64_t d = (unsigned char)out[t % 100];
            total += d;
            check = (check * 31 + d) % 1000000007;
            free(out);
        }
    }
    printf("1000 strings of 100 letters, 500 rounds: letter sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < COUNT; t++) free(strings[t]);
    return 0;
}
