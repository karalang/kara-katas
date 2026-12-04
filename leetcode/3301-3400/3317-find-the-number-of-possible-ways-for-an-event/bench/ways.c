// LeetCode #3317 -- the bench, in C, the same as ways.kara: used[j]
// counts the ways to send the performers so far to exactly j stages,
// picked in order; the next one joins one of the j or opens one of the
// x - j left, and the answer sums used[j] y^j.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static int64_t number_of_ways(int64_t n, int64_t x, int64_t y) {
    int64_t *used = calloc((size_t)x + 1, sizeof(int64_t));
    used[0] = 1;
    for (int64_t i = 0; i < n; i++) {
        for (int64_t j = x; j >= 1; j--) {
            used[j] = (used[j] * j + used[j - 1] * (x - j + 1)) % MOD;
        }
        used[0] = 0;
    }
    int64_t total = 0, power = 1;
    for (int64_t j = 1; j <= x; j++) {
        power = power * y % MOD;
        total = (total + used[j] * power) % MOD;
    }
    free(used);
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 80 events with n and x from 501 to 1000 and y from 1 to 1000, near
    // the constraints' most, all drawn before any is answered
    int64_t seed = 3317;
    int64_t events[80][3];
    for (int k = 0; k < 80; k++) {
        events[k][0] = 501 + next_random(&seed) % 500;
        events[k][1] = 501 + next_random(&seed) % 500;
        events[k][2] = 1 + next_random(&seed) % 1000;
    }
    int64_t check = 0;
    for (int k = 0; k < 80; k++) {
        check = (check * 31 + number_of_ways(events[k][0], events[k][1], events[k][2])) % 1000000007;
    }
    printf("80 events: checksum %lld\n", (long long)check);
    return 0;
}
