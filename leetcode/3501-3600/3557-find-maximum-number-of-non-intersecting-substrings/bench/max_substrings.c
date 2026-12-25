// LeetCode #3557 bench -- C: the star
// arm (greedy by earliest finish, first
// occurrence since the last cut, reset
// on taking a substring) on 3000
// lowercase strings of length 2000
// generated in the loop from the LCG
// (seed 3557), each letter uniform in
// a..z. Generation is inside the timed
// region: 6000000 letters per run. The
// checksum folds in every answer as
// check = (check * 131 + got %
// 1000000007 + 1) % 1000000007.

#include <stdio.h>

static long long max_substrings(
        const char *word, long long n) {
    long long first[26];
    for (long long c = 0; c < 26; c++) {
        first[c] = -1;
    }
    long long count = 0;
    for (long long i = 0; i < n; i++) {
        long long c = word[i] - 'a';
        if (first[c] != -1
                && first[c] <= i - 3) {
            count += 1;
            for (long long k = 0; k < 26; k++) {
                first[k] = -1;
            }
        } else if (first[c] == -1) {
            first[c] = i;
        }
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3557;
    long long check = 0;
    static char s[2001];
    s[2000] = '\0';
    for (long long c = 0; c < 3000; c++) {
        for (long long i = 0; i < 2000; i++) {
            long long d = next_random(&seed) % 26;
            s[i] = (char)('a' + d);
        }
        long long got = max_substrings(s, 2000);
        check = (check * 131
            + got % 1000000007LL + 1)
            % 1000000007LL;
    }
    printf("3000 cases: checksum %lld\n", check);
    return 0;
}
