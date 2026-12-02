#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define N 20000

/* the pieces written to `out`, three values each; returns their count */
static int64_t split_painting(const int64_t (*segments)[3], int64_t n, int64_t *out) {
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++) if (segments[i][1] > top) top = segments[i][1];
    int64_t *delta = calloc(top + 1, sizeof(int64_t));
    char *cut = calloc(top + 1, 1);
    for (int64_t i = 0; i < n; i++) {
        delta[segments[i][0]] += segments[i][2];
        delta[segments[i][1]] -= segments[i][2];
        cut[segments[i][0]] = 1;
        cut[segments[i][1]] = 1;
    }
    int64_t pieces = 0, sum = 0, from = 0;
    for (int64_t x = 0; x <= top; x++) {
        if (!cut[x]) continue;
        if (sum > 0) {
            out[3 * pieces] = from; out[3 * pieces + 1] = x; out[3 * pieces + 2] = sum;
            pieces++;
        }
        sum += delta[x];
        from = x;
    }
    free(delta); free(cut);
    return pieces;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}
static int64_t two(int64_t *seed) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return a * 32768 + b;
}

int main(void) {
    int64_t seed = 1943;
    static int64_t paintings[10][N][3];
    for (int p = 0; p < 10; p++)
        for (int64_t i = 0; i < N; i++) {
            int64_t start = 1 + two(&seed) % 95000;
            int64_t end = start + 1 + two(&seed) % 5000;
            int64_t color = i * 50000 + 1 + two(&seed) % 50000;
            paintings[p][i][0] = start; paintings[p][i][1] = end; paintings[p][i][2] = color;
        }
    int64_t *out = malloc(sizeof(int64_t) * 3 * 2 * N);
    int64_t check = 0;
    for (int c = 0; c < 200; c++) {
        int64_t k = split_painting((const int64_t (*)[3])paintings[check % 10], N, out);
        for (int64_t i = 0; i < k; i++) check = (check * 31 + out[3 * i] + out[3 * i + 1] + out[3 * i + 2]) % 1000000007;
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    free(out);
    return 0;
}
