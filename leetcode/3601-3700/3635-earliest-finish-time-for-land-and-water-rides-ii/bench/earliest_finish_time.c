/*
 * Bench for LeetCode #3635: the star
 * arm on 50 queries, each at the
 * constraint ceiling of n = m = 50000
 * rides, generated in the loop from the
 * LCG seeded 3635 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across queries. Each query draws the
 * 50000 land starts, 50000 land
 * durations, 50000 water starts and
 * 50000 water durations in that order,
 * each value 1 + draw % 100000, so
 * starts and durations spread over
 * the whole 1..100000 constraint
 * range.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds every answer as check = (check
 * * 131 + got) % 1000000007 and prints
 * "50 cases: checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

static i64 earliest_after(
        const i64 *first_start,
        const i64 *first_duration,
        i64 first_n,
        const i64 *second_start,
        const i64 *second_duration,
        i64 second_n) {
    i64 first_end =
        first_start[0] + first_duration[0];
    for (i64 i = 1; i < first_n; i++) {
        i64 end =
            first_start[i] + first_duration[i];
        if (end < first_end) {
            first_end = end;
        }
    }
    i64 best = 0;
    int seen = 0;
    for (i64 j = 0; j < second_n; j++) {
        i64 start = second_start[j];
        if (first_end > start) {
            start = first_end;
        }
        i64 cand = start + second_duration[j];
        if (!seen || cand < best) {
            best = cand;
            seen = 1;
        }
    }
    return best;
}

static i64 earliest_finish_time(
        const i64 *land_start,
        const i64 *land_duration, i64 n,
        const i64 *water_start,
        const i64 *water_duration, i64 m) {
    if (n == 0 || m == 0) {
        return 0;
    }
    i64 land_first = earliest_after(
        land_start, land_duration, n,
        water_start, water_duration, m);
    i64 water_first = earliest_after(
        water_start, water_duration, m,
        land_start, land_duration, n);
    if (land_first < water_first) {
        return land_first;
    }
    return water_first;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    static i64 land_start[50000];
    static i64 land_duration[50000];
    static i64 water_start[50000];
    static i64 water_duration[50000];
    i64 state = 3635;
    i64 check = 0;
    for (int q = 0; q < 50; q++) {
        for (int i = 0; i < 50000; i++) {
            land_start[i] =
                1 + next_random(&state) % 100000;
        }
        for (int i = 0; i < 50000; i++) {
            land_duration[i] =
                1 + next_random(&state) % 100000;
        }
        for (int i = 0; i < 50000; i++) {
            water_start[i] =
                1 + next_random(&state) % 100000;
        }
        for (int i = 0; i < 50000; i++) {
            water_duration[i] =
                1 + next_random(&state) % 100000;
        }
        check = (check * 131
            + earliest_finish_time(
                land_start, land_duration, 50000,
                water_start, water_duration,
                50000)) % 1000000007LL;
    }
    printf("50 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
