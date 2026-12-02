// LeetCode #2560 bench, C: the ★ arm (a binary search on the capability,
// each test a greedy count) over 20 streets of 20000 houses, 3 passes.
#include <stdint.h>
#include <stdio.h>

#define STREETS 20
#define HOUSES 20000

static int64_t seed = 2560;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int64_t robs(const int64_t *nums, int64_t n, int64_t cap) {
    int64_t count = 0, i = 0;
    while (i < n) {
        if (nums[i] <= cap) {
            count++;
            i += 2;
        } else {
            i++;
        }
    }
    return count;
}

static int64_t min_capability(const int64_t *nums, int64_t n, int64_t k) {
    int64_t lo = nums[0], hi = nums[0];
    for (int64_t i = 1; i < n; i++) {
        if (nums[i] < lo) lo = nums[i];
        if (nums[i] > hi) hi = nums[i];
    }
    while (lo < hi) {
        int64_t mid = lo + (hi - lo) / 2;
        if (robs(nums, n, mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

int main(void) {
    static int64_t streets[STREETS][HOUSES];
    for (int s = 0; s < STREETS; s++)
        for (int i = 0; i < HOUSES; i++) streets[s][i] = wide_random() % 1000000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 3; pass++) {
        int64_t start = check % STREETS, k = 2000 + pass * 3000;
        for (int64_t i = 0; i < STREETS; i++) {
            int64_t a = min_capability(streets[(start + i) % STREETS], HOUSES, k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    printf("3 passes over 20 streets of 20000 houses: checksum %lld\n", (long long)check);
    return 0;
}
