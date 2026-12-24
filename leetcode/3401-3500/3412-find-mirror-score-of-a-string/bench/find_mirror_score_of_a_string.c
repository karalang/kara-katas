// LeetCode #3412 bench -- C: the star arm (one stack of
// unmatched indices per letter; the closest unmatched
// mirror is the top of the mirror letter's stack) on 100
// queries from the LCG, each of length 100000 (the
// constraint maximum) over the full alphabet. The
// checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

static long long find_mirror_score(const unsigned char *s, long long n) {
    long long *stacks[26];
    long long sizes[26] = {0};
    long long caps[26] = {0};
    for (int k = 0; k < 26; k++) {
        stacks[k] = NULL;
    }
    long long score = 0;
    for (long long i = 0; i < n; i++) {
        long long c = s[i] - 'a';
        if (sizes[25 - c] > 0) {
            score += i - stacks[25 - c][--sizes[25 - c]];
        } else {
            if (sizes[c] == caps[c]) {
                caps[c] = caps[c] ? caps[c] * 2 : 64;
                stacks[c] = realloc(stacks[c],
                                     caps[c] * sizeof(long long));
            }
            stacks[c][sizes[c]++] = i;
        }
    }
    for (int k = 0; k < 26; k++) {
        free(stacks[k]);
    }
    return score;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3412;
    long long check = 0;
    unsigned char *s = malloc(100000);
    for (int q = 0; q < 100; q++) {
        for (int i = 0; i < 100000; i++) {
            s[i] = (unsigned char)('a' + next_random(&seed) % 26);
        }
        check = (check * 131 + find_mirror_score(s, 100000)) % 1000000007;
    }
    free(s);
    printf("100 queries: checksum %lld\n", check);
    return 0;
}
