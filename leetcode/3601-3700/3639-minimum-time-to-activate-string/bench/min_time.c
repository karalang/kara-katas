/*
 * Bench for LeetCode #3639: the star
 * arm on 10 queries, each at the
 * constraint ceiling of n = 100000,
 * generated in the loop from the LCG
 * seeded 3639 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across queries. Each query draws k
 * first, from two draws as 900000000
 * + (hi * 32768 + lo) % 100000000, so
 * k lies in 900000000..999999999,
 * near the top of its constraint
 * range, then builds order by taking
 * positions from the two ends inward:
 * at each step a draw chooses the
 * leftmost or rightmost remaining
 * position. Starring from the ends
 * keeps the valid substrings growing
 * slowly -- the unstarred middle is
 * one interval -- so the answer lands
 * near t = 10000 rather than at the
 * first star, while the backward walk
 * still un-stars about 90000
 * positions per query. Only the
 * length of s matters, so C takes
 * that length n directly instead of
 * building the string the other
 * mirrors build once. Generation is
 * inside the timed region for every
 * implementation. The sink folds
 * every answer as check = (check *
 * 131 + answer + 1) % 1000000007 and
 * prints "10 cases: checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

static i64 order_buf[100000];
static i64 left_buf[100000];
static i64 right_buf[100000];

static i64 min_time(i64 n, const i64 *order,
                    i64 k) {
    i64 total = n * (n + 1) / 2;
    if (k > total) {
        return -1;
    }
    for (i64 i = 0; i < n; i++) {
        left_buf[i] = i - 1;
        right_buf[i] = i + 1;
    }
    i64 valid = total;
    i64 ans = n - 1;
    for (i64 t = n - 1; t > 0; t--) {
        i64 i = order[t];
        i64 l = left_buf[i];
        i64 r = right_buf[i];
        valid -= (i - l) * (r - i);
        if (l >= 0) {
            right_buf[l] = r;
        }
        if (r < n) {
            left_buf[r] = l;
        }
        if (valid >= k) {
            ans = t - 1;
        } else {
            return ans;
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 state = 3639;
    i64 check = 0;
    for (int q = 0; q < 10; q++) {
        i64 hi = next_random(&state);
        i64 lo = next_random(&state);
        i64 k = 900000000LL
            + (hi * 32768 + lo) % 100000000LL;
        i64 left_end = 0;
        i64 right_end = 99999;
        for (i64 t = 0; t < 100000; t++) {
            i64 side = next_random(&state) % 2;
            if (side == 0 || left_end == right_end) {
                order_buf[t] = left_end;
                left_end++;
            } else {
                order_buf[t] = right_end;
                right_end--;
            }
        }
        i64 got = min_time(100000, order_buf, k);
        check = (check * 131 + got + 1)
            % 1000000007LL;
    }
    printf("10 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
