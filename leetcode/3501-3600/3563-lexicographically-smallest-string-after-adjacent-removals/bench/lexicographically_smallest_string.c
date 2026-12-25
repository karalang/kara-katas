// LeetCode #3563 bench -- C: the
// star arm (deletable-interval table
// plus suffix DP) on 40 random
// strings of length 250 (the
// constraint maximum) over 'a'..'z'
// generated in the loop from the LCG
// (seed 3563): 250 letters per case,
// each draw % 26. Generation is
// inside the timed region; per case
// the deletable table scans a partner
// for each of ~31k even-length
// intervals, so the table dominates.
// The checksum folds in every answer
// as check = (check * 131 + length)
// % 1000000007, then per letter
// check = (check * 131 + (letter -
// 'a' + 1)) % 1000000007.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int consecutive(long long x, long long y) {
    long long d = x > y ? x - y : y - x;
    return d == 1 || d == 25;
}

static char *lexicographically_smallest_string(
        const char *s) {
    long long n = (long long)strlen(s);
    long long w = n + 1;
    long long *vals = malloc(
        sizeof(long long) * (size_t)(n > 0 ? n : 1));
    for (long long i = 0; i < n; i++) {
        vals[i] = s[i] - 'a';
    }
    unsigned char *dele = calloc(
        (size_t)(w * w), 1);
    for (long long i = 0; i < w; i++) {
        dele[i * w + i] = 1;
    }
    for (long long len = 2; len <= n; len += 2) {
        for (long long i = 0; i + len <= n; i++) {
            long long j = i + len;
            for (long long k = i + 1; k < j;
                    k += 2) {
                if (dele[(i + 1) * w + k]
                        && dele[(k + 1) * w + j]
                        && consecutive(
                            vals[i], vals[k])) {
                    dele[i * w + j] = 1;
                    break;
                }
            }
        }
    }
    char **best = malloc(
        sizeof(char *) * (size_t)w);
    best[n] = malloc(1);
    best[n][0] = '\0';
    for (long long i = n - 1; i >= 0; i--) {
        size_t cur_len = strlen(best[i + 1]) + 1;
        char *cur = malloc(cur_len + 1);
        cur[0] = s[i];
        strcpy(cur + 1, best[i + 1]);
        for (long long j = i + 2; j <= n;
                j += 2) {
            if (dele[i * w + j]
                    && strcmp(best[j], cur) < 0) {
                free(cur);
                cur = malloc(strlen(best[j]) + 1);
                strcpy(cur, best[j]);
            }
        }
        best[i] = cur;
    }
    char *answer = best[0];
    for (long long i = 1; i < w; i++) {
        free(best[i]);
    }
    free(best);
    free(dele);
    free(vals);
    return answer;
}

static long long fold_check(long long check,
        const char *got) {
    check = (check * 131
        + (long long)strlen(got)) % 1000000007LL;
    for (const char *p = got; *p; p++) {
        check = (check * 131 + (*p - 'a' + 1))
            % 1000000007LL;
    }
    return check;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3563;
    long long check = 0;
    for (long long c = 0; c < 40; c++) {
        char s[251];
        for (long long i = 0; i < 250; i++) {
            s[i] = (char)('a'
                + next_random(&seed) % 26);
        }
        s[250] = '\0';
        char *got =
            lexicographically_smallest_string(s);
        check = fold_check(check, got);
        free(got);
    }
    printf("40 cases: checksum %lld\n", check);
    return 0;
}
