// Mirror of swap.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 1000
#define LEN 100

static int64_t seed = 3216;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// a fresh copy of the digits and a fresh answer, like the Kara arm
static char *get_smallest_string(const char *s) {
    int64_t n = (int64_t)strlen(s);
    char *digits = malloc(n);
    memcpy(digits, s, n);
    for (int64_t i = 0; i < n - 1; i++) {
        int a = digits[i] - '0', b = digits[i + 1] - '0';
        if (a > b && a % 2 == b % 2) {
            char held = digits[i];
            digits[i] = digits[i + 1];
            digits[i + 1] = held;
            break;
        }
    }
    char *out = malloc(n + 1);
    memcpy(out, digits, n);
    out[n] = 0;
    free(digits);
    return out;
}

int main(void) {
    char *strings[COUNT];
    for (int t = 0; t < COUNT; t++) {
        int64_t width = 2 + next_random() % 9;
        int64_t low = next_random() % (11 - width);
        strings[t] = malloc(LEN + 1);
        for (int i = 0; i < LEN; i++) strings[t][i] = (char)('0' + low + next_random() % width);
        strings[t][LEN] = 0;
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 1200; r++) {
        for (int t = 0; t < COUNT; t++) {
            char *out = get_smallest_string(strings[t]);
            int64_t d = (unsigned char)out[(t + r) % 100];
            total += d;
            check = (check * 31 + d) % 1000000007;
            free(out);
        }
    }
    printf("1000 strings of 100 digits, 1200 rounds: digit sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < COUNT; t++) free(strings[t]);
    return 0;
}
