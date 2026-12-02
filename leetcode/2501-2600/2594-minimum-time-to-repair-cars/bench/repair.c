// LeetCode #2594: Minimum Time to Repair Cars -- the ★ arm in C, benched:
// the same binary search, the integer square root taken from `sqrt` and
// corrected by a step either way, and the same workload as repair.kara.

#include <math.h>
#include <stdint.h>
#include <stdio.h>

#define MECHANICS 10000
#define TEAMS 4

static int64_t isqrt64(int64_t x) {
    int64_t r = (int64_t)sqrt((double)x);
    while (r * r > x) r--;
    while ((r + 1) * (r + 1) <= x) r++;
    return r;
}

static int64_t repairable(const int64_t *ranks, int64_t n, int64_t t) {
    int64_t done = 0;
    for (int64_t i = 0; i < n; i++) done += isqrt64(t / ranks[i]);
    return done;
}

static int64_t repair_cars(const int64_t *ranks, int64_t n, int64_t cars) {
    int64_t best = ranks[0];
    for (int64_t i = 1; i < n; i++)
        if (ranks[i] < best) best = ranks[i];
    int64_t lo = 1, hi = best * cars * cars;
    while (lo < hi) {
        int64_t mid = lo + (hi - lo) / 2;
        if (repairable(ranks, n, mid) >= cars) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

static int64_t seed = 2594;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t teams[TEAMS][MECHANICS];

int main(void) {
    for (int t = 0; t < TEAMS; t++)
        for (int i = 0; i < MECHANICS; i++) teams[t][i] = next_random() % 100 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 20; pass++) {
        for (int t = 0; t < TEAMS; t++) {
            int64_t at = next_random() % MECHANICS;
            teams[t][at] = next_random() % 100 + 1;
        }
        int64_t start = check % TEAMS;
        for (int i = 0; i < TEAMS; i++)
            check = (check * 31 + repair_cars(teams[(start + i) % TEAMS], MECHANICS, 1000000) + pass) % 1000000007;
    }
    printf("20 passes over 4 teams of 10000 mechanics, 10^6 cars: checksum %lld\n", (long long)check);
    return 0;
}
