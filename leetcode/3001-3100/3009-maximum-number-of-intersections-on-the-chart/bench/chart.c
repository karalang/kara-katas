// LeetCode #3009: Maximum Number of Intersections on the Chart -- the
// bench twin of chart.kara: heights doubled, each segment a half-open
// coverage opening at +1 and closing at -1, the events sorted and swept.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t at, step;
} event;

static int64_t seed = 3009;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int by_event(const void *p, const void *q) {
    const event *a = p, *b = q;
    if (a->at != b->at) {
        return a->at < b->at ? -1 : 1;
    }
    return (a->step > b->step) - (a->step < b->step);
}

static int64_t max_intersection_count(const int64_t *y, int64_t n) {
    event *events = malloc(sizeof *events * 2 * (n - 1));
    int64_t count = 0;
    for (int64_t i = 0; i < n - 1; i++) {
        int64_t a = 2 * y[i], b = 2 * y[i + 1];
        int64_t last = i == n - 2 ? 1 : 0;
        if (a < b) {
            events[count++] = (event){a, 1};
            events[count++] = (event){b + last, -1};
        } else {
            events[count++] = (event){b + 1 - last, 1};
            events[count++] = (event){a + 1, -1};
        }
    }
    qsort(events, (size_t)count, sizeof *events, by_event);
    int64_t running = 0, best = 0;
    for (int64_t e = 0; e < count; e++) {
        running += events[e].step;
        if (running > best) {
            best = running;
        }
    }
    free(events);
    return best;
}

int main(void) {
    const int64_t count = 20, n = 100000, rounds = 3;
    const int64_t tops[3] = {10, 1000, 1000000000};
    int64_t *charts = malloc(sizeof *charts * count * n);
    for (int64_t c = 0; c < count; c++) {
        int64_t *y = charts + c * n, len = 0;
        while (len < n) {
            int64_t hi = next_random();
            int64_t lo = next_random();
            int64_t h = 1 + (hi * 65536 + lo) % tops[c % 3];
            if (len == 0 || y[len - 1] != h) {
                y[len++] = h;
            }
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + max_intersection_count(charts + c * n, n) + round) % 1000000007;
        }
    }
    printf("%lld charts of %lld points, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(charts);
    return 0;
}
