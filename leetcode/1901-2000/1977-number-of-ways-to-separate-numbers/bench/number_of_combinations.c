// LeetCode #1977 bench: ten strings of 1500 digits from 1 to 3 drawn once;
// then 20 calls of the ★ arm, each on the string the checksum so far picks.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL

// `lcp[i][j]`, the longest common prefix of the suffixes at `i` and `j`,
// compares two pieces of one length in one step; `upto[j][len]` counts the
// splits of the first `j` digits whose last piece has `len` digits or
// fewer. A piece of `len` digits ending at `j` follows any shorter piece,
// and one of the same length that is no larger
static int64_t number_of_combinations(const char *s) {
    int n = (int)strlen(s), w = n + 1;
    int32_t *lcp = calloc((size_t)w * w, sizeof(int32_t));
    for (int i = n - 1; i >= 0; i--)
        for (int j = n - 1; j > i; j--)
            if (s[i] == s[j]) lcp[i * w + j] = lcp[(i + 1) * w + j + 1] + 1;
    int64_t *upto = calloc((size_t)w * w, sizeof(int64_t));
    for (int j = 1; j <= n; j++) {
        for (int len = 1; len <= j; len++) {
            int i = j - len;
            int64_t ways = 0;
            if (s[i] != '0') {
                if (i == 0) {
                    ways = 1;
                } else {
                    ways = upto[i * w + (len - 1 < i ? len - 1 : i)];
                    if (len <= i) {
                        int k = i - len;
                        int same = lcp[k * w + i];
                        if (same >= len || s[k + same] < s[i + same])
                            ways = (ways + upto[i * w + len] - upto[i * w + len - 1] + MOD) % MOD;
                    }
                }
            }
            upto[j * w + len] = (upto[j * w + len - 1] + ways) % MOD;
        }
    }
    int64_t answer = upto[n * w + n];
    free(lcp);
    free(upto);
    return answer;
}

static int64_t seed = 1977;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static char nums[10][1501];
    for (int k = 0; k < 10; k++) {
        for (int i = 0; i < 1500; i++) nums[k][i] = (char)('1' + next_random() % 3);
        nums[k][1500] = 0;
    }
    int64_t check = 0;
    for (int c = 0; c < 20; c++) check = (check * 31 + number_of_combinations(nums[check % 10])) % MOD;
    printf("20 calls: checksum %lld\n", (long long)check);
    return 0;
}
