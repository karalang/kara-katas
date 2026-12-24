// LeetCode #3440 bench -- C: the star arm (gaps
// plus the three largest gaps) on 200 random
// schedules from the LCG: 8000..12000 meetings, a
// gap of 0..9 before each, durations 1..10, and a
// trailing gap of 0..9. The checksum folds in each
// case's answer. Generation is inside the timed
// region. The gaps array is malloc'd per case, as
// the other implementations allocate theirs.
#include <stdio.h>
#include <stdlib.h>

static long long reschedule_meetings(long long event_time,
                                     const long long *start_time,
                                     const long long *end_time,
                                     long long n) {
    if (n == 0) return event_time;
    long long *gaps = malloc((n + 1) * sizeof(long long));
    gaps[0] = start_time[0];
    for (long long i = 1; i < n; i++) {
        gaps[i] = start_time[i] - end_time[i - 1];
    }
    gaps[n] = event_time - end_time[n - 1];
    // The three largest gaps as (size, index) pairs,
    // kept sorted by insertion: push each gap in and
    // drop the smallest whenever a fourth arrives.
    long long top_size[4];
    long long top_index[4];
    long long top_len = 0;
    for (long long i = 0; i <= n; i++) {
        long long size = gaps[i];
        long long index = i;
        long long pos = top_len;
        while (pos > 0 && (top_size[pos - 1] > size ||
                           (top_size[pos - 1] == size &&
                            top_index[pos - 1] > index))) {
            top_size[pos] = top_size[pos - 1];
            top_index[pos] = top_index[pos - 1];
            pos--;
        }
        top_size[pos] = size;
        top_index[pos] = index;
        top_len++;
        if (top_len > 3) {
            for (long long k = 0; k < 3; k++) {
                top_size[k] = top_size[k + 1];
                top_index[k] = top_index[k + 1];
            }
            top_len = 3;
        }
    }
    long long best = top_size[top_len - 1];
    for (long long i = 0; i < n; i++) {
        long long duration = end_time[i] - start_time[i];
        long long merged = gaps[i] + duration + gaps[i + 1];
        int fits_elsewhere = 0;
        for (long long k = 0; k < top_len; k++) {
            if (top_index[k] != i && top_index[k] != i + 1 &&
                top_size[k] >= duration) {
                fits_elsewhere = 1;
            }
        }
        long long candidate = fits_elsewhere ? merged : merged - duration;
        if (candidate > best) best = candidate;
    }
    free(gaps);
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3440;
    long long check = 0;
    long long *starts = malloc(12000 * sizeof(long long));
    long long *ends = malloc(12000 * sizeof(long long));
    for (int c = 0; c < 200; c++) {
        long long n = 8000 + next_random(&seed) % 4001;
        long long at = 0;
        for (long long i = 0; i < n; i++) {
            long long start = at + next_random(&seed) % 10;
            long long end = start + 1 + next_random(&seed) % 10;
            starts[i] = start;
            ends[i] = end;
            at = end;
        }
        long long event = at + next_random(&seed) % 10;
        check = (check * 131 +
                 reschedule_meetings(event, starts, ends, n)) %
                1000000007;
    }
    free(starts);
    free(ends);
    printf("200 queries: checksum %lld\n", check);
    return 0;
}
