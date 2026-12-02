// LeetCode #1870: Minimum Speed to Arrive on Time -- the bench in C: the
// same ★ algorithm and workload as min_speed_on_time.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 1870;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static double hours_at(const int64_t *dist, int n, int64_t speed) {
    int64_t whole = 0;
    for (int i = 0; i < n - 1; i++) whole += (dist[i] + speed - 1) / speed;
    return (double)whole + (double)dist[n - 1] / (double)speed;
}

static int64_t min_speed_on_time(const int64_t *dist, int n, double hour) {
    int64_t lo = 1, hi = 10000000;
    if (hours_at(dist, n, hi) > hour) return -1;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (hours_at(dist, n, mid) <= hour) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

int main(void) {
    static int64_t lists[200][1000];
    for (int k = 0; k < 200; k++)
        for (int i = 0; i < 1000; i++) lists[k][i] = 1 + next_random() % 100000;
    int64_t check = 0;
    for (int64_t call = 0; call < 10000; call++) {
        int64_t r = check * 7 + call;
        int64_t hundredths = 99901 + r % 200000;
        int64_t speed = min_speed_on_time(lists[r % 200], 1000, (double)hundredths / 100.0);
        check = (check * 31 + speed + 1) % 1000000007;
    }
    printf("10000 calls: checksum %lld\n", (long long)check);
    return 0;
}
