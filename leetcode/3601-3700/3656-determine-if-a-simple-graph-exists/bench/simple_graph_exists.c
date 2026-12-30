/*
 * Bench for LeetCode #3656: the star
 * arm on 60 cases generated in the
 * loop. Each case has n = 20000
 * degrees drawn from the LCG seeded
 * 3656 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw = state
 * / 65536 -- continuing across cases,
 * each degree draw % 1000. If a case's
 * degree sum is odd, its first degree
 * is bumped by one during generation,
 * so no case exits early on parity:
 * every case pays the descending sort
 * and the full Erdos-Gallai scan, and
 * in fact every case is graphical
 * (degrees capped at 1000 on 20000
 * vertices leave every inequality
 * slack), so the sink folds sixty 1s.
 * Generation is inside the timed
 * region for every implementation. The
 * sink folds every answer as check =
 * (check * 131 + (ans ? 1 : 0)) %
 * 1000000007 and prints "60 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

#define N 20000

static i64 degrees[N];
static i64 d[N];

static int cmp_desc(const void *a,
                    const void *b) {
    i64 x = *(const i64 *)a;
    i64 y = *(const i64 *)b;
    if (x < y) return 1;
    if (x > y) return -1;
    return 0;
}

static int simple_graph_exists(i64 n) {
    i64 total = 0;
    for (i64 i = 0; i < n; i++) {
        if (degrees[i] < 0) return 0;
        total += degrees[i];
        d[i] = degrees[i];
    }
    if (total % 2 != 0) return 0;
    qsort(d, (size_t)n, sizeof(i64),
          cmp_desc);
    i64 lhs = 0;
    i64 suffix1 = total;
    i64 suffix2 = 0;
    i64 i = n - 1;
    for (i64 k = 1; k <= n; k++) {
        lhs += d[k - 1];
        suffix1 -= d[k - 1];
        while (i >= 0 && d[i] < k) {
            suffix2 += d[i];
            i -= 1;
        }
        i64 rhs = (i - k + 1 > 0)
            ? k * (k - 1) + (i - k + 1) * k
                  + suffix2
            : k * (k - 1) + suffix1;
        if (lhs > rhs) return 0;
    }
    return 1;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3656;
    i64 check = 0;
    for (i64 c = 0; c < 60; c++) {
        i64 total = 0;
        for (i64 i = 0; i < N; i++) {
            degrees[i] =
                next_random(&state) % 1000;
            total += degrees[i];
        }
        if (total % 2 != 0) degrees[0] += 1;
        i64 bit = simple_graph_exists(N)
            ? 1 : 0;
        check = (check * 131 + bit)
            % 1000000007;
    }
    printf("60 cases: checksum %lld\n", check);
    return 0;
}
