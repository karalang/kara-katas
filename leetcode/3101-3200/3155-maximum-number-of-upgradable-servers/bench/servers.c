// LeetCode #3155 -- the ★ arm in C: x upgrades fit exactly when
// x (upgrade + sell) <= money + count sell, so the most is that quotient,
// and never more than the servers there are.
#include <stdint.h>
#include <stdio.h>

#define N 100000

static void max_upgrades(const int64_t *count, const int64_t *upgrade, const int64_t *sell, const int64_t *money, int n, int64_t *out) {
    for (int i = 0; i < n; i++) {
        int64_t fits = (money[i] + count[i] * sell[i]) / (upgrade[i] + sell[i]);
        out[i] = fits < count[i] ? fits : count[i];
    }
}

static int64_t seed = 3155;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void draw(int64_t *v, int n, int64_t top) {
    for (int i = 0; i < n; i++) {
        int64_t a = next_random();
        int64_t b = next_random();
        v[i] = 1 + (a * 32768 + b) % top;
    }
}

int main(void) {
    static int64_t cases[4][4][N];
    static int64_t out[N];
    static const int64_t tops[4] = {100000, 10000, 1000, 100};
    for (int c = 0; c < 4; c++)
        for (int k = 0; k < 4; k++) draw(cases[c][k], N, tops[c]);
    int64_t total = 0, check = 0;
    for (int r = 0; r < 30; r++) {
        for (int c = 0; c < 4; c++) {
            max_upgrades(cases[c][0], cases[c][1], cases[c][2], cases[c][3], N, out);
            for (int i = 0; i < N; i++) {
                total += out[i];
                check = (check * 31 + out[i]) % 1000000007;
            }
        }
    }
    printf("4 sets of 100000 centres, 30 rounds: %lld upgrades, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
