/*
 *  * Bench for LeetCode #3694: the star arm on
 * 200 cases generated in the loop. The LCG
 * seeded 3694 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case is a
 * string of 10000 moves, each letter
 * "UDLR"[draw % 4] after one LCG step, followed
 * by one more draw giving k uniform in
 * 1..10000, so about 5000 windows slide per
 * case and the distinct final points run from
 * 19 to 2467, about 1279 on average. Each case
 * sums the total displacement and the first
 * window, then slides the window, inserting
 * total minus window into a set of points;
 * generation is inside the timed region for
 * every implementation. The sink folds each
 * result as fold(check, result), where
 * fold(check, v) = (check * 131 + v) %
 * 1000000007, and prints "200 cases:
 * checksum N".
 *
 * The C mirror slides the same window over a
 * byte buffer and deduplicates the final
 * points in its own open-addressing hash set
 * of (x, y) pairs, where the other mirrors
 * spell the set their own way; the sliding
 * itself is the same.
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define N 10000
#define CAP 32768

static char buf[N];
static i64 set_x[CAP];
static i64 set_y[CAP];
static unsigned char set_used[CAP];

static void delta(char c, i64 *dx, i64 *dy) {
    switch (c) {
        case 'U': *dx = 0; *dy = 1; break;
        case 'D': *dx = 0; *dy = -1; break;
        case 'L': *dx = -1; *dy = 0; break;
        case 'R': *dx = 1; *dy = 0; break;
        default: *dx = 0; *dy = 0; break;
    }
}

static i64 set_insert(i64 x, i64 y) {
    unsigned long long h =
        (unsigned long long)(x + 20000)
            * 1000003ULL
        ^ (unsigned long long)(y + 20000)
            * 999983ULL;
    i64 slot = (i64)(h & (CAP - 1));
    while (set_used[slot]) {
        if (set_x[slot] == x
                && set_y[slot] == y) {
            return 0;
        }
        slot = (slot + 1) & (CAP - 1);
    }
    set_used[slot] = 1;
    set_x[slot] = x;
    set_y[slot] = y;
    return 1;
}

static i64 distinct_points(i64 n, i64 k) {
    if (k < 1 || k > n) return 0;
    i64 total_x = 0, total_y = 0;
    for (i64 i = 0; i < n; i++) {
        i64 dx, dy;
        delta(buf[i], &dx, &dy);
        total_x += dx;
        total_y += dy;
    }
    i64 win_x = 0, win_y = 0;
    for (i64 i = 0; i < k; i++) {
        i64 dx, dy;
        delta(buf[i], &dx, &dy);
        win_x += dx;
        win_y += dy;
    }
    memset(set_used, 0, sizeof(set_used));
    i64 count = set_insert(total_x - win_x,
        total_y - win_y);
    for (i64 start = 1; start < n - k + 1;
            start++) {
        i64 out_x, out_y, in_x, in_y;
        delta(buf[start - 1], &out_x, &out_y);
        delta(buf[start + k - 1], &in_x, &in_y);
        win_x += in_x - out_x;
        win_y += in_y - out_y;
        count += set_insert(total_x - win_x,
            total_y - win_y);
    }
    return count;
}

int main(void) {
    const char alphabet[4] = {'U', 'D', 'L', 'R'};
    i64 state = 3694;
    i64 check = 0;
    for (i64 c = 0; c < 200; c++) {
        for (i64 i = 0; i < N; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            buf[i] = alphabet[
                (state / 65536) % 4];
        }
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 k = 1 + (state / 65536) % 10000;
        check = (check * 131
            + distinct_points(N, k))
            % 1000000007;
    }
    printf("200 cases: checksum %lld\n",
        check);
    return 0;
}
