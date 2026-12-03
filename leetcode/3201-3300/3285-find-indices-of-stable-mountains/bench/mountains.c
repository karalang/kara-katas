// LeetCode #3285 -- the bench, in C, the same as mountains.kara: keep
// each i from 1 on whose left neighbour is higher than the threshold,
// into a freshly allocated array per answer, as the others allocate a
// vector.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t *stable_mountains(const int64_t *height, int n, int64_t threshold, int *count) {
    int64_t *stable = malloc(sizeof(int64_t) * n);
    int k = 0;
    for (int i = 1; i < n; i++)
        if (height[i - 1] > threshold) stable[k++] = i;
    *count = k;
    return stable;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 12000 ranges of 100 mountains from 1 to 100, the constraints'
    // most, all drawn before any is answered; each asked with every
    // threshold from 1 to 100
    int64_t seed = 3285;
    static int64_t ranges[12000][100];
    for (int r = 0; r < 12000; r++)
        for (int i = 0; i < 100; i++) ranges[r][i] = 1 + next_random(&seed) % 100;
    int64_t count = 0, check = 0;
    for (int r = 0; r < 12000; r++) {
        for (int64_t threshold = 1; threshold <= 100; threshold++) {
            int k;
            int64_t *stable = stable_mountains(ranges[r], 100, threshold, &k);
            count += k;
            if (k > 0) check = (check * 31 + stable[k - 1]) % 1000000007;
            free(stable);
        }
    }
    printf("12000 ranges, 100 thresholds: %lld stable mountains, checksum %lld\n", (long long)count, (long long)check);
    return 0;
}
