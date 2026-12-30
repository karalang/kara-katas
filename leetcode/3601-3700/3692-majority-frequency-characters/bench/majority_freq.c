/*
 * Bench for LeetCode #3692: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3692 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case is a
 * string of 100 lowercase letters, the
 * constraint ceiling, each letter 'a' +
 * draw % 26 after one LCG step, so each of
 * the 26 letters occurs about 4 times and the
 * majority group runs from 4 to 14 distinct
 * characters, about 7 on average. Each case
 * counts its letters into the 26-slot table,
 * builds the group-size table, picks the
 * majority group (most distinct, ties toward
 * larger k) and collects it sorted;
 * generation is inside the timed region for
 * every implementation. The sink folds each
 * result as fold(check, result length) then
 * fold(check, char code) per character, where
 * fold(check, v) = (check * 131 + v) %
 * 1000000007, and prints "20000 cases:
 * checksum N".
 *
 * The C mirror counts in a fixed 26-slot
 * table with the same overflow list for
 * characters outside a..z (empty on this
 * workload), where the other mirrors spell
 * the table their own way; the counting
 * itself is the same. Input and output are
 * byte buffers, since the workload is
 * lowercase ASCII.
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define N 100

static char buf[N];
static char out[N + 1];
static i64 counts[26];
static i64 groups[N + 1];
static int other_chars[N];
static i64 other_counts[N];

static i64 majority_freq(i64 n) {
    if (n == 0) return 0;
    memset(counts, 0, sizeof(counts));
    i64 other_len = 0;
    for (i64 i = 0; i < n; i++) {
        i64 idx = (i64)buf[i] - 'a';
        if (idx >= 0 && idx < 26) {
            counts[idx] += 1;
        } else {
            i64 j = 0;
            while (j < other_len
                    && other_chars[j]
                        != buf[i]) {
                j++;
            }
            if (j == other_len) {
                other_chars[other_len] =
                    buf[i];
                other_counts[other_len] = 0;
                other_len++;
            }
            other_counts[j] += 1;
        }
    }
    memset(groups, 0, sizeof(groups));
    for (i64 i = 0; i < 26; i++) {
        if (counts[i] > 0)
            groups[counts[i]] += 1;
    }
    for (i64 i = 0; i < other_len; i++)
        groups[other_counts[i]] += 1;
    i64 best_k = 0;
    i64 best_size = 0;
    for (i64 k = 1; k <= n; k++) {
        if (groups[k] > best_size
                || (groups[k] == best_size
                    && groups[k] > 0)) {
            best_size = groups[k];
            best_k = k;
        }
    }
    i64 m = 0;
    for (i64 i = 0; i < 26; i++) {
        if (counts[i] == best_k)
            out[m++] = (char)('a' + i);
    }
    for (i64 i = 0; i < other_len; i++) {
        if (other_counts[i] == best_k)
            out[m++] = (char)other_chars[i];
    }
    for (i64 i = 1; i < m; i++) {
        char c = out[i];
        i64 j = i - 1;
        while (j >= 0 && out[j] > c) {
            out[j + 1] = out[j];
            j--;
        }
        out[j + 1] = c;
    }
    return m;
}

int main(void) {
    i64 state = 3692;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        for (i64 i = 0; i < N; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            buf[i] = (char)('a'
                + (state / 65536) % 26);
        }
        i64 m = majority_freq(N);
        check = (check * 131 + m)
            % 1000000007;
        for (i64 i = 0; i < m; i++) {
            check = (check * 131
                + (i64)out[i]) % 1000000007;
        }
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}
