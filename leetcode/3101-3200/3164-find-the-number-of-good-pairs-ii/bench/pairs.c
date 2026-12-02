// Mirror of pairs.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3164;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t value(int64_t top) {
    int64_t hi = next_random();
    int64_t lo = next_random();
    return 1 + (hi * 32768 + lo) % top;
}

#define N 100000

static int64_t number_of_pairs(const int64_t *nums1, const int64_t *nums2, int64_t n, int64_t m,
                               int64_t k) {
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++) {
        if (nums1[i] / k > top) top = nums1[i] / k;
    }
    int64_t *quotients = calloc(top + 1, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) {
        if (nums1[i] % k == 0) quotients[nums1[i] / k]++;
    }
    int64_t *copies = calloc(top + 1, sizeof(int64_t));
    for (int64_t j = 0; j < m; j++) {
        if (nums2[j] <= top) copies[nums2[j]]++;
    }
    int64_t good = 0;
    for (int64_t b = 1; b <= top; b++) {
        if (copies[b] == 0) continue;
        for (int64_t multiple = b; multiple <= top; multiple += b) {
            good += copies[b] * quotients[multiple];
        }
    }
    free(quotients);
    free(copies);
    return good;
}

int main(void) {
    static int64_t nums1[10][N], nums2[10][N];
    int64_t ks[10];
    const int64_t tops[5] = {1000000, 100000, 10000, 1000, 100};
    for (int c = 0; c < 10; c++) {
        for (int i = 0; i < N; i++) nums1[c][i] = value(1000000);
        for (int i = 0; i < N; i++) nums2[c][i] = value(tops[c % 5]);
        ks[c] = 1 + c % 2;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 10; c++) {
        int64_t pairs = number_of_pairs(nums1[c], nums2[c], N, N, ks[c]);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    printf("10 cases of 100000 and 100000 values: %lld good pairs, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}
