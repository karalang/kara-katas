/*
 * Bench for LeetCode #3703: the star arm on
 * 2000 cases generated in the loop. The LCG
 * seeded 3703 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw = state /
 * 65536 -- continues across cases, and each
 * case draws 2000 characters one at a time
 * (draw % 2 == 0 gives '(', else ')', so
 * runs form naturally) with k = 3 fixed;
 * generation is inside the timed region for
 * every implementation. The sink folds each
 * answer string with fold_str: first
 * fold(check, len), then fold(acc, code)
 * for each character code in order, where
 * fold(check, v) = (check * 131 + v) %
 * 1000000007, and prints "2000 cases:
 * checksum N".
 *
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXLEN 2000

static char input[MAXLEN];
static char stack_char[MAXLEN];
static i64 stack_count[MAXLEN];
static char output[MAXLEN];

static i64 remove_substring(const char *s,
        i64 len, i64 k, char *out) {
    if (k <= 0) {
        memcpy(out, s, (size_t)len);
        return len;
    }
    i64 depth = 0;
    i64 i = 0;
    while (i < len) {
        char c = s[i];
        i64 count = 1;
        i++;
        while (i < len && s[i] == c) {
            count++;
            i++;
        }
        if (depth > 0
                && stack_char[depth - 1] == c) {
            stack_count[depth - 1] += count;
        } else {
            stack_char[depth] = c;
            stack_count[depth] = count;
            depth++;
        }
        int reducing = 1;
        while (reducing) {
            reducing = 0;
            if (depth >= 2) {
                i64 top = depth - 1;
                if (stack_char[top]
                        == stack_char[top - 1]) {
                    stack_count[top - 1] +=
                        stack_count[top];
                    depth--;
                    reducing = 1;
                } else if (stack_char[top - 1]
                            == '('
                        && stack_char[top] == ')'
                        && stack_count[top - 1]
                            >= k
                        && stack_count[top]
                            >= k) {
                    stack_count[top - 1] -= k;
                    stack_count[top] -= k;
                    if (stack_count[top - 1]
                            == 0) {
                        memmove(
                            &stack_char[top - 1],
                            &stack_char[top],
                            sizeof(char));
                        memmove(
                            &stack_count[top - 1],
                            &stack_count[top],
                            sizeof(i64));
                        depth--;
                    }
                    if (depth > 0
                            && stack_count[
                                depth - 1] == 0) {
                        depth--;
                    }
                    reducing = 1;
                }
            }
        }
    }
    i64 out_len = 0;
    for (i64 r = 0; r < depth; r++) {
        for (i64 t = 0; t < stack_count[r];
                t++) {
            out[out_len++] = stack_char[r];
        }
    }
    return out_len;
}

int main(void) {
    i64 state = 3703;
    i64 check = 0;
    for (i64 c = 0; c < 2000; c++) {
        for (i64 t = 0; t < 2000; t++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            input[t] =
                ((state / 65536) % 2 == 0)
                    ? '(' : ')';
        }
        i64 out_len = remove_substring(
            input, 2000, 3, output);
        check = (check * 131 + out_len) % MOD;
        for (i64 t = 0; t < out_len; t++) {
            check = (check * 131
                + (unsigned char)output[t])
                % MOD;
        }
    }
    printf("2000 cases: checksum %lld\n",
        check);
    return 0;
}
