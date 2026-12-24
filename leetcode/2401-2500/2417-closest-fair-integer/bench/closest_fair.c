/* LeetCode #2417 bench -- C: the star arm (constructive digit
   search) on 200000 random cases from the LCG, n in
   1..1000000000 (the full constraint range). The digits live in
   a fixed stack buffer where the others allocate a vector. */
#include <stdio.h>

static long long smallest_fair(long long len) {
    long long half = len / 2;
    long long value = 1;
    for (long long i = 0; i < half; i++) value *= 10;
    for (long long i = 0; i < half - 1; i++) value = value * 10 + 1;
    return value;
}

/* returns the built number, or -1 when no completion balances */
static long long build(const long long *digits, long long len, long long pos,
                       int tight, long long odds, long long evens,
                       long long value) {
    long long half = len / 2;
    if (odds > half || evens > half) return -1;
    if (pos == len) return odds == evens ? value : -1;
    long long start = tight ? digits[pos] : 0;
    for (long long d = start; d < 10; d++) {
        if (pos == 0 && d == 0) continue;
        long long found = build(digits, len, pos + 1,
                                tight && d == digits[pos],
                                odds + d % 2, evens + (1 - d % 2),
                                value * 10 + d);
        if (found >= 0) return found;
    }
    return -1;
}

static long long closest_fair(long long n) {
    long long digits[19];
    long long len = 0;
    long long t = n;
    while (t > 0) {
        digits[len++] = t % 10;
        t /= 10;
    }
    for (long long i = 0; i < len / 2; i++) {
        long long tmp = digits[i];
        digits[i] = digits[len - 1 - i];
        digits[len - 1 - i] = tmp;
    }
    if (len % 2 == 1) return smallest_fair(len + 1);
    long long found = build(digits, len, 0, 1, 0, 0, 0);
    return found >= 0 ? found : smallest_fair(len + 2);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2417;
    long long check = 0;
    for (int c = 0; c < 200000; c++) {
        long long n = 1 + next_random(&seed) % 1000000000;
        long long got = closest_fair(n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("200000 random cases: checksum %lld\n", check);
    return 0;
}
