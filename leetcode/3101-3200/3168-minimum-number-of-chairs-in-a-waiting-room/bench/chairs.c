// Mirror of chairs.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3168;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

#define COUNT 200000
#define N 50

static int64_t minimum_chairs(const char *s, int64_t n) {
    int64_t inside = 0;
    int64_t most = 0;
    for (int64_t i = 0; i < n; i++) {
        if (s[i] == 'E') {
            inside++;
            if (inside > most) most = inside;
        } else {
            inside--;
        }
    }
    return most;
}

int main(void) {
    static char strings[COUNT][N];
    for (int64_t t = 0; t < COUNT; t++) {
        int64_t leave = t % 100;
        int64_t inside = 0;
        for (int i = 0; i < N; i++) {
            if (inside > 0 && next_random() % 100 < leave) {
                strings[t][i] = 'L';
                inside--;
            } else {
                strings[t][i] = 'E';
                inside++;
            }
        }
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 4; r++) {
        for (int64_t t = 0; t < COUNT; t++) {
            int64_t chairs = minimum_chairs(strings[t], N);
            total += chairs;
            check = (check * 31 + chairs) % 1000000007;
        }
    }
    printf("200000 strings of 50 events, 4 rounds: %lld chairs, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}
