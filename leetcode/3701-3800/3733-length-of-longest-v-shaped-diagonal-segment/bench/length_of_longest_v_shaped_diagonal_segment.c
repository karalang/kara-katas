/* Bench for LeetCode #3733: the star arm
 * on 200 cases generated in the loop,
 * each a 40x40 grid with values in
 * 0..2, from the LCG seeded 3733
 * (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536, cell = draw % 3, row-major),
 * continuing across cases. Each case
 * runs the directional DP tables over
 * (direction, turned, length parity);
 * generation is inside the timed
 * region for every implementation. The
 * sink folds each answer with
 * fold(check, ans) = ((check * 131 +
 * ans) % 1000000007 + 1000000007) %
 * 1000000007 and prints "200 cases:
 * checksum N". */

#include <stdio.h>
#include <string.h>

static long long len_of_v_diagonal(
        long long *grid, long long n,
        long long m) {
    static const long long drs[4] =
        {1, 1, -1, -1};
    static const long long dcs[4] =
        {1, -1, -1, 1};
    long long nm = n * m;
    static long long tab[16 * 40 * 40];
    memset(tab, 0,
        sizeof(long long) * (size_t)(16 * nm));
    long long ans = 0;
    for (long long turned = 0; turned < 2;
            turned++) {
        for (long long d = 0; d < 4; d++) {
            long long dr = drs[d];
            long long dc = dcs[d];
            for (long long ti = 0; ti < n;
                    ti++) {
                long long i = dr < 0
                    ? n - 1 - ti : ti;
                for (long long tj = 0; tj < m;
                        tj++) {
                    long long j = dc < 0
                        ? m - 1 - tj : tj;
                    long long v =
                        grid[i * m + j];
                    if (turned == 0 && v == 1) {
                        long long base =
                            ((d * 2) * 2 + 1)
                                * nm;
                        tab[base + i * m + j] = 1;
                        if (ans < 1) ans = 1;
                    } else if (v != 1) {
                        long long qi = i - dr;
                        long long qj = j - dc;
                        if (qi >= 0 && qi < n
                                && qj >= 0
                                && qj < m) {
                            long long p =
                                v == 2 ? 1 : 0;
                            long long cand = 0;
                            if (turned == 0) {
                                long long base =
                                    ((d * 2) * 2
                                        + p) * nm;
                                cand = tab[base
                                    + qi * m + qj];
                            } else {
                                long long base =
                                    (((d * 2 + 1)
                                        * 2 + p)
                                        * nm);
                                cand = tab[base
                                    + qi * m + qj];
                                long long prev_d =
                                    (d + 3) % 4;
                                long long base2 =
                                    ((prev_d * 2)
                                        * 2 + p)
                                        * nm;
                                long long other =
                                    tab[base2
                                        + qi * m
                                        + qj];
                                if (other > cand)
                                    cand = other;
                            }
                            if (cand > 0) {
                                long long base =
                                    (((d * 2
                                        + turned)
                                        * 2
                                        + (1 - p))
                                        * nm);
                                tab[base + i * m
                                    + j] = cand + 1;
                                if (cand + 1 > ans)
                                    ans = cand + 1;
                            }
                        }
                    }
                }
            }
        }
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3733;
    long long check = 0;
    for (int c = 0; c < 200; c++) {
        long long grid[40 * 40];
        for (int t = 0; t < 40 * 40; t++)
            grid[t] = next_random(&seed) % 3;
        check = ((check * 131
            + len_of_v_diagonal(grid, 40, 40))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n", check);
    return 0;
}
