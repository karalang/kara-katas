// LeetCode #3224 -- a difference array over the target gap X. A pair
// (a, b) with a <= b costs nothing when X = b - a; one change reaches
// any X up to max(b, k - a); past that it needs two. Each pair adds its
// cost over the X axis as four steps, and a running sum over 0..=k
// finds the cheapest X. O(n + k)
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t min_changes(const int64_t *nums, int64_t n, int64_t k) {
    int64_t *steps = calloc((size_t)(k + 2), sizeof(int64_t));
    for (int64_t i = 0; i < n / 2; i++) {
        int64_t a = nums[i], b = nums[n - 1 - i];
        int64_t low = a < b ? a : b, high = a < b ? b : a;
        int64_t gap = high - low;
        int64_t reach = high > k - low ? high : k - low;
        steps[0] += 1;
        steps[gap] -= 1;
        steps[gap + 1] += 1;
        steps[reach + 1] += 1;
    }
    int64_t best = n, cost = 0;
    for (int64_t x = 0; x <= k; x++) {
        cost += steps[x];
        if (cost < best) best = cost;
    }
    free(steps);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t draw(int64_t top, int64_t *seed) {
    int64_t a = next_random(seed);
    return (a * 32768 + next_random(seed)) % (top + 1);
}

int main(void) {
    enum { ARRAYS = 10, N = 100000 };
    int64_t seed = 3224;
    int64_t *arrays[ARRAYS];
    for (int r = 0; r < ARRAYS; r++) {
        int64_t *nums = malloc(N * sizeof(int64_t));
        for (int i = 0; i < N; i++) nums[i] = draw(100000, &seed);
        for (int i = 0; i < 25000; i++) {
            int64_t v = nums[2 * i] + next_random(&seed) % 50;
            nums[99999 - 2 * i] = v < 100000 ? v : 100000;
        }
        arrays[r] = nums;
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 15; round++) {
        for (int r = 0; r < ARRAYS; r++) {
            int64_t changes = min_changes(arrays[r], N, 100000);
            total += changes;
            check = (check * 31 + changes) % 1000000007;
        }
    }
    printf("10 arrays of 100000 values, 15 rounds: change sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int r = 0; r < ARRAYS; r++) free(arrays[r]);
    return 0;
}
