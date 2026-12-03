// LeetCode #3296 -- the bench, in C, the same as seconds.kara: within T
// seconds a worker with time t lowers the mountain by (isqrt(8 T / t +
// 1) - 1) / 2, and the fewest seconds is the smallest T whose total
// reaches the height, by binary search on T.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t isqrt(int64_t v) {
    int64_t r = (int64_t)sqrt((double)v);
    while (r * r > v) r--;
    while ((r + 1) * (r + 1) <= v) r++;
    return r;
}

static int64_t min_number_of_seconds(int64_t mountain_height, const int64_t *worker_times, size_t n) {
    int64_t fastest = worker_times[0];
    for (size_t i = 1; i < n; i++)
        if (worker_times[i] < fastest) fastest = worker_times[i];
    int64_t low = 1, high = fastest * mountain_height * (mountain_height + 1) / 2;
    while (low < high) {
        int64_t middle = low + (high - low) / 2;
        int64_t lowered = 0;
        for (size_t i = 0; i < n; i++) {
            lowered += (isqrt(8 * (middle / worker_times[i]) + 1) - 1) / 2;
            if (lowered >= mountain_height) break;
        }
        if (lowered >= mountain_height) high = middle;
        else low = middle + 1;
    }
    return low;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 140 cases of a mountain of 100000 and 10000 workers, the
    // constraints' most, with times up to 10^6, all drawn before any is
    // answered
    enum { CASES = 140, N = 10000 };
    seed = 3296;
    int64_t *times = malloc((size_t)CASES * N * sizeof(int64_t));
    for (size_t i = 0; i < (size_t)CASES * N; i++) {
        int64_t high = next_random();
        int64_t low = next_random();
        times[i] = 1 + (high * 32768 + low) % 1000000;
    }
    int64_t total = 0, check = 0;
    for (size_t c = 0; c < CASES; c++) {
        int64_t seconds = min_number_of_seconds(100000, times + c * N, N);
        total += seconds;
        check = (check * 31 + seconds) % 1000000007;
    }
    free(times);
    printf("140 cases of 10000 workers: second sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
