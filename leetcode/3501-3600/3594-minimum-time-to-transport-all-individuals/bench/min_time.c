/*
 * Bench for LeetCode #3594: the star arm on
 * 50 cases of n = 9, k = 5, m = 5 (k and m
 * at their ceilings; n = 12 makes the
 * Python mirror take seconds per case, so
 * the bench stops at 9), generated in the
 * loop: for case c, time[i] = 1 + (c * 31 +
 * i * 17) % 100 and mul[j] = (50 + (c * 37 +
 * j * 53) % 151) / 100, hundredths in
 * 0.50..2.00. Generation is inside the
 * timed region for every implementation.
 * The sink folds every answer quantized to
 * thousandths -- q = -1000 for -1, else
 * floor(answer * 1000 + 0.5) -- as check =
 * (check * 131 + q + 1000) % 1000000007,
 * and prints "50 cases: checksum N".
 * Quantizing keeps the sink identical
 * across implementations even if optimal
 * schedules sum legs in different orders:
 * every leg is a multiple of 0.01.
 *
 * The tables are fixed-size stack arrays
 * (n = 9, m = 5) reused across cases,
 * where the other mirrors allocate a fresh
 * list per case, so its time is not
 * like-for-like on allocation.
 */

#include <math.h>
#include <stdio.h>

typedef long long i64;

#define MASKS 512
#define STATES (MASKS * 5 * 2)
#define HEAP_CAP 262144

static double heap_d[HEAP_CAP];
static i64 heap_s[HEAP_CAP];
static i64 heap_len;

static int heap_less(i64 a, i64 b) {
    if (heap_d[a] != heap_d[b])
        return heap_d[a] < heap_d[b];
    return heap_s[a] < heap_s[b];
}

static void heap_swap(i64 a, i64 b) {
    double td = heap_d[a];
    heap_d[a] = heap_d[b];
    heap_d[b] = td;
    i64 ts = heap_s[a];
    heap_s[a] = heap_s[b];
    heap_s[b] = ts;
}

static void heap_push(double d, i64 s) {
    i64 i = heap_len++;
    heap_d[i] = d;
    heap_s[i] = s;
    while (i > 0) {
        i64 parent = (i - 1) / 2;
        if (!heap_less(i, parent)) break;
        heap_swap(i, parent);
        i = parent;
    }
}

static void heap_pop(double *d, i64 *s) {
    *d = heap_d[0];
    *s = heap_s[0];
    heap_len--;
    if (heap_len > 0) {
        heap_d[0] = heap_d[heap_len];
        heap_s[0] = heap_s[heap_len];
        i64 i = 0;
        for (;;) {
            i64 left = 2 * i + 1;
            i64 right = left + 1;
            i64 smallest = i;
            if (left < heap_len
                    && heap_less(left, smallest))
                smallest = left;
            if (right < heap_len
                    && heap_less(right, smallest))
                smallest = right;
            if (smallest == i) break;
            heap_swap(i, smallest);
            i = smallest;
        }
    }
}

static double min_time(i64 n, i64 k, i64 m,
                       const i64 *time,
                       const double *mul) {
    if (n == 0) return 0.0;
    i64 masks = 1 << n;
    i64 full = masks - 1;
    static i64 slowest[MASKS];
    static double dist[STATES];
    for (i64 mask = 1; mask < masks; mask++) {
        i64 i = 0;
        while ((mask & (1 << i)) == 0) i++;
        i64 rest = slowest[mask ^ (1 << i)];
        slowest[mask] =
            rest > time[i] ? rest : time[i];
    }
    for (i64 s = 0; s < masks * m * 2; s++)
        dist[s] = 1e18;
    heap_len = 0;
    dist[0] = 0.0;
    heap_push(0.0, 0);
    while (heap_len > 0) {
        double d;
        i64 state;
        heap_pop(&d, &state);
        if (d > dist[state]) continue;
        i64 side = state % 2;
        i64 stage = (state / 2) % m;
        i64 mask = state / (2 * m);
        if (mask == full) return d;
        if (side == 0) {
            i64 remaining = full ^ mask;
            for (i64 group = remaining; group > 0;
                    group = (group - 1)
                        & remaining) {
                if (__builtin_popcountll(
                        (unsigned long long)group)
                        <= k) {
                    double leg =
                        (double)slowest[group]
                        * mul[stage];
                    i64 next_stage = (stage
                        + (i64)floor(leg)) % m;
                    i64 next = ((mask | group)
                        * m + next_stage) * 2 + 1;
                    if (d + leg < dist[next]) {
                        dist[next] = d + leg;
                        heap_push(d + leg, next);
                    }
                }
            }
        } else {
            for (i64 i = 0; i < n; i++) {
                if (mask & (1 << i)) {
                    double leg = (double)time[i]
                        * mul[stage];
                    i64 next_stage = (stage
                        + (i64)floor(leg)) % m;
                    i64 next = ((mask ^ (1 << i))
                        * m + next_stage) * 2;
                    if (d + leg < dist[next]) {
                        dist[next] = d + leg;
                        heap_push(d + leg, next);
                    }
                }
            }
        }
    }
    return -1.0;
}

int main(void) {
    i64 check = 0;
    for (i64 c = 0; c < 50; c++) {
        i64 time[9];
        double mul[5];
        for (i64 i = 0; i < 9; i++)
            time[i] = 1 + (c * 31 + i * 17) % 100;
        for (i64 j = 0; j < 5; j++)
            mul[j] = (double)(50
                + (c * 37 + j * 53) % 151)
                / 100.0;
        double answer =
            min_time(9, 5, 5, time, mul);
        i64 q = answer < 0.0 ? -1000
            : (i64)floor(answer * 1000.0 + 0.5);
        check = (check * 131 + q + 1000)
            % 1000000007;
    }
    printf("50 cases: checksum %lld\n", check);
    return 0;
}
