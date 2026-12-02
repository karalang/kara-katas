// LeetCode #1963 bench: four strings of 10^6 brackets, half of each in a
// random order, drawn once; then 300 calls of the ★ arm, each on the string
// the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long min_swaps(const char *s) {
    // brackets matched greedily as they come; the closing ones left
    // unmatched, `m` of them, face `m` unmatched opening ones after them,
    // and one swap of the first such pair fixes two of each
    long long open = 0, unmatched = 0;
    for (const char *p = s; *p; p++) {
        if (*p == '[') {
            open++;
        } else if (open > 0) {
            open--;
        } else {
            unmatched++;
        }
    }
    return (unmatched + 1) / 2;
}

static long long seed = 1963;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char *random_brackets(long long n) {
    char *c = malloc(n + 1);
    for (long long i = 0; i < n; i++) c[i] = i < n / 2 ? '[' : ']';
    for (long long i = n - 1; i >= 1; i--) {
        long long j = next_random() % (i + 1);
        char t = c[i]; c[i] = c[j]; c[j] = t;
    }
    c[n] = 0;
    return c;
}

int main(void) {
    char *strings[4];
    for (int k = 0; k < 4; k++) strings[k] = random_brackets(1000000);
    long long check = 0;
    for (int r = 0; r < 300; r++) {
        long long m = min_swaps(strings[check % 4]);
        check = (check * 31 + m) % 1000000007;
    }
    printf("300 calls: checksum %lld\n", check);
    for (int k = 0; k < 4; k++) free(strings[k]);
    return 0;
}
