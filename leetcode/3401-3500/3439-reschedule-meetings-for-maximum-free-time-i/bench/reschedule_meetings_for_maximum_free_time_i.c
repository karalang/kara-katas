// LeetCode #3439 bench -- C: the star arm (gaps
// plus a sliding window) on 200 queries from the
// LCG, each with 20000 meetings: one draw per
// meeting gives a gap of r mod 6 and a duration of
// 1 + (r / 6) mod 5, then a trailing gap and k in
// 1..n. The checksum folds in each answer.
// Generation is inside the timed region.
#include <stdio.h>

static long long start_time[20000];
static long long end_time[20000];
static long long gaps[20001];

static long long solve(long long event_time, long long k, int n) {
    long long prev_end = 0;
    for (int i = 0; i < n; i++) {
        gaps[i] = start_time[i] - prev_end;
        prev_end = end_time[i];
    }
    gaps[n] = event_time - prev_end;
    long long width = k;
    if (width < 0) {
        width = 0;
    }
    if (width > n) {
        width = n;
    }
    width += 1;
    long long window = 0;
    for (long long i = 0; i < width; i++) {
        window += gaps[i];
    }
    long long best = window;
    for (int i = (int)width; i < n + 1; i++) {
        window += gaps[i] - gaps[i - width];
        if (window > best) {
            best = window;
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3439;
    long long check = 0;
    for (int q = 0; q < 200; q++) {
        long long at = 0;
        for (int i = 0; i < 20000; i++) {
            long long r = next_random(&seed);
            at += r % 6;
            start_time[i] = at;
            at += 1 + (r / 6) % 5;
            end_time[i] = at;
        }
        long long event_time = at + next_random(&seed) % 6;
        long long k = 1 + next_random(&seed) % 20000;
        long long got = solve(event_time, k, 20000);
        check = (check * 131 + got) % 1000000007LL;
    }
    printf("200 queries: checksum %lld\n", check);
    return 0;
}
