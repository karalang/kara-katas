/*
 * Bench for LeetCode #3605: the
 * star arm on 8 cases generated in
 * the loop. Each case has n =
 * 20000 values drawn from the LCG
 * seeded 3605 -- state = (state *
 * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536
 * -- continuing across cases.
 * First max_c is drawn uniform in
 * 0..2000. Then each value is
 * 1 + (draw * 32768 + draw) %
 * 1000000000, two draws per
 * element, so values lie in
 * 1..1000000000. Generation is
 * inside the timed region for
 * every implementation. The sink
 * folds every answer as check =
 * (check * 131 + ans) % 1000000007
 * and prints "8 cases: checksum
 * N".
 */

#include <stdio.h>

typedef long long i64;

#define N 20000
#define LEVELS 15

static i64 nums[N];
static i64 st[LEVELS][N];
static i64 logs[N + 1];

static i64 star_gcd(i64 a0, i64 b0) {
    i64 a = a0 < 0 ? -a0 : a0;
    i64 b = b0 < 0 ? -b0 : b0;
    while (b != 0) {
        i64 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int star_feasible(i64 n, i64 max_c,
                         i64 k) {
    if (k >= n) return 1;
    i64 len = k + 1;
    i64 j = logs[len];
    i64 span = 1LL << j;
    i64 used = 0;
    i64 last = -1;
    for (i64 l = 0; l < n - k; l++) {
        if (last >= l) continue;
        i64 g = star_gcd(st[j][l],
                         st[j][l + len - span]);
        if (g >= 2) {
            used++;
            if (used > max_c) return 0;
            last = l + k;
        }
    }
    return 1;
}

static i64 min_stable(i64 n, i64 max_c) {
    if (n == 0) return 0;
    i64 budget = max_c < 0 ? 0 : max_c;
    logs[0] = 0;
    if (n >= 1) logs[1] = 0;
    for (i64 i = 2; i < n + 1; i++) {
        logs[i] = logs[i / 2] + 1;
    }
    for (i64 i = 0; i < n; i++) {
        st[0][i] = nums[i];
    }
    for (i64 j = 1; (1LL << j) <= n; j++) {
        i64 span = 1LL << j;
        i64 half = span / 2;
        for (i64 i = 0; i < n - span + 1;
             i++) {
            st[j][i] = star_gcd(st[j - 1][i],
                                st[j - 1][i + half]);
        }
    }
    i64 lo = 0;
    i64 hi = n;
    i64 ans = n;
    while (lo <= hi) {
        i64 mid = lo + (hi - lo) / 2;
        if (star_feasible(n, budget, mid)) {
            ans = mid;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3605;
    i64 check = 0;
    for (i64 c = 0; c < 8; c++) {
        i64 max_c = next_random(&state) % 2001;
        for (i64 i = 0; i < N; i++) {
            i64 hi = next_random(&state);
            i64 lo = next_random(&state);
            nums[i] = 1
                + (hi * 32768 + lo)
                    % 1000000000;
        }
        i64 ans = min_stable(N, max_c);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("8 cases: checksum %lld\n", check);
    return 0;
}
