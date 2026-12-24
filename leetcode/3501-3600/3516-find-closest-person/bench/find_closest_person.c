// LeetCode #3516 bench -- C: the star arm
// (compare |x - z| with |y - z|; the
// smaller wins, equality ties) on
// 2000000 random triples, each coordinate
// in 1..=100, from the LCG (seed 3516).
// The arm itself is O(1), so the workload
// is millions of triples and generation
// (three LCG draws per triple) is inside
// the timed region for every
// implementation. The checksum folds in
// each answer.
#include <stdio.h>
#include <stdlib.h>

static long long find_closest_person(long long x, long long y,
                                     long long z) {
    long long d1 = llabs(x - z);
    long long d2 = llabs(y - z);
    if (d1 < d2)
        return 1;
    if (d2 < d1)
        return 2;
    return 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3516;
    long long check = 0;
    for (int c = 0; c < 2000000; c++) {
        long long x = 1 + next_random(&seed) % 100;
        long long y = 1 + next_random(&seed) % 100;
        long long z = 1 + next_random(&seed) % 100;
        long long got = find_closest_person(x, y, z);
        check = (check * 131 + got % 1000000007)
            % 1000000007;
    }
    printf("2000000 random cases: checksum %lld\n", check);
    return 0;
}
