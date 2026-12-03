// LeetCode #3233 -- a number has exactly two proper divisors only when
// it is the square of a prime, 1 and the prime. So the answer is the
// size of the range less the primes p with l <= p * p <= r, found with
// a sieve of Eratosthenes up to the square root of r.
// O(sqrt(r) log log r)
// The root is found bit by bit, not through sqrt, since bench.sh links
// without libm.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t root(int64_t x) {
    int64_t k = 0;
    for (int64_t step = 1 << 16; step > 0; step /= 2)
        if ((k + step) * (k + step) <= x) k += step;
    return k;
}

static int64_t non_special_count(int64_t l, int64_t r) {
    int64_t top = root(r);
    bool *prime = malloc((size_t)(top + 1));
    memset(prime, 1, (size_t)(top + 1));
    int64_t special = 0;
    for (int64_t p = 2; p <= top; p++) {
        if (prime[p]) {
            if (p * p >= l) special++;
            for (int64_t m = p * p; m <= top; m += p) prime[m] = false;
        }
    }
    free(prime);
    return r - l + 1 - special;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 3233;
    int64_t ls[40], rs[40];
    for (int i = 0; i < 40; i++) {
        int64_t x = next_random(&seed);
        int64_t a = 1 + (x * 32768 + next_random(&seed)) % 1000000000;
        x = next_random(&seed);
        int64_t b = 1 + (x * 32768 + next_random(&seed)) % 1000000000;
        ls[i] = a < b ? a : b;
        rs[i] = a < b ? b : a;
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 70; round++) {
        for (int i = 0; i < 40; i++) {
            int64_t count = non_special_count(ls[i], rs[i]);
            total += count;
            check = (check * 31 + count % 1000003) % 1000000007;
        }
    }
    printf("40 ranges, 70 rounds: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
