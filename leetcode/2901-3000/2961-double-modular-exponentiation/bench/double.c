// LeetCode #2961: Double Modular Exponentiation -- C mirror of
// double.kara (★): ((a^b % 10)^c) % m by two square-and-multiply powers.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { COUNT = 10000, ROUNDS = 3, N = 100 };

static int64_t power_mod(int64_t base, int64_t exp, int64_t modulus) {
    int64_t result = 1 % modulus, b = base % modulus, e = exp;
    while (e > 0) {
        if (e % 2 == 1) result = result * b % modulus;
        b = b * b % modulus;
        e /= 2;
    }
    return result;
}

static int64_t get_good_indices(const int64_t (*variables)[4], int64_t n, int64_t target, int64_t *good) {
    int64_t k = 0;
    for (int64_t i = 0; i < n; i++)
        if (power_mod(power_mod(variables[i][0], variables[i][1], 10), variables[i][2], variables[i][3]) == target) good[k++] = i;
    return k;
}

static int64_t seed = 2961;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t (*variables)[4] = malloc((size_t)COUNT * N * sizeof *variables);
    int64_t *targets = malloc(COUNT * sizeof *targets);
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++)
            for (int p = 0; p < 4; p++) variables[(size_t)c * N + i][p] = 1 + next_random() % 1000;
        targets[c] = next_random() % 10;
    }
    int64_t good[N];
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            int64_t k = get_good_indices((const int64_t (*)[4])(variables + (size_t)c * N), N, targets[c], good);
            for (int64_t t = 0; t < k; t++) check = (check * 31 + good[t] + round) % 1000000007;
        }
    }
    printf("%d lists of 100 variables, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(variables);
    free(targets);
    return 0;
}
