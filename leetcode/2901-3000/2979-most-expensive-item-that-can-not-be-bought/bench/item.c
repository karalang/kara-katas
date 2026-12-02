// LeetCode #2979: Most Expensive Item That Can Not Be Bought -- the bench
// twin of item.kara: Sylvester's p * q - p - q, each call's pair chosen
// by the checksum so far.
#include <stdint.h>
#include <stdio.h>

#define CALLS 10000000

static int64_t most_expensive_item(int64_t prime_one, int64_t prime_two) {
    return prime_one * prime_two - prime_one - prime_two;
}

static char composite[10000];
static int64_t primes[10000];
static int64_t pa[40000], pb[40000];

int main(void) {
    int np = 0;
    for (int p = 2; p < 10000; p++)
        if (!composite[p]) {
            primes[np++] = p;
            for (int m = p * p; m < 10000; m += p) composite[m] = 1;
        }
    int64_t n = 0;
    for (int i = 0; i < np; i++)
        for (int j = 0; j < np; j++)
            if (primes[i] != primes[j] && primes[i] * primes[j] < 100000) {
                pa[n] = primes[i];
                pb[n] = primes[j];
                n++;
            }
    int64_t check = 0;
    for (int i = 0; i < CALLS; i++) {
        int64_t k = check % n;
        check = (check * 31 + most_expensive_item(pa[k], pb[k])) % 1000000007;
    }
    printf("%d calls over %lld pairs: checksum %lld\n", CALLS, (long long)n, (long long)check);
    return 0;
}
