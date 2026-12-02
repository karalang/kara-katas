// LeetCode #2597: The Number of Beautiful Subsets -- the ★ arm in C,
// benched: the same workload as beautiful.kara. C has no ordered map, so
// the numbers are sorted by (remainder mod k, value) and each run of one
// remainder walked in order of value, which visits the groups and their
// values in the order the ordered maps do. O(n log n).

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t sort_k;

static int by_group(const void *pa, const void *pb) {
    int64_t a = *(const int64_t *)pa, b = *(const int64_t *)pb;
    int64_t ra = a % sort_k, rb = b % sort_k;
    if (ra != rb) return ra < rb ? -1 : 1;
    return (a > b) - (a < b);
}

static int64_t beautiful_subsets(const int64_t *nums, int n, int64_t k) {
    int64_t sorted[32];
    for (int i = 0; i < n; i++) sorted[i] = nums[i];
    sort_k = k;
    qsort(sorted, n, sizeof sorted[0], by_group);
    int64_t product = 1;
    int i = 0;
    while (i < n) {
        int64_t rem = sorted[i] % k;
        int64_t left = 1, taken = 0, last = -1;
        while (i < n && sorted[i] % k == rem) {
            int64_t value = sorted[i], copies = 0;
            while (i < n && sorted[i] == value) {
                copies++;
                i++;
            }
            int64_t ways = ((int64_t)1 << copies) - 1;
            int64_t new_left = left + taken;
            int64_t new_taken = (last >= 0 && value - last == k) ? left * ways : (left + taken) * ways;
            left = new_left;
            taken = new_taken;
            last = value;
        }
        product *= left + taken;
    }
    return product - 1;
}

static int64_t seed = 2597;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t nums[18];
    for (int i = 0; i < 18; i++) nums[i] = next_random() % 30 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 2000000; pass++) {
        int64_t i = next_random() % 18;
        nums[i] = next_random() % 30 + 1;
        int64_t k = next_random() % 5 + 1;
        check = (check * 31 + beautiful_subsets(nums, 18, k) + pass) % 1000000007;
    }
    printf("2000000 passes over 18 numbers: checksum %lld\n", (long long)check);
    return 0;
}
