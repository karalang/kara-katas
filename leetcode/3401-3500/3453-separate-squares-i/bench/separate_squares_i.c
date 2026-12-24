// LeetCode #3453 bench -- C: the star arm (binary search on
// the line height, 60 literal area-below passes per case) on
// 100 random cases from the LCG: 1000..2000 squares each, x
// and y in 0..999999, side in 1..1000. The checksum folds in
// each answer scaled to 5 decimals. Squares live in one flat
// malloc'd buffer of triples, reused across cases.
#include <stdio.h>
#include <stdlib.h>

static double area_below(const long long *squares, long long n, double line) {
    double below = 0.0;
    for (long long i = 0; i < n; i++) {
        double side = (double)squares[3 * i + 2];
        double height = line - (double)squares[3 * i + 1];
        if (height < 0.0) height = 0.0;
        if (height > side) height = side;
        below += side * height;
    }
    return below;
}

static double separate_squares_i(const long long *squares, long long n) {
    double total = 0.0;
    double lo = (double)squares[1];
    double hi = (double)(squares[1] + squares[2]);
    for (long long i = 0; i < n; i++) {
        double side = (double)squares[3 * i + 2];
        total += side * side;
        double y = (double)squares[3 * i + 1];
        double top = (double)(squares[3 * i + 1] + squares[3 * i + 2]);
        if (y < lo) lo = y;
        if (top > hi) hi = top;
    }
    double half = total / 2.0;
    for (int it = 0; it < 60; it++) {
        double mid = (lo + hi) / 2.0;
        if (area_below(squares, n, mid) < half) {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    return hi;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3453;
    long long check = 0;
    long long *squares = malloc(2000 * 3 * sizeof(long long));
    for (int c = 0; c < 100; c++) {
        long long n = 1000 + next_random(&seed) % 1001;
        for (long long i = 0; i < n; i++) {
            squares[3 * i] = next_random(&seed) % 1000000;
            squares[3 * i + 1] = next_random(&seed) % 1000000;
            squares[3 * i + 2] = 1 + next_random(&seed) % 1000;
        }
        long long scaled =
            (long long)(separate_squares_i(squares, n) * 100000.0 + 0.500001);
        check = (check * 131 + scaled) % 1000000007;
    }
    free(squares);
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}
