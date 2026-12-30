/*
 * Bench for LeetCode #3671: the star arm on 3
 * cases generated in the loop. Each case is 10000
 * elements -- the length ceiling -- drawn from
 * the LCG seeded 3671, state = (state *
 * 1103515245 + 12345) % 2147483648, each element
 * state % 70000 + 1 after one LCG step, so values
 * span the whole 1..70000 range, continuing
 * across cases. Each case runs the full star arm:
 * phi sieve to the largest element, divisor
 * buckets, and a Fenwick count per bucket.
 * Generation is inside the timed region for every
 * implementation. The sink folds every answer as
 * check = (check * 131 + ans) % 1000000007 and
 * prints "3 cases: checksum N". The C mirror
 * keeps the divisor buckets flat: entries are
 * counted per divisor, prefix-summed into
 * offsets, and scattered stably into one array,
 * where the other mirrors allocate a vector per
 * bucket; the sieve, the filing and the Fenwick
 * counts are the same.
 *
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXV 70000
#define MAXN 10000
/* An element up to 70000 has at most 128
 * divisors, so 160 slots each is ample. */
#define MAXENTRIES (MAXN * 160)

static i64 nums[MAXN];
static i64 phi[MAXV + 1];
static i64 counts[MAXV + 2];
static i64 offsets[MAXV + 2];
static i64 cursor[MAXV + 2];
static i64 entry_g[MAXENTRIES];
static i64 entry_v[MAXENTRIES];
static i64 bucket_v[MAXENTRIES];
static i64 bit[MAXV + 2];

static i64 total_beauty(i64 n) {
    if (n == 0) return 0;
    i64 m = 0;
    for (i64 i = 0; i < n; i++) {
        if (nums[i] > m) m = nums[i];
    }
    for (i64 i = 0; i <= m; i++) phi[i] = i;
    for (i64 p = 2; p <= m; p++) {
        if (phi[p] == p) {
            for (i64 j = p; j <= m; j += p) {
                phi[j] -= phi[j] / p;
            }
        }
    }
    memset(counts, 0, sizeof(i64) * (m + 2));
    i64 entries = 0;
    for (i64 i = 0; i < n; i++) {
        i64 v = nums[i];
        for (i64 d = 1; d * d <= v; d++) {
            if (v % d == 0) {
                entry_g[entries] = d;
                entry_v[entries] = v / d;
                entries++;
                counts[d]++;
                if (d * d != v) {
                    entry_g[entries] = v / d;
                    entry_v[entries] = d;
                    entries++;
                    counts[v / d]++;
                }
            }
        }
    }
    offsets[0] = 0;
    for (i64 g = 0; g <= m; g++) {
        offsets[g + 1] = offsets[g] + counts[g];
        cursor[g] = offsets[g];
    }
    for (i64 e = 0; e < entries; e++) {
        bucket_v[cursor[entry_g[e]]++]
            = entry_v[e];
    }
    i64 ans = 0;
    for (i64 g = 1; g <= m; g++) {
        if (counts[g] == 0) continue;
        i64 limit = m / g;
        memset(bit, 0,
            sizeof(i64) * (limit + 2));
        i64 total = 0;
        for (i64 e = offsets[g];
                e < offsets[g] + counts[g];
                e++) {
            i64 v = bucket_v[e];
            i64 prefix = 0;
            for (i64 i = v - 1; i > 0;
                    i -= i & -i) {
                prefix = (prefix + bit[i])
                    % MOD;
            }
            i64 dp = (1 + prefix) % MOD;
            total = (total + dp) % MOD;
            for (i64 j = v; j <= limit;
                    j += j & -j) {
                bit[j] = (bit[j] + dp) % MOD;
            }
        }
        ans = (ans + phi[g] * total) % MOD;
    }
    return ans;
}

int main(void) {
    i64 state = 3671;
    i64 check = 0;
    for (i64 c = 0; c < 3; c++) {
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 70000 + 1;
        }
        i64 ans = total_beauty(MAXN);
        check = (check * 131 + ans) % MOD;
    }
    printf("3 cases: checksum %lld\n", check);
    return 0;
}
