// LeetCode #3086 bench -- the ★ arm's mirror: the run of up to 3 and the
// made ones, or every change used and the best window by prefix sums.
#include <stdio.h>
#include <stdlib.h>

static long long min_ll(long long a, long long b) { return a < b ? a : b; }
static long long max_ll(long long a, long long b) { return a > b ? a : b; }

static long long minimum_moves(const long long *nums, long n, long long k, long long max_changes) {
    long long run = 0, longest = 0;
    long long *ones = malloc(sizeof(long long) * (n > 0 ? n : 1));
    long m_ones = 0;
    for (long i = 0; i < n; i++) {
        if (nums[i] == 1) {
            run++;
            ones[m_ones++] = i;
        } else {
            run = 0;
        }
        longest = max_ll(longest, run);
    }
    long long near = min_ll(min_ll(longest, 3), k);
    if (near + max_changes >= k) {
        free(ones);
        return max_ll(near - 1, 0) + 2 * (k - near);
    }
    long need = (long)(k - max_changes);
    long long *prefix = malloc(sizeof(long long) * (m_ones + 1));
    prefix[0] = 0;
    for (long i = 0; i < m_ones; i++) prefix[i + 1] = prefix[i] + ones[i];
    long long best = 0x7fffffffffffffffLL;
    for (long l = 0; l < m_ones - need + 1; l++) {
        long r = l + need;
        long m = l + need / 2;
        long long left = ones[m] * (m - l) - (prefix[m] - prefix[l]);
        long long right = (prefix[r] - prefix[m + 1]) - ones[m] * (r - m - 1);
        best = min_ll(best, left + right);
    }
    free(ones);
    free(prefix);
    return best + 2 * max_changes;
}

static long long seed = 3086;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 8, rounds = 3;
    const long size = 400000;
    long long **cases = malloc(sizeof(long long *) * count);
    for (int c = 0; c < count; c++) {
        cases[c] = malloc(sizeof(long long) * size);
        for (long j = 0; j < size; j++) cases[c][j] = next_random() % 2 == 0 ? 1 : 0;
    }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int i = 0; i < count; i++) {
            long long k = 1000 * (round + 1) + 37 * i;
            long long changes = 10 * i + round;
            check = (check * 31 + minimum_moves(cases[i], size, k, changes) % 1000000007) % 1000000007;
        }
    printf("%d arrays of %ld places, %d rounds: checksum %lld\n", count, size, rounds, check);
    for (int c = 0; c < count; c++) free(cases[c]);
    free(cases);
    return 0;
}
