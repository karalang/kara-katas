// LeetCode #3622 bench -- C: the star
// arm (one pass over the digits,
// accumulating digit sum and product
// side by side, then n % (sum + product)
// == 0) on 5000000 random n in
// 1..=1000000 from the LCG (seed 3622,
// two draws per case combined as
// (hi * 32768 + lo) % 1000000 + 1, since
// one draw is below 32768). Each case
// draws n, checks it, and folds the
// answer (1 for true, 0 for false) into
// the checksum. Generation is inside the
// timed region.
#include <stdio.h>

static int check_divisibility(long long n) {
    if (n <= 0)
        return 0;
    long long sum = 0;
    long long product = 1;
    long long x = n;
    while (x > 0) {
        long long d = x % 10;
        sum += d;
        product *= d;
        x /= 10;
    }
    return n % (sum + product) == 0;
}

static long long fold_check(long long check, int got) {
    return (check * 131 + (got ? 1 : 0)) % 1000000007;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long random_n(long long *seed) {
    long long hi = next_random(seed);
    long long lo = next_random(seed);
    return (hi * 32768 + lo) % 1000000 + 1;
}

int main(void) {
    long long seed = 3622;
    long long check = 0;
    for (int c = 0; c < 5000000; c++) {
        long long n = random_n(&seed);
        check = fold_check(check,
                           check_divisibility(n));
    }
    printf("5000000 random cases: checksum %lld\n",
           check);
    return 0;
}
