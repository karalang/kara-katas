/* LeetCode #1794 bench -- C: the star arm (first/last-occurrence
 * long tables of 26 slots) on 50 rounds of two 200000-char
 * lowercase strings drawn from the LCG. String generation is inside
 * the timed program, as in every mirror. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long count_quadruples(const char *first, long n,
                             const char *second, long m) {
    long first_at[26], last_at[26];
    for (int slot = 0; slot < 26; slot++) {
        first_at[slot] = -1;
        last_at[slot] = -1;
    }
    for (long i = 0; i < n; i++) {
        int slot = first[i] - 'a';
        if (first_at[slot] < 0) first_at[slot] = i;
    }
    for (long i = 0; i < m; i++) {
        last_at[second[i] - 'a'] = i;
    }
    long best = 0, count = 0;
    for (int slot = 0; slot < 26; slot++) {
        if (first_at[slot] >= 0 && last_at[slot] >= 0) {
            long diff = first_at[slot] - last_at[slot];
            if (count == 0 || diff < best) {
                best = diff;
                count = 1;
            } else if (diff == best) {
                count++;
            }
        }
    }
    return count;
}

static char *random_string(long len, long long *seed) {
    char *s = malloc(len);
    for (long i = 0; i < len; i++) {
        *seed = (*seed * 1103515245 + 12345) % 2147483648;
        s[i] = (char)('a' + (*seed / 65536) % 26);
    }
    return s;
}

int main(void) {
    long long seed = 1794;
    long long check = 0;
    for (int round = 0; round < 50; round++) {
        char *first = random_string(200000, &seed);
        char *second = random_string(200000, &seed);
        check = (check * 131 + count_quadruples(first, 200000, second, 200000) + 2)
              % 1000000007;
        free(first);
        free(second);
    }
    printf("50 rounds of 200000 chars each: checksum %lld\n", check);
    return 0;
}
