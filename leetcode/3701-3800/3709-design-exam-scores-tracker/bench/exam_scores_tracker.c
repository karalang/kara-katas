/*
 * Bench for LeetCode #3709: the star arm on
 * 200 trackers generated in the loop, each
 * taking 5000 records with a query after
 * every record -- 1000000 records and
 * 1000000 queries in all. The LCG seeded
 * 3709 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536
 * -- continues across trackers. Each record
 * advances time by 1 + draw % 1000 (times
 * strictly increasing, as guaranteed) and
 * scores 1 + (draw % 1000) * 1000000 + draw %
 * 1000000 from two draws, in 1..1000000000;
 * each query is a random subrange of [1,
 * latest time]. Generation is inside the
 * timed region for every implementation. The
 * sink folds each answer with fold(check,
 * ans), where fold(check, v) = (check * 131 +
 * v) % 1000000007 -- ans is at most 5000 *
 * 1000000000, so the fold is exact in i64 --
 * and prints "200 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

typedef struct {
    i64 *times;
    i64 *prefix;
    i64 len;
    i64 cap;
} ExamTracker;

static void tracker_init(ExamTracker *tr) {
    tr->cap = 16;
    tr->len = 0;
    tr->times = malloc(
        sizeof(i64) * (size_t)tr->cap);
    tr->prefix = malloc(
        sizeof(i64) * (size_t)(tr->cap + 1));
    tr->prefix[0] = 0;
}

static void tracker_free(ExamTracker *tr) {
    free(tr->times);
    free(tr->prefix);
}

static void tracker_record(ExamTracker *tr,
        i64 time, i64 score) {
    if (tr->len == tr->cap) {
        tr->cap *= 2;
        tr->times = realloc(tr->times,
            sizeof(i64) * (size_t)tr->cap);
        tr->prefix = realloc(tr->prefix,
            sizeof(i64)
                * (size_t)(tr->cap + 1));
    }
    tr->times[tr->len] = time;
    tr->prefix[tr->len + 1] =
        tr->prefix[tr->len] + score;
    tr->len++;
}

static i64 tracker_bound(const ExamTracker *tr,
        i64 target, int upper) {
    i64 lo = 0;
    i64 hi = tr->len;
    while (lo < hi) {
        i64 mid = (lo + hi) / 2;
        if (tr->times[mid] < target
                || (upper
                    && tr->times[mid]
                        == target)) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static i64 tracker_total_score(
        const ExamTracker *tr,
        i64 start, i64 end) {
    if (start > end) return 0;
    i64 l = tracker_bound(tr, start, 0);
    i64 r = tracker_bound(tr, end, 1);
    return tr->prefix[r] - tr->prefix[l];
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3709;
    i64 check = 0;
    for (i64 c = 0; c < 200; c++) {
        ExamTracker tr;
        tracker_init(&tr);
        i64 time = 0;
        for (i64 i = 0; i < 5000; i++) {
            time += 1
                + next_random(&state) % 1000;
            i64 score = 1
                + (next_random(&state) % 1000)
                    * 1000000
                + next_random(&state)
                    % 1000000;
            tracker_record(&tr, time, score);
            i64 start = 1
                + next_random(&state) % time;
            i64 end = start
                + next_random(&state)
                    % (time - start + 1);
            i64 ans = tracker_total_score(
                &tr, start, end);
            check = (check * 131 + ans)
                % 1000000007LL;
        }
        tracker_free(&tr);
    }
    printf("200 cases: checksum %lld\n",
        check);
    return 0;
}
