/*
 * Bench for LeetCode #3696: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3696 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case is an
 * array of 100 words, the secondary constraint
 * ceiling, each word "b" when the draw is a
 * multiple of 8 and "a" otherwise, so about
 * twelve words in a hundred are "b", the
 * endpoints usually match, and the answer
 * shrinks in from 100 by the run of "a"s at the
 * nearer end (answers run from 57 to 100, with
 * 4357 of the 20000 answering the full 100).
 * Each case runs the two endpoint scans --
 * first index differing from the last word,
 * last index differing from the first -- and
 * takes the wider span; generation is inside
 * the timed region for every implementation.
 * The sink folds each answer with
 * fold(check, ans), where fold(check, v) =
 * (check * 131 + v) % 1000000007, and prints
 * "20000 cases: checksum N".
 *
 * The C mirror keeps the words as a byte
 * buffer of 'a' / 'b' -- the workload's words
 * are single lowercase letters -- where the
 * other mirrors build a Vec[String] /
 * []string of one-letter strings; the two
 * endpoint scans themselves are the same.
 */

#include <stdio.h>

typedef long long i64;

#define N 100

static char buf[N];

static i64 max_distance_words(i64 n) {
    if (n < 2) return 0;
    i64 best = 0;
    for (i64 i = 0; i < n; i++) {
        if (buf[i] != buf[n - 1]) {
            best = n - i;
            break;
        }
    }
    for (i64 j = n - 1; j >= 0; j--) {
        if (buf[j] != buf[0]) {
            if (j + 1 > best) best = j + 1;
            break;
        }
    }
    return best;
}

int main(void) {
    i64 state = 3696;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        for (i64 i = 0; i < N; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            buf[i] = ((state / 65536) % 8 == 0)
                ? 'b' : 'a';
        }
        i64 ans = max_distance_words(N);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}
