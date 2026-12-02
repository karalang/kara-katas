// LeetCode #2954: Count the Number of Infection Sequences -- C mirror of
// infect.kara (★): (healthy)! over each gap's size!, times 2^(size - 1)
// for each gap with sick on both sides, factorials tabled once.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define P 1000000007LL

static int64_t power(int64_t base, int64_t exp) {
    int64_t result = 1, b = base % P, e = exp;
    while (e > 0) {
        if (e % 2 == 1) result = result * b % P;
        b = b * b % P;
        e /= 2;
    }
    return result;
}

static int64_t number_of_sequence(int64_t n, const int64_t *sick, int64_t m) {
    int64_t *fact = malloc((n + 1) * sizeof *fact);
    int64_t *inv_fact = malloc((n + 1) * sizeof *inv_fact);
    fact[0] = 1;
    for (int64_t i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % P;
    inv_fact[n] = power(fact[n], P - 2);
    for (int64_t i = n; i >= 1; i--) inv_fact[i - 1] = inv_fact[i] * i % P;
    int64_t ways = fact[n - m];
    ways = ways * inv_fact[sick[0]] % P;
    ways = ways * inv_fact[n - 1 - sick[m - 1]] % P;
    for (int64_t t = 1; t < m; t++) {
        int64_t gap = sick[t] - sick[t - 1] - 1;
        if (gap > 0) ways = ways * inv_fact[gap] % P * power(2, gap - 1) % P;
    }
    free(fact);
    free(inv_fact);
    return ways;
}

static int64_t seed = 2954;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

enum { COUNT = 50, ROUNDS = 2, N = 100000 };

int main(void) {
    int64_t *sick[COUNT];
    int64_t m[COUNT];
    for (int c = 0; c < COUNT; c++) {
        sick[c] = malloc(N * sizeof(int64_t));
        m[c] = 0;
        for (int64_t i = 0; i < N; i++)
            if (next_random() % 50 == 0) sick[c][m[c]++] = i;
        if (m[c] == 0) sick[c][m[c]++] = 0;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + number_of_sequence(N, sick[c], m[c]) + round) % 1000000007;
    printf("%d rows of %d children, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    for (int c = 0; c < COUNT; c++) free(sick[c]);
    return 0;
}
