// Mirror of days.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 3169;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t value(int64_t top) {
    int64_t hi = next_random();
    int64_t lo = next_random();
    return 1 + (hi * 32768 + lo) % top;
}

#define M 100000

typedef struct {
    int64_t start, end;
} Meeting;

static int by_start(const void *a, const void *b) {
    const Meeting *x = a, *y = b;
    if (x->start != y->start) return x->start < y->start ? -1 : 1;
    if (x->end != y->end) return x->end < y->end ? -1 : 1;
    return 0;
}

static int64_t count_days(int64_t days, const Meeting *meetings, int64_t m) {
    Meeting *sorted = malloc(m * sizeof(Meeting));
    memcpy(sorted, meetings, m * sizeof(Meeting));
    qsort(sorted, m, sizeof(Meeting), by_start);
    int64_t free_days = 0;
    int64_t covered = 0;
    for (int64_t i = 0; i < m; i++) {
        if (sorted[i].start > covered + 1) free_days += sorted[i].start - covered - 1;
        if (sorted[i].end > covered) covered = sorted[i].end;
    }
    free(sorted);
    return free_days + days - covered;
}

int main(void) {
    static Meeting cases[16][M];
    const int64_t longest[4] = {1000, 10000, 100000, 1000000};
    for (int c = 0; c < 16; c++) {
        for (int i = 0; i < M; i++) {
            int64_t start = value(1000000000);
            int64_t end = start + value(longest[c % 4]) - 1;
            if (end > 1000000000) end = 1000000000;
            cases[c][i].start = start;
            cases[c][i].end = end;
        }
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 16; c++) {
            int64_t free_days = count_days(1000000000, cases[c], M);
            total += free_days;
            check = (check * 31 + free_days) % 1000000007;
        }
    }
    printf("16 cases of 100000 meetings, 2 rounds: %lld free days, checksum %lld\n",
           (long long)total, (long long)check);
    return 0;
}
