/*
 * Bench for LeetCode #3662: the star arm
 * on 120 cases generated in the loop. Each
 * case is a string of n = 25000 lowercase
 * letters drawn from the LCG seeded 3662
 * -- state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536 --
 * continuing across cases. The first draw
 * of a case sets k to 950 or 1000 by its
 * parity; each letter is then 'a' + draw %
 * 26, so each of the 26 letters occurs
 * about 962 times and roughly half of them
 * fall below either threshold: kept
 * results run from 4645 to all 25000
 * characters, about 15676 on average, and
 * every case counts all 25000 letters and
 * builds its result, so no case exits
 * early. The work is the two passes over
 * the string -- counting into the 26-slot
 * table, then filtering into the output --
 * on top of the same generation loop every
 * implementation runs. Generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * result as fold(check, result length)
 * then fold(check, char code) per
 * character, where fold(check, v) = (check
 * * 131 + v) % 1000000007, and prints "120
 * cases: checksum N".
 *
 * The C mirror counts in a fixed
 * 26-slot table with the same overflow
 * list for characters outside a..z
 * (empty on this workload), where the
 * other mirrors spell the table their
 * own way; the counting itself is the
 * same. Input and output are byte
 * buffers, since the workload is
 * lowercase ASCII.
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define N 25000

static char buf[N];
static char out[N];
static i64 counts[26];
static int other_chars[N];
static i64 other_counts[N];

static i64 filter_characters(i64 n, i64 k) {
    if (k <= 1) return 0;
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
    i64 m = 0;
    for (i64 i = 0; i < n; i++) {
        i64 idx = (i64)buf[i] - 'a';
        i64 copies;
        if (idx >= 0 && idx < 26) {
            copies = counts[idx];
        } else {
            copies = 0;
            for (i64 j = 0; j < other_len;
                    j++) {
                if (other_chars[j]
                        == buf[i]) {
                    copies =
                        other_counts[j];
                }
            }
        }
        if (copies < k) {
            out[m++] = buf[i];
        }
    }
    return m;
}

static i64 fold(i64 check, i64 val) {
    return (check * 131 + val)
        % 1000000007;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3662;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        i64 k = next_random(&state) % 2 == 0
            ? 950 : 1000;
        for (i64 i = 0; i < N; i++) {
            buf[i] = (char)('a'
                + next_random(&state) % 26);
        }
        i64 m = filter_characters(N, k);
        check = fold(check, m);
        for (i64 i = 0; i < m; i++) {
            check = fold(check, out[i]);
        }
    }
    printf("120 cases: checksum %lld\n",
        check);
    return 0;
}
