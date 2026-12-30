/*
 * Bench for LeetCode #3706: the star arm on 2000
 * cases generated in the loop. The LCG seeded
 * 3706 -- state = (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536 -- continues
 * across cases. Each case is 2000 copies of one
 * 32-character pool word with a single differing
 * pool word near the middle: pos = 900 + draw %
 * 201, then the differing word is pool[1 + draw
 * % 3]; the pool words differ only in their last
 * character, so every comparison scans the full
 * word. This is the hard shape for the star arm
 * -- the ends agree and the only differing word
 * is interior, so both inward scans run about
 * half the array instead of stopping at an end --
 * and the answer is max(pos + 1, 2000 - pos).
 * Generation is inside the timed region for
 * every implementation: each case fills its
 * array with the pool word 2000 times (C shares
 * the pool entries; Kara and Rust clone them
 * into owned strings), then assigns the
 * differing word. The sink folds each answer
 * with fold(check, ans), where fold(check, v) =
 * (check * 131 + v) % 1000000007 -- ans is at
 * most 2000, so the fold is exact in i64 -- and
 * prints "2000 cases: checksum N".
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

static i64 max_distance_unequal_words(
        const char **words, i64 n) {
    if (n < 2) return 0;
    if (strcmp(words[0], words[n - 1]) != 0)
        return n;
    i64 j = n - 1;
    while (j > 0
            && strcmp(words[j], words[0]) == 0)
        j--;
    if (j == 0) return 0;
    i64 i = 0;
    while (strcmp(words[i], words[n - 1]) == 0)
        i++;
    i64 left = j + 1;
    i64 right = n - i;
    return left > right ? left : right;
}

int main(void) {
    const char *pool[4] = {
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaac",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaad",
    };
    static const char *words[2000];
    i64 state = 3706;
    i64 check = 0;
    for (i64 c = 0; c < 2000; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 pos = 900 + (state / 65536) % 201;
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 diff = 1 + (state / 65536) % 3;
        for (i64 i = 0; i < 2000; i++)
            words[i] = pool[0];
        words[pos] = pool[diff];
        i64 ans = max_distance_unequal_words(
            words, 2000);
        check = (check * 131 + ans)
            % 1000000007LL;
    }
    printf("2000 cases: checksum %lld\n", check);
    return 0;
}
