// LeetCode #3556 bench -- C: the star
// arm (enumerate substrings by growing
// the value, odd trial division, a
// small array as the set of distinct
// primes, sum the three largest) on
// 10000 digit strings of length 10
// generated in the loop from the LCG
// (seed 3556), each digit uniform in
// 0..9. Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 + got
// % 1000000007 + 1) % 1000000007.

#include <stdio.h>
#include <stdlib.h>

static int is_prime_trial(long long x) {
    if (x < 2) return 0;
    if (x % 2 == 0) return x == 2;
    for (long long d = 3; d * d <= x; d += 2) {
        if (x % d == 0) return 0;
    }
    return 1;
}

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long sum_of_largest_primes(
        const char *s, long long n) {
    long long primes[55];
    long long count = 0;
    for (long long i = 0; i < n; i++) {
        long long value = 0;
        for (long long j = i; j < n; j++) {
            value = value * 10 + (s[j] - '0');
            if (is_prime_trial(value)) {
                long long seen = 0;
                for (long long k = 0; k < count; k++) {
                    if (primes[k] == value) seen = 1;
                }
                if (!seen) primes[count++] = value;
            }
        }
    }
    qsort(primes, (size_t)count,
          sizeof(long long), cmp_ll);
    long long total = 0;
    for (long long k = 0; k < count && k < 3; k++) {
        total += primes[count - 1 - k];
    }
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3556;
    long long check = 0;
    char s[11];
    s[10] = '\0';
    for (long long c = 0; c < 10000; c++) {
        for (long long i = 0; i < 10; i++) {
            long long d = next_random(&seed) % 10;
            s[i] = (char)('0' + d);
        }
        long long got =
            sum_of_largest_primes(s, 10);
        check = (check * 131
            + got % 1000000007LL + 1)
            % 1000000007LL;
    }
    printf("10000 cases: checksum %lld\n", check);
    return 0;
}
