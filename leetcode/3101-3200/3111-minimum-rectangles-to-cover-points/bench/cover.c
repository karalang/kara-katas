// LeetCode #3111 bench -- the ★ arm: x sorted, the leftmost point not
// yet covered starts a rectangle reaching x + w.
#include <stdio.h>
#include <stdlib.h>

static int compare(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long min_rectangles_to_cover_points(const long long *points, long n, long long w, long long *xs) {
    for (long i = 0; i < n; i++) xs[i] = points[2 * i];
    qsort(xs, n, sizeof(long long), compare);
    long long count = 0, reach = -1;
    for (long i = 0; i < n; i++) {
        if (xs[i] > reach) {
            count++;
            reach = xs[i] + w;
        }
    }
    return count;
}

static long long seed = 3111;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 12;
    const long n = 200000;
    long long *cases = malloc(sizeof(long long) * 2 * n * count);
    for (long j = 0; j < (long)count * n; j++) {
        long long high = next_random();
        long long low = next_random();
        cases[2 * j] = (high * 32768 + low) % 1000000001;
        cases[2 * j + 1] = next_random();
    }
    long long *xs = malloc(sizeof(long long) * n);
    long long check = 0;
    for (int r = 0; r < count; r++) {
        // w = 0, every distinct x its own rectangle, and w = 5000 (r + 1)
        long long ws[2] = {0, 5000LL * (r + 1)};
        for (int t = 0; t < 2; t++)
            check = (check * 31 + min_rectangles_to_cover_points(cases + 2L * r * n, n, ws[t], xs)) % 1000000007;
    }
    printf("%d sets of %ld points, 2 widths each: checksum %lld\n", count, n, check);
    free(xs);
    free(cases);
    return 0;
}
