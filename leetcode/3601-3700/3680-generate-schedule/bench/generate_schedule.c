/*
 * Bench for LeetCode #3680: the star arm
 * generating the n = 50 schedule -- the size
 * ceiling, 2450 matches -- 400 times. Each
 * case runs the full star arm, the
 * circle-method rounds with the
 * disjoint-first boundary rule and the home
 * and away legs, then validates the schedule
 * (all ordered pairs once, no team on
 * consecutive days) and checksums it match by
 * match as c = (c * 131 + home * 64 + away) %
 * 1000000007. The sink folds each case's
 * validity * 10000 + length and then its
 * schedule checksum, check = (check * 131 +
 * code) % 1000000007, and prints "400 cases:
 * checksum N". Generation, validation and
 * checksumming are inside the timed region
 * for every implementation, and every mirror
 * replicates the star arm exactly, so the
 * schedule checksum pins the schedule itself,
 * not just its validity. The C mirror keeps
 * the rounds and the schedule in flat static
 * arrays where the other mirrors allocate a
 * vector per case; the construction is the
 * same.
 *
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXN 50
#define MAXROUNDS 50
#define MAXPER 25
#define MAXMATCHES (MAXN * (MAXN - 1))

static i64 rounds[MAXROUNDS][MAXPER][2];
static i64 round_len[MAXROUNDS];
static i64 schedule[MAXMATCHES][2];
static i64 seen[MAXN * MAXN];

static i64 generate_schedule(i64 n) {
    if (n <= 4) return 0;
    i64 big_n = (n % 2 == 1) ? n + 1 : n;
    i64 nrounds = big_n - 1;
    for (i64 r = 0; r < nrounds; r++) {
        i64 len = 0;
        if (r < n && big_n - 1 < n) {
            rounds[r][len][0] = r;
            rounds[r][len][1] = big_n - 1;
            len++;
        }
        for (i64 k = 1; k < big_n / 2; k++) {
            i64 a = (r + k) % (big_n - 1);
            i64 b = (r - k + big_n - 1)
                % (big_n - 1);
            if (a < n && b < n) {
                rounds[r][len][0] = a;
                rounds[r][len][1] = b;
                len++;
            }
        }
        round_len[r] = len;
    }
    static const i64 order5[2][5] = {
        {0, 2, 1, 3, 4},
        {1, 0, 3, 2, 4},
    };
    i64 total = 0;
    for (i64 leg = 0; leg < 2; leg++) {
        for (i64 oi = 0; oi < nrounds; oi++) {
            i64 ri = (n == 5) ? order5[leg][oi] : oi;
            i64 matches[MAXPER][2];
            i64 mlen = round_len[ri];
            for (i64 i = 0; i < mlen; i++) {
                if (leg == 0) {
                    matches[i][0] = rounds[ri][i][0];
                    matches[i][1] = rounds[ri][i][1];
                } else {
                    matches[i][0] = rounds[ri][i][1];
                    matches[i][1] = rounds[ri][i][0];
                }
            }
            i64 start = 0;
            if (total > 0) {
                i64 p = schedule[total - 1][0];
                i64 q = schedule[total - 1][1];
                while (matches[start][0] == p
                        || matches[start][0] == q
                        || matches[start][1] == p
                        || matches[start][1] == q) {
                    start++;
                }
            }
            for (i64 offset = 0; offset < mlen;
                    offset++) {
                i64 idx = offset;
                if (offset == 0) {
                    idx = start;
                } else if (offset <= start) {
                    idx = offset - 1;
                }
                schedule[total][0] = matches[idx][0];
                schedule[total][1] = matches[idx][1];
                total++;
            }
        }
    }
    return total;
}

static i64 valid_schedule(i64 n, i64 len) {
    if (n <= 4) return len == 0 ? 1 : 0;
    if (len != n * (n - 1)) return 0;
    memset(seen, 0, sizeof(seen));
    for (i64 i = 0; i < len; i++) {
        i64 a = schedule[i][0];
        i64 b = schedule[i][1];
        if (a < 0 || a >= n || b < 0 || b >= n
                || a == b || seen[a * n + b] == 1) {
            return 0;
        }
        seen[a * n + b] = 1;
        if (i > 0) {
            i64 p = schedule[i - 1][0];
            i64 q = schedule[i - 1][1];
            if (a == p || a == q || b == p
                    || b == q) {
                return 0;
            }
        }
    }
    return 1;
}

static i64 schedule_checksum(i64 len) {
    i64 c = 0;
    for (i64 i = 0; i < len; i++) {
        c = (c * 131 + schedule[i][0] * 64
            + schedule[i][1]) % MOD;
    }
    return c;
}

int main(void) {
    i64 check = 0;
    for (i64 c = 0; c < 400; c++) {
        i64 len = generate_schedule(50);
        i64 code = valid_schedule(50, len) * 10000
            + len;
        check = (check * 131 + code) % MOD;
        check = (check * 131
            + schedule_checksum(len)) % MOD;
    }
    printf("400 cases: checksum %lld\n", check);
    return 0;
}
