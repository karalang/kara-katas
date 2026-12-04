// LeetCode #3360 -- the bench in C, the ★ arm: the game played out, 10
// stones first and one fewer each turn, Alice winning when Bob is the
// one left unable to move.
#include <stdint.h>
#include <stdio.h>

#define COUNT 100000
#define PASSES 150

static int can_alice_win(int64_t n) {
    int64_t left = n;
    int64_t take = 10;
    int alice = 1;
    while (left >= take) {
        left -= take;
        take -= 1;
        alice = !alice;
    }
    return !alice;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 100000 random n from 1 to 50, the constraints' range, drawn once;
    // then 150 passes over all of them
    int64_t seed = 3360;
    static int64_t ns[COUNT];
    for (int i = 0; i < COUNT; i++) {
        ns[i] = 1 + next_random(&seed) % 50;
    }
    int64_t trues = 0;
    int64_t check = 0;
    for (int p = 0; p < PASSES; p++) {
        for (int i = 0; i < COUNT; i++) {
            int64_t got = can_alice_win(ns[i]) ? 1 : 0;
            trues += got;
            check = (check * 31 + got + ns[i]) % 1000000007;
        }
    }
    printf("%d passes over %d n: %lld true, checksum %lld\n", PASSES, COUNT, (long long)trues, (long long)check);
    return 0;
}
