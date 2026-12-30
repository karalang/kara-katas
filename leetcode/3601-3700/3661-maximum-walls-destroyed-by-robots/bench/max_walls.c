/*
 * Bench for LeetCode #3661: the star arm
 * on 48 cases generated in the loop. Each
 * case has 10000 robots and 10000 walls.
 * Positions are a modular permutation of
 * 1..999983 (999983 is prime): robot i
 * stands at 1 + (i * 104729 +
 * robot_offset) % 999983 and wall j at 1
 * + (j * 99991 + wall_offset) % 999983,
 * the offsets drawn from the LCG seeded
 * 3661 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536 -- continuing across cases, so
 * both arrays arrive unsorted and the
 * sorts are real work. Each distance is 1
 * + draw % 250, drawn between the two
 * offsets; sorted neighbours stand about
 * 100 apart, so a bullet reaches across
 * roughly two gaps and the direction
 * choices genuinely trade off. Answers
 * run from 8957 to 9117 of the 10000
 * walls. The work is the two sorts, then
 * the forward program's binary-search
 * interval counts, on top of the same
 * generation loop every implementation
 * runs. Generation is inside the timed
 * region for every implementation. The
 * sink folds every answer as check =
 * (check * 131 + ans) % 1000000007 and
 * prints "48 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

#define N 10000

typedef struct {
    i64 pos;
    i64 dist;
} Pair;

static Pair pairs[N];
static i64 walls[N];

static int cmp_pair(const void *a,
        const void *b) {
    i64 x = ((const Pair *)a)->pos;
    i64 y = ((const Pair *)b)->pos;
    return (x > y) - (x < y);
}

static int cmp_i64(const void *a,
        const void *b) {
    i64 x = *(const i64 *)a;
    i64 y = *(const i64 *)b;
    return (x > y) - (x < y);
}

static i64 lower_bound(i64 target) {
    i64 lo = 0;
    i64 hi = N;
    while (lo < hi) {
        i64 mid = lo + (hi - lo) / 2;
        if (walls[mid] < target) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static i64 count_in_range(i64 lo, i64 hi) {
    if (lo > hi) return 0;
    return lower_bound(hi + 1)
        - lower_bound(lo);
}

static i64 max_walls(void) {
    qsort(pairs, N, sizeof(Pair), cmp_pair);
    qsort(walls, N, sizeof(i64), cmp_i64);
    i64 first_pos = pairs[0].pos;
    i64 first_dist = pairs[0].dist;
    i64 first_right_hi = first_pos + first_dist;
    if (first_right_hi > pairs[1].pos - 1) {
        first_right_hi = pairs[1].pos - 1;
    }
    i64 dp_left = count_in_range(
        first_pos - first_dist, first_pos);
    i64 dp_right = count_in_range(
        first_pos, first_right_hi);
    for (i64 i = 1; i < N; i++) {
        i64 pos = pairs[i].pos;
        i64 dist = pairs[i].dist;
        i64 prev_pos = pairs[i - 1].pos;
        i64 prev_dist = pairs[i - 1].dist;
        i64 left_lo = pos - dist;
        if (left_lo < prev_pos + 1) {
            left_lo = prev_pos + 1;
        }
        i64 gain_from_left =
            count_in_range(left_lo, pos);
        i64 prev_end = prev_pos + prev_dist;
        if (prev_end > pos - 1) {
            prev_end = pos - 1;
        }
        i64 clipped = left_lo;
        if (clipped < prev_end + 1) {
            clipped = prev_end + 1;
        }
        i64 gain_from_right =
            count_in_range(clipped, pos);
        i64 new_left = dp_left + gain_from_left;
        if (new_left
                < dp_right + gain_from_right) {
            new_left = dp_right + gain_from_right;
        }
        i64 right_hi = pos + dist;
        if (i + 1 < N
                && right_hi > pairs[i + 1].pos - 1) {
            right_hi = pairs[i + 1].pos - 1;
        }
        i64 best = dp_left > dp_right
            ? dp_left : dp_right;
        i64 new_right = best
            + count_in_range(pos, right_hi);
        dp_left = new_left;
        dp_right = new_right;
    }
    return dp_left > dp_right
        ? dp_left : dp_right;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3661;
    i64 check = 0;
    for (i64 c = 0; c < 48; c++) {
        i64 robot_offset =
            next_random(&state) % 999983;
        for (i64 i = 0; i < N; i++) {
            pairs[i].pos = 1 + (i * 104729
                + robot_offset) % 999983;
            pairs[i].dist =
                1 + next_random(&state) % 250;
        }
        i64 wall_offset =
            next_random(&state) % 999983;
        for (i64 j = 0; j < N; j++) {
            walls[j] = 1 + (j * 99991
                + wall_offset) % 999983;
        }
        i64 ans = max_walls();
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("48 cases: checksum %lld\n", check);
    return 0;
}
