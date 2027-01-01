/* Bench for LeetCode #3726: the star
 * arm on 100000 cases generated in
 * the loop, each a 15-digit n (first
 * digit 1..9, each later digit zero
 * with probability 1/4 in the draw,
 * else 1..9), from the LCG seeded
 * 3726 (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536), continuing across cases.
 * Each case runs the string filter:
 * render n, keep non-'0' characters,
 * parse back; generation is inside
 * the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * ((check * 131 + ans) % 1000000007 +
 * 1000000007) % 1000000007 and prints
 * "100000 cases: checksum N". */

#include <stdio.h>

static long long remove_zeros(long long n) {
    char buf[32];
    snprintf(buf, sizeof buf, "%lld", n);
    long long ans = 0;
    for (int i = 0; buf[i] != '\0'; i++) {
        if (buf[i] != '0')
            ans = ans * 10 + (buf[i] - '0');
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

static long long gen_n(long long digits,
        long long *seed) {
    long long n = 1 + next_random(seed) % 9;
    for (long long t = 1; t < digits; t++) {
        long long r = next_random(seed);
        long long d = 1 + r % 9;
        if (r % 4 == 0)
            d = 0;
        n = n * 10 + d;
    }
    return n;
}

int main(void) {
    long long seed = 3726;
    long long check = 0;
    for (int c = 0; c < 100000; c++) {
        long long n = gen_n(15, &seed);
        check = ((check * 131
            + remove_zeros(n))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("100000 cases: checksum %lld\n",
        check);
    return 0;
}
