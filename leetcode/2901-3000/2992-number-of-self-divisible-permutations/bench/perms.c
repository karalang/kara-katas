// LeetCode #2992: Number of Self-Divisible Permutations -- the bench
// twin of perms.kara: ★ over every n from 1 to 12, 3000 rounds.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define ROUNDS 3000

static int64_t gcd(int64_t a, int64_t b) { return b == 0 ? a : gcd(b, a % b); }

static int64_t self_divisible_permutation_count(int64_t n) {
    int64_t full = (int64_t)1 << n;
    int64_t *ways = calloc(full, sizeof(int64_t));
    ways[0] = 1;
    for (int64_t mask = 0; mask < full; mask++) {
        if (ways[mask] == 0) continue;
        int64_t place = __builtin_popcountll(mask) + 1;
        for (int64_t v = 1; v <= n; v++) {
            if ((mask & ((int64_t)1 << (v - 1))) == 0 && gcd(v, place) == 1) {
                ways[mask | ((int64_t)1 << (v - 1))] += ways[mask];
            }
        }
    }
    int64_t answer = ways[full - 1];
    free(ways);
    return answer;
}

int main(void) {
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int64_t n = 1; n <= 12; n++) {
            check = (check * 31 + self_divisible_permutation_count(n) + round) % 1000000007;
        }
    }
    printf("n from 1 to 12, %d rounds: checksum %lld\n", ROUNDS, (long long)check);
    return 0;
}
