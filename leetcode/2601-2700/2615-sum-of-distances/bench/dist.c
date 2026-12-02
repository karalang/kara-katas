// LeetCode #2615: Sum of Distances -- the ★ arm in C, benched: the
// indices grouped by value (a counting pass and one array of places, in
// increasing order within each value, since the values are at most 1000),
// each group answered from the sums before and after each place, and the
// same workload as dist.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 50000
#define TOP 1000

static int64_t seed = 2615;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t start[TOP + 2];
static int64_t places[N];

static void distance(const int64_t *nums, int64_t n, int64_t *answer) {
    for (int64_t v = 0; v <= TOP + 1; v++) start[v] = 0;
    for (int64_t i = 0; i < n; i++) start[nums[i] + 1]++;
    for (int64_t v = 1; v <= TOP + 1; v++) start[v] += start[v - 1];
    int64_t fill[TOP + 1];
    for (int64_t v = 0; v <= TOP; v++) fill[v] = start[v];
    for (int64_t i = 0; i < n; i++) places[fill[nums[i]]++] = i;
    for (int64_t v = 0; v <= TOP; v++) {
        int64_t lo = start[v], hi = start[v + 1], m = hi - lo;
        int64_t after = 0, before = 0;
        for (int64_t k = lo; k < hi; k++) after += places[k];
        for (int64_t k = 0; k < m; k++) {
            int64_t p = places[lo + k];
            after -= p;
            answer[p] = p * k - before + after - p * (m - k - 1);
            before += p;
        }
    }
}

int main(void) {
    static int64_t nums[N], answer[N];
    for (int64_t i = 0; i < N; i++) nums[i] = next_random() % TOP + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int j = 0; j < 50; j++) {
            int64_t hi = next_random();
            int64_t at = (hi * 32768 + next_random()) % N;
            nums[at] = next_random() % TOP + 1;
        }
        distance(nums, N, answer);
        int64_t total = 0;
        for (int64_t i = 0; i < N; i++) total += answer[i];
        check = (check * 31 + total % 1000000007 + pass) % 1000000007;
    }
    printf("200 passes over 50000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
