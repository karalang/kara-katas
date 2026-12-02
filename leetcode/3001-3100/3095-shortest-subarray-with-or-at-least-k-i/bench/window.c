// LeetCode #3095 bench -- the ★ arm's mirror: a sliding window counting,
// for each of 30 bits, how many of its values hold it.
#include <stdio.h>
#include <stdlib.h>

static long long or_of(const long long *bits) {
    long long out = 0;
    for (int b = 0; b < 30; b++)
        if (bits[b] > 0) out += 1LL << b;
    return out;
}

static long long minimum_subarray_length(const long long *nums, long n, long long k) {
    long long bits[30] = {0};
    long long best = -1;
    long left = 0;
    for (long right = 0; right < n; right++) {
        for (int b = 0; b < 30; b++) bits[b] += (nums[right] >> b) & 1;
        while (left <= right && or_of(bits) >= k) {
            long long length = right - left + 1;
            if (best < 0 || length < best) best = length;
            for (int b = 0; b < 30; b++) bits[b] -= (nums[left] >> b) & 1;
            left++;
        }
    }
    return best;
}

static long long seed = 3095;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 2;
    const long size = 200000;
    long long **cases = malloc(sizeof(long long *) * count);
    for (int c = 0; c < count; c++) {
        cases[c] = malloc(sizeof(long long) * size);
        for (long j = 0; j < size; j++) {
            // each of 20 bits held with chance 1/16
            long long v = 0;
            for (int b = 0; b < 20; b++)
                if (next_random() % 16 == 0) v += 1LL << b;
            cases[c][j] = v;
        }
    }
    long long check = 0;
    for (int i = 0; i < count; i++) {
        long long k = (1LL << 20) - 1 - 4096LL * i;
        check = (check * 31 + minimum_subarray_length(cases[i], size, k) + 1) % 1000000007;
    }
    printf("%d arrays of %ld values: checksum %lld\n", count, size, check);
    for (int c = 0; c < count; c++) free(cases[c]);
    free(cases);
    return 0;
}
