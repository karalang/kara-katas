// LeetCode #2951: Find the Peaks -- C mirror of peaks.kara (★): every
// inner index checked against its two neighbours, into a fresh array.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t *find_peaks(const int64_t *m, int64_t n, int64_t *len) {
    int64_t *peaks = malloc(sizeof(int64_t) * n);
    *len = 0;
    for (int64_t i = 1; i < n - 1; i++)
        if (m[i] > m[i - 1] && m[i] > m[i + 1]) peaks[(*len)++] = i;
    return peaks;
}

static int64_t seed = 2951;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 100000, rounds = 5;
    int64_t *heights = malloc(sizeof(int64_t) * 100 * count);
    for (int64_t k = 0; k < 100 * count; k++) heights[k] = 1 + next_random() % 100;
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++) {
            int64_t len;
            int64_t *peaks = find_peaks(heights + 100 * c, 100, &len);
            check = (check * 31 + len + round) % 1000000007;
            if (len > 0) check = (check * 31 + peaks[len - 1]) % 1000000007;
            free(peaks);
        }
    printf("%lld ranges of 100 heights, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(heights);
    return 0;
}
