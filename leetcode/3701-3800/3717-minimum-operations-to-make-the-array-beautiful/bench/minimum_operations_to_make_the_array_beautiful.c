/* Bench for LeetCode #3717: the star
 * arm on 300 cases generated in the
 * loop, each an array of length 100
 * with values in 1..50 from the LCG
 * seeded 3717 (state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536), continuing
 * across cases. Each case runs the
 * sparse DP over reachable ending
 * values; generation is inside the
 * timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * (check * 131 + ans) % 1000000007 and
 * prints "300 cases: checksum N". */

#include <stdio.h>

#define N 100
#define MAXSTATES 128

static long long min_operations(long long *nums) {
    long long top = 0;
    for (int i = 0; i < N; i++)
        if (nums[i] > top) top = nums[i];
    long long cap = 2 * top;
    long long vals[MAXSTATES];
    long long costs[MAXSTATES];
    long long next_vals[MAXSTATES];
    long long next_costs[MAXSTATES];
    int nstates = 1;
    vals[0] = nums[0];
    costs[0] = 0;
    for (int i = 1; i < N; i++) {
        long long x = nums[i];
        int nnext = 0;
        for (int s = 0; s < nstates; s++) {
            long long pre = vals[s];
            long long cur =
                (x + pre - 1) / pre * pre;
            while (cur <= cap) {
                long long cost =
                    costs[s] + cur - x;
                int at = -1;
                for (int t = 0; t < nnext; t++)
                    if (next_vals[t] == cur)
                        at = t;
                if (at < 0) {
                    next_vals[nnext] = cur;
                    next_costs[nnext] = cost;
                    nnext++;
                } else if (cost
                        < next_costs[at]) {
                    next_costs[at] = cost;
                }
                cur += pre;
            }
        }
        nstates = nnext;
        for (int s = 0; s < nstates; s++) {
            vals[s] = next_vals[s];
            costs[s] = next_costs[s];
        }
    }
    long long best = costs[0];
    for (int s = 1; s < nstates; s++)
        if (costs[s] < best) best = costs[s];
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3717;
    long long check = 0;
    long long a[N];
    for (int c = 0; c < 300; c++) {
        for (int t = 0; t < N; t++)
            a[t] = 1 + next_random(&seed) % 50;
        check = (check * 131
            + min_operations(a))
            % 1000000007LL;
    }
    printf("300 cases: checksum %lld\n", check);
    return 0;
}
