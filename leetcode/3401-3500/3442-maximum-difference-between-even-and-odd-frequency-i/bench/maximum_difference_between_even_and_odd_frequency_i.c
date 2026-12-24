// LeetCode #3442 bench -- C: the star arm (fixed
// frequency table plus max-odd/min-even scan) on
// 200000 random strings
// from the LCG, built from per-letter counts over the
// first k letters (k in 2..8): 'a' odd 1..9, 'b' even
// 2..10, later letters 0..9 -- the harness generation
// scaled up, so both parities are always present. The
// checksum folds in each answer (which can be
// negative) as ((check * 131 + got) % 1000000007 +
// 1000000007) % 1000000007.
#include <stdio.h>

static long long max_difference(const char *s, long long n) {
    long long freq[26] = {0};
    for (long long i = 0; i < n; i++) {
        freq[s[i] - 'a']++;
    }
    long long max_odd = 0;
    long long min_even = 0;
    for (int i = 0; i < 26; i++) {
        if (freq[i] % 2 == 1 && freq[i] > max_odd) {
            max_odd = freq[i];
        }
        if (freq[i] > 0 && freq[i] % 2 == 0 && (min_even == 0 || freq[i] < min_even)) {
            min_even = freq[i];
        }
    }
    if (max_odd == 0 || min_even == 0) {
        return 0;
    }
    return max_odd - min_even;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3442;
    long long check = 0;
    char s[128];
    for (int c = 0; c < 200000; c++) {
        long long k = 2 + next_random(&seed) % 7;
        long long n = 0;
        for (long long i = 0; i < k; i++) {
            long long r = next_random(&seed);
            long long count;
            if (i == 0) {
                count = 1 + 2 * (r % 5);
            } else if (i == 1) {
                count = 2 + 2 * (r % 5);
            } else {
                count = r % 10;
            }
            for (long long j = 0; j < count; j++) {
                s[n++] = (char)('a' + i);
            }
        }
        long long got = max_difference(s, n);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    printf("200000 random cases: checksum %lld\n", check);
    return 0;
}
