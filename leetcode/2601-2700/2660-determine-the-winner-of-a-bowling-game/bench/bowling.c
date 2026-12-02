// LeetCode #2660: Determine the Winner of a Bowling Game -- the ★ arm in
// C, benched: each turn doubled when either of the player's two turns
// before it was a strike, the totals compared, and the same workload as
// bowling.kara.

#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define N 200000

static int64_t seed = 2660;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t place(int64_t n) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % n;
}

static int64_t pins(void) {
    if (next_random() % 10 < 3) return 10;
    return next_random() % 10;
}

static int64_t score(const int64_t *p, int64_t n) {
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) {
        int doubled = (i >= 1 && p[i - 1] == 10) || (i >= 2 && p[i - 2] == 10);
        total += doubled ? 2 * p[i] : p[i];
    }
    return total;
}

static int64_t is_winner(const int64_t *p1, const int64_t *p2, int64_t n) {
    int64_t a = score(p1, n);
    int64_t b = score(p2, n);
    if (a > b) return 1;
    if (b > a) return 2;
    return 0;
}

int main(void) {
    static int64_t one[N], two[N];
    for (int64_t i = 0; i < N; i++) one[i] = pins();
    memcpy(two, one, sizeof one);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 150; pass++) {
        for (int k = 0; k < 10; k++) {
            int64_t i = place(N);
            one[i] = pins();
            int64_t j = place(N);
            two[j] = pins();
        }
        int64_t answer = is_winner(one, two, N);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    printf("150 passes over two games of 200000 turns: checksum %lld\n", (long long)check);
    return 0;
}
