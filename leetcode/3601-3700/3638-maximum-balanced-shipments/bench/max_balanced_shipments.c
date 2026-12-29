/*
 * Bench for LeetCode #3638: the star
 * arm on 100 queries, each at the
 * constraint ceiling of n = 100000,
 * generated in the loop from the LCG
 * seeded 3638 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across queries. Each parcel weight is
 * 1 + draw % 1000000, uniform in
 * 1..1000000, inside the 1..1000000000
 * constraint range, so shipments close
 * every few parcels and the answer per
 * query is in the tens of thousands.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds every answer as check = (check
 * * 131 + answer) % 1000000007 and
 * prints "100 cases: checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

static i64 max_balanced_shipments(
        const i64 *weight, i64 n) {
    i64 ans = 0;
    i64 mx = 0;
    int open = 0;
    for (i64 i = 0; i < n; i++) {
        i64 x = weight[i];
        if (open && x < mx) {
            ans++;
            open = 0;
        } else {
            if (!open || x > mx) {
                mx = x;
            }
            open = 1;
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

static i64 weight[100000];

int main(void) {
    i64 state = 3638;
    i64 check = 0;
    for (int q = 0; q < 100; q++) {
        for (i64 i = 0; i < 100000; i++) {
            weight[i] = 1
                + next_random(&state)
                    % 1000000;
        }
        i64 got = max_balanced_shipments(
            weight, 100000);
        check = (check * 131 + got)
            % 1000000007LL;
    }
    printf("100 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
