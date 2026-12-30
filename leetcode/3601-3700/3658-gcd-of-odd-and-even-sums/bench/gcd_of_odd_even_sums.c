/*
 * Bench for LeetCode #3658: the star
 * arm on 5000000 random n in 1..=1000
 * from the LCG seeded 3658 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536, n
 * = 1 + draw % 1000 -- continuing
 * across cases, so n varies over the
 * whole constraint range and no
 * implementation can specialize the
 * gcd to a constant. Each case forms
 * the closed forms n * n and n * (n +
 * 1) and takes their gcd; the work is
 * the generation step, the two
 * products, the gcd, and the sink
 * fold, the same for every
 * implementation. Generation is
 * inside the timed region for every
 * implementation. The sink folds
 * every answer as check = (check *
 * 131 + ans) % 1000000007 and prints
 * "5000000 cases: checksum N". C has
 * no i64 gcd in the standard library,
 * so the mirror runs Euclid's
 * algorithm by hand, the same
 * algorithm i64.gcd performs.
 */

#include <stdio.h>

typedef long long i64;

static i64 gcd(i64 a, i64 b) {
    while (b != 0) {
        i64 r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static i64 gcd_of_odd_even_sums(i64 n) {
    if (n < 1) return -1;
    return gcd(n * n, n * (n + 1));
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3658;
    i64 check = 0;
    for (i64 c = 0; c < 5000000; c++) {
        i64 n = 1 + next_random(&state) % 1000;
        i64 ans = gcd_of_odd_even_sums(n);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("5000000 cases: checksum %lld\n", check);
    return 0;
}
