// LeetCode #3134 -- the ★ arm in C: binary search on the median, each
// step a sliding window over an open-addressing hash table of counts.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CAP 262144 /* power of two, over twice the longest array */

static int64_t keys[CAP], vals[CAP];
static char used[CAP];

static uint64_t slot_of(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ULL;
    uint64_t s = h >> 46;
    while (used[s] && keys[s] != key) s = (s + 1) & (CAP - 1);
    return s;
}

/* deletion by backward shift keeps the probe chains whole */
static void erase(uint64_t s) {
    used[s] = 0;
    uint64_t j = s;
    for (;;) {
        j = (j + 1) & (CAP - 1);
        if (!used[j]) return;
        uint64_t home = ((uint64_t)keys[j] * 0x9E3779B97F4A7C15ULL) >> 46;
        int between = (s <= j) ? (s < home && home <= j) : (s < home || home <= j);
        if (!between) {
            keys[s] = keys[j];
            vals[s] = vals[j];
            used[s] = 1;
            used[j] = 0;
            s = j;
        }
    }
}

static int64_t at_most(const int64_t *nums, int64_t n, int64_t k) {
    memset(used, 0, sizeof used);
    int64_t size = 0, count = 0, start = 0;
    for (int64_t end = 0; end < n; end++) {
        uint64_t s = slot_of(nums[end]);
        if (!used[s]) { used[s] = 1; keys[s] = nums[end]; vals[s] = 0; size++; }
        vals[s]++;
        while (size > k) {
            uint64_t g = slot_of(nums[start]);
            if (--vals[g] == 0) { erase(g); size--; }
            start++;
        }
        count += end - start + 1;
    }
    return count;
}

static int64_t median_of_uniqueness_array(const int64_t *nums, int64_t n) {
    int64_t place = (n * (n + 1) / 2 - 1) / 2;
    int64_t low = 1, high = n;
    while (low < high) {
        int64_t mid = (low + high) / 2;
        if (at_most(nums, n, mid) > place) high = mid;
        else low = mid + 1;
    }
    return low;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t tops[10] = {10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000, 100000};
    const int64_t n = 100000;
    int64_t seed = 3134;
    int64_t *arrays[10];
    for (int t = 0; t < 10; t++) {
        arrays[t] = malloc(n * sizeof(int64_t));
        for (int64_t i = 0; i < n; i++) {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            arrays[t][i] = 1 + (a * 32768 + b) % tops[t];
        }
    }
    int64_t check = 0;
    for (int t = 0; t < 10; t++) check = (check * 31 + median_of_uniqueness_array(arrays[t], n)) % 1000000007;
    printf("10 arrays of %lld values: checksum %lld\n", (long long)n, (long long)check);
    for (int t = 0; t < 10; t++) free(arrays[t]);
    return 0;
}
