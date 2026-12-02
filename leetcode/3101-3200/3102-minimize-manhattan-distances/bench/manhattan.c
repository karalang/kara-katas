// LeetCode #3102 bench -- the ★ arm's mirror: turned 45 degrees, only the
// four extremes of x + y and x - y are worth removing; each such
// removal's spreads measured again over the rest.
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

static long long spread_without(const long long *xs, const long long *ys, long n, long skip) {
    long long sum_low = LLONG_MAX, sum_high = LLONG_MIN, diff_low = LLONG_MAX, diff_high = LLONG_MIN;
    for (long i = 0; i < n; i++) {
        if (i == skip) continue;
        long long s = xs[i] + ys[i], d = xs[i] - ys[i];
        if (s < sum_low) sum_low = s;
        if (s > sum_high) sum_high = s;
        if (d < diff_low) diff_low = d;
        if (d > diff_high) diff_high = d;
    }
    long long a = sum_high - sum_low, b = diff_high - diff_low;
    return a > b ? a : b;
}

static long long minimum_distance(const long long *xs, const long long *ys, long n) {
    // the first least, and the last greatest, as min_by_key and max_by_key
    long sum_min = 0, sum_max = 0, diff_min = 0, diff_max = 0;
    for (long i = 1; i < n; i++) {
        long long s = xs[i] + ys[i], d = xs[i] - ys[i];
        if (s < xs[sum_min] + ys[sum_min]) sum_min = i;
        if (s >= xs[sum_max] + ys[sum_max]) sum_max = i;
        if (d < xs[diff_min] - ys[diff_min]) diff_min = i;
        if (d >= xs[diff_max] - ys[diff_max]) diff_max = i;
    }
    long candidates[4] = {sum_min, sum_max, diff_min, diff_max};
    long long best = LLONG_MAX;
    for (int c = 0; c < 4; c++) {
        long long v = spread_without(xs, ys, n, candidates[c]);
        if (v < best) best = v;
    }
    return best;
}

static long long seed = 3102;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static long long coordinate(long long limit) {
    long long high = next_random();
    long long low = next_random();
    return 1 + (high * 32768 + low) % limit;
}

int main(void) {
    const int count = 20;
    const long size = 100000;
    long long *xs = malloc(sizeof(long long) * count * size);
    long long *ys = malloc(sizeof(long long) * count * size);
    for (long j = 0; j < count * size; j++) {
        xs[j] = coordinate(100000000);
        ys[j] = coordinate(100000000);
    }
    long long check = 0;
    for (int c = 0; c < count; c++)
        check = (check * 31 + minimum_distance(xs + c * size, ys + c * size, size)) % 1000000007;
    printf("%d sets of %ld points: checksum %lld\n", count, size, check);
    free(xs);
    free(ys);
    return 0;
}
