// LeetCode #3460 bench -- C: the star arm (two
// pointers, one skip: matching letters advance both, the
// first mismatch spends the one removal on s[i], a second
// mismatch ends the prefix) on 500 random cases from the
// LCG: t is 6..10 blocks of 2000..4000 copies of one
// letter drawn from a..d, and s is t with one extra
// letter from a..d inserted at a random position, so the
// scan runs the full length of both strings. The checksum
// folds in each answer.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long longest_common_prefix(const char *s, long long n,
                                       const char *t, long long m) {
    long long i = 0, j = 0;
    int removed = 0;
    while (i < n && j < m) {
        if (s[i] == t[j]) {
            i++;
            j++;
        } else if (removed) {
            break;
        } else {
            removed = 1;
            i++;
        }
    }
    return j;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3460;
    long long check = 0;
    char *t = malloc(10 * 4000);
    char *s = malloc(10 * 4000 + 1);
    for (int c = 0; c < 500; c++) {
        long long blocks = 6 + next_random(&seed) % 5;
        long long m = 0;
        for (long long b = 0; b < blocks; b++) {
            long long letter = next_random(&seed) % 4;
            long long len = 2000 + next_random(&seed) % 2001;
            memset(t + m, (int)('a' + letter), (size_t)len);
            m += len;
        }
        long long pos = next_random(&seed) % (m + 1);
        long long ins = next_random(&seed) % 4;
        memcpy(s, t, (size_t)pos);
        s[pos] = (char)('a' + ins);
        memcpy(s + pos + 1, t + pos, (size_t)(m - pos));
        check = (check * 131 + longest_common_prefix(s, m + 1, t, m))
                % 1000000007;
    }
    free(s);
    free(t);
    printf("500 random cases: checksum %lld\n", check);
    return 0;
}
