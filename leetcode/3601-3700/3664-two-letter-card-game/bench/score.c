/*
 * Bench for LeetCode #3664: the star arm on
 * 2000 decks of 100 cards generated in the
 * loop. The LCG seeded 3664 -- state = (state
 * * 1103515245 + 12345) % 2147483648 --
 * continues across decks; each deck draws x
 * uniform over 'a'..'j', then 100 cards with
 * both letters uniform over 'a'..'j', so
 * about a fifth of the cards are relevant and
 * the counting pass, the two ten-slot tables
 * and the wildcard-split loop all do real
 * work on every deck. Generation is inside
 * the timed region for every implementation.
 * The sink folds every answer as check =
 * (check * 131 + answer) % 1000000007 and
 * prints "2000 cases: checksum N". The C
 * mirror holds each deck in a fixed char
 * array on the stack instead of allocating
 * strings, and counts straight from the two
 * bytes; the counting itself is the same.
 */


#include <stdio.h>

typedef long long i64;

static i64 group_pairs(const i64 counts[10],
        i64 extra) {
    i64 total = extra;
    i64 biggest = extra;
    for (int i = 0; i < 10; i++) {
        total += counts[i];
        if (counts[i] > biggest) {
            biggest = counts[i];
        }
    }
    i64 half = total / 2;
    i64 rest = total - biggest;
    return half < rest ? half : rest;
}

static i64 score(const char cards[100][2],
        char x) {
    i64 left[10] = {0};
    i64 right[10] = {0};
    i64 both = 0;
    for (int i = 0; i < 100; i++) {
        char a = cards[i][0];
        char b = cards[i][1];
        if (a == x && b == x) {
            both += 1;
        } else if (a == x) {
            left[b - 'a'] += 1;
        } else if (b == x) {
            right[a - 'a'] += 1;
        }
    }
    i64 best = 0;
    for (i64 k = 0; k <= both; k++) {
        i64 total = group_pairs(left, k)
            + group_pairs(right, both - k);
        if (total > best) best = total;
    }
    return best;
}

int main(void) {
    i64 state = 3664;
    i64 check = 0;
    for (int c = 0; c < 2000; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        char x = (char)('a' + state % 10);
        char cards[100][2];
        for (int i = 0; i < 100; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            cards[i][0] =
                (char)('a' + state % 10);
            state = (state * 1103515245
                + 12345) % 2147483648;
            cards[i][1] =
                (char)('a' + state % 10);
        }
        i64 ans = score(cards, x);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("2000 cases: checksum %lld\n",
        check);
    return 0;
}
