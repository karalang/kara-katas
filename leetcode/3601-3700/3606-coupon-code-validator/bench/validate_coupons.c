/*
 * Bench for LeetCode #3606: the star
 * arm on 16 cases generated in the
 * loop. Each case has n = 20000
 * coupons drawn from the LCG seeded
 * 3606 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw = state
 * / 65536 -- continuing across cases.
 * Per coupon: code length 4 + draw %
 * 9, then that many characters from
 * the 64-char alphabet A-Za-z0-9_@
 * (so about one code in eight
 * contains '@' and is invalid),
 * business line options[draw % 6]
 * over the four valid lines plus
 * "invalid" and "Electronics", and
 * active exactly when draw % 4 != 0.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds each result as in
 * the harness -- result length, then
 * per code its length and char codes,
 * fold(check, v) = (check * 131 + v)
 * % 1000000007 -- and prints "16
 * cases: checksum N".
 */

#include <stdio.h>
#include <string.h>
#include <stdlib.h>

typedef long long i64;

#define N 20000
#define CASES 16

static const char ALPHABET[] =
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_@";
static const char *OPTIONS[6] = {
    "electronics", "grocery", "pharmacy",
    "restaurant", "invalid", "Electronics"};

static char codes[N][13];
static const char *lines[N];
static int active[N];

typedef struct {
    int rank;
    int idx;
} Pair;

static Pair pairs[N];

static int star_rank(const char *line) {
    if (strcmp(line, "electronics") == 0)
        return 0;
    if (strcmp(line, "grocery") == 0)
        return 1;
    if (strcmp(line, "pharmacy") == 0)
        return 2;
    if (strcmp(line, "restaurant") == 0)
        return 3;
    return -1;
}

static int star_valid_code(const char *code) {
    if (code[0] == '\0') return 0;
    for (const char *p = code; *p; p++) {
        char ch = *p;
        int ok = (ch >= 'a' && ch <= 'z')
            || (ch >= 'A' && ch <= 'Z')
            || (ch >= '0' && ch <= '9')
            || ch == '_';
        if (!ok) return 0;
    }
    return 1;
}

static int pair_cmp(const void *a,
                    const void *b) {
    const Pair *pa = (const Pair *)a;
    const Pair *pb = (const Pair *)b;
    if (pa->rank != pb->rank)
        return pa->rank - pb->rank;
    return strcmp(codes[pa->idx],
                  codes[pb->idx]);
}

static i64 fold(i64 check, i64 val) {
    return (check * 131 + val) % 1000000007;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3606;
    i64 check = 0;
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < N; i++) {
            i64 len = 4 + next_random(&state) % 9;
            for (i64 j = 0; j < len; j++) {
                codes[i][j] = ALPHABET[
                    next_random(&state) % 64];
            }
            codes[i][len] = '\0';
            lines[i] = OPTIONS[
                next_random(&state) % 6];
            active[i] =
                next_random(&state) % 4 != 0;
        }
        int m = 0;
        for (int i = 0; i < N; i++) {
            int rank = star_rank(lines[i]);
            if (active[i] && rank >= 0
                    && star_valid_code(
                        codes[i])) {
                pairs[m].rank = rank;
                pairs[m].idx = i;
                m++;
            }
        }
        qsort(pairs, m, sizeof(Pair), pair_cmp);
        check = fold(check, m);
        for (int i = 0; i < m; i++) {
            const char *code =
                codes[pairs[i].idx];
            check = fold(check,
                         (i64)strlen(code));
            for (const unsigned char *p =
                     (const unsigned char *)code;
                 *p; p++) {
                check = fold(check, *p);
            }
        }
    }
    printf("16 cases: checksum %lld\n", check);
    return 0;
}
