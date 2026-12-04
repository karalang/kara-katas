// LeetCode #3352 -- the bench in C, the ★ arm: the operations each count
// of 1 bits needs to reach 1, binomials by Pascal's rule, and a walk
// along the bits of s adding `C(rest, c - ones)` at each 1 for the counts
// c that reach 1 in fewer than k operations.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define CASES 80
#define L 800

static int64_t count_k_reducible_numbers(const char *s, int64_t n, int64_t k) {
    int64_t *steps = calloc(n + 1, sizeof(int64_t));
    for (int64_t c = 2; c <= n; c++) {
        steps[c] = steps[__builtin_popcountll(c)] + 1;
    }
    int64_t *choose = calloc((n + 1) * (n + 1), sizeof(int64_t));
    for (int64_t r = 0; r <= n; r++) {
        choose[r * (n + 1)] = 1;
        for (int64_t j = 1; j <= r; j++) {
            choose[r * (n + 1) + j] = (choose[(r - 1) * (n + 1) + j - 1] + choose[(r - 1) * (n + 1) + j]) % MOD;
        }
    }
    int64_t answer = 0;
    int64_t ones = 0;
    for (int64_t i = 0; i < n; i++) {
        if (s[i] == '1') {
            int64_t rest = n - 1 - i;
            for (int64_t c = ones > 1 ? ones : 1; c <= n; c++) {
                if (steps[c] < k && c - ones <= rest) {
                    answer = (answer + choose[rest * (n + 1) + c - ones]) % MOD;
                }
            }
            ones++;
        }
    }
    free(steps);
    free(choose);
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 80 strings of 800 digits, the constraints' most, all drawn before any
    // is answered: a 1 and then random digits, with k from 1 to 5 by turns
    int64_t seed = 3352;
    static char cases[CASES][L + 1];
    int64_t ks[CASES];
    for (int i = 0; i < CASES; i++) {
        cases[i][0] = '1';
        for (int j = 1; j < L; j++) {
            cases[i][j] = next_random(&seed) % 2 == 1 ? '1' : '0';
        }
        cases[i][L] = 0;
        ks[i] = 1 + i % 5;
    }
    int64_t total = 0;
    int64_t check = 0;
    for (int i = 0; i < CASES; i++) {
        int64_t got = count_k_reducible_numbers(cases[i], L, ks[i]);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("%d strings of 800 digits: sum %lld, checksum %lld\n", CASES, (long long)total, (long long)check);
    return 0;
}
