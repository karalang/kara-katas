// LeetCode #3560 bench -- C: the star
// arm (the closed form k * (x - k) on
// the longer log x when x > k, else 0)
// on 5000000 valid triples generated
// in the loop from the LCG (seed
// 3560): k uniform in 2..100000, then
// one mode in three -- both logs at
// most k, the first log in k + 1..2k
// with the second at most k, or the
// mirror image -- so every triple is
// transportable. Generation is inside
// the timed region; the star arm
// itself is O(1), so the loop is
// mostly LCG and checksum work. The
// checksum folds in every answer as
// check = (check * 131 + got %
// 1000000007 + 1) % 1000000007.

#include <stdio.h>

static long long min_cutting_cost(
        long long n, long long m,
        long long k) {
    long long x = n > m ? n : m;
    if (x <= k) return 0;
    return k * (x - k);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3560;
    long long check = 0;
    for (long long c = 0; c < 5000000; c++) {
        long long k = 2
            + next_random(&seed) % 99999;
        long long mode = next_random(&seed) % 3;
        long long n, m;
        if (mode == 0) {
            n = 1 + next_random(&seed) % k;
            m = 1 + next_random(&seed) % k;
        } else if (mode == 1) {
            n = k + 1 + next_random(&seed) % k;
            m = 1 + next_random(&seed) % k;
        } else {
            n = 1 + next_random(&seed) % k;
            m = k + 1 + next_random(&seed) % k;
        }
        long long got =
            min_cutting_cost(n, m, k);
        check = (check * 131
            + got % 1000000007LL + 1)
            % 1000000007LL;
    }
    printf("5000000 cases: checksum %lld\n",
           check);
    return 0;
}
