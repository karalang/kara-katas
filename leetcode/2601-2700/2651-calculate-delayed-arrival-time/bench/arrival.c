// LeetCode #2651: Calculate Delayed Arrival Time -- the ★ arm in C,
// benched: the hours added and the day's 24 taken off by a remainder,
// asked of every flight in a board, and the same workload as
// arrival.kara.

#include <stdint.h>
#include <stdio.h>

#define N 1000000

static int64_t seed = 2651;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t find_delayed_arrival_time(int64_t arrival, int64_t delayed) {
    return (arrival + delayed) % 24;
}

static int64_t arrivals[N], delays[N];

int main(void) {
    for (int i = 0; i < N; i++) {
        arrivals[i] = next_random() % 23 + 1;
        delays[i] = next_random() % 24 + 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int k = 0; k < 100; k++) {
            int64_t hi = next_random();
            int64_t i = (hi * 32768 + next_random()) % N;
            delays[i] = next_random() % 24 + 1;
        }
        int64_t total = 0;
        for (int i = 0; i < N; i++) total += find_delayed_arrival_time(arrivals[i], delays[i]);
        check = (check * 1009 + total + pass) % 1000000007;
    }
    printf("200 passes over 1000000 flights: checksum %lld\n", (long long)check);
    return 0;
}
