// LeetCode #3507 bench -- C: the star arm
// (while some adjacent pair is out of order,
// merge the leftmost minimum-sum adjacent
// pair, found by a strict-< scan, and shift
// the tail left over the removed element) on
// 6000 random cases of 50 values in
// -1000..=1000 from the LCG (seed 3507).
// Generation is inside the timed region. The
// checksum folds in each answer.
#include <stdio.h>

#define N 50

static long long minimum_pair_removal(long long *a, int n) {
    long long ops = 0;
    for (;;) {
        int sorted = 1;
        for (int i = 0; i + 1 < n; i++) {
            if (a[i] > a[i + 1]) {
                sorted = 0;
                break;
            }
        }
        if (sorted)
            return ops;
        int best_i = 0;
        long long best = a[0] + a[1];
        for (int i = 1; i + 1 < n; i++) {
            long long s = a[i] + a[i + 1];
            if (s < best) {
                best = s;
                best_i = i;
            }
        }
        a[best_i] = best;
        for (int i = best_i + 1; i + 1 < n; i++)
            a[i] = a[i + 1];
        n--;
        ops++;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3507;
    long long check = 0;
    for (int c = 0; c < 6000; c++) {
        long long a[N];
        for (int i = 0; i < N; i++)
            a[i] = -1000 + next_random(&seed) % 2001;
        long long got = minimum_pair_removal(a, N);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    printf("6000 random cases: checksum %lld\n", check);
    return 0;
}
