// LeetCode #1898: Maximum Number of Removable Characters --
// the bench in C: the ★ arm over 100 calls on 20 strings of 10^5 random
// letters, each with a removal order of all but one place, built once,
// each call's case drawn from the checksum so far.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define P 2000

static bool keeps(const char *s, int64_t n, const char *p, int64_t pn, const int64_t *turn, int64_t k) {
    int64_t j = 0;
    for (int64_t i = 0; i < n; i++)
        if (j < pn && turn[i] >= k && s[i] == p[j])
            j++;
    return j == pn;
}

static int64_t maximum_removals(const char *s, int64_t n, const char *p, int64_t pn, const int64_t *removable, int64_t m) {
    int64_t *turn = malloc(n * sizeof *turn);
    for (int64_t i = 0; i < n; i++)
        turn[i] = m;
    for (int64_t i = 0; i < m; i++)
        turn[removable[i]] = i;
    int64_t lo = 0, hi = m;
    while (lo < hi) {
        int64_t mid = (lo + hi + 1) / 2;
        if (keeps(s, n, p, pn, turn, mid))
            lo = mid;
        else
            hi = mid - 1;
    }
    free(turn);
    return lo;
}

static int64_t seed = 1898;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char strings[20][N];
static char subs[20][P];
static int64_t orders[20][N];

int main(void) {
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < N; i++)
            strings[c][i] = (char)('a' + next_random() % 26);
        for (int i = 0; i < P; i++)
            subs[c][i] = strings[c][i * 50];
        for (int i = 0; i < N; i++)
            orders[c][i] = i;
        for (int64_t i = N - 1; i >= 1; i--) {
            int64_t j = next_random() % (i + 1);
            int64_t t = orders[c][i];
            orders[c][i] = orders[c][j];
            orders[c][j] = t;
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 100; call++) {
        int64_t c = (check * 7 + call) % 20;
        check = (check * 31 + maximum_removals(strings[c], N, subs[c], P, orders[c], N - 1)) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}
