// LeetCode #3511 bench -- C: the star arm
// (prefix sums, collect bad length-3/4/5
// windows as (right, left) intervals, qsort by
// right then left, greedy right-end hitting)
// on 20 random cases of 100000 values in
// -1000000000..=1000000000 from the LCG (seed
// 3511; each value combining two LCG outputs).
// Generation is inside the timed region. The
// checksum folds in every answer.
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static long long nums[N];
static long long pref[N + 1];
static long long bad_right[3 * N];
static long long bad_left[3 * N];

static int cmp_interval(const void *a, const void *b) {
    long long ia = *(const long long *)a;
    long long ib = *(const long long *)b;
    if (bad_right[ia] != bad_right[ib])
        return bad_right[ia] < bad_right[ib] ? -1 : 1;
    if (bad_left[ia] != bad_left[ib])
        return bad_left[ia] < bad_left[ib] ? -1 : 1;
    return 0;
}

static long long order[3 * N];

static long long make_positive(void) {
    pref[0] = 0;
    for (int i = 0; i < N; i++)
        pref[i + 1] = pref[i] + nums[i];
    long long m = 0;
    for (int len = 3; len <= 5; len++) {
        for (int start = 0; start + len <= N; start++) {
            if (pref[start + len] - pref[start] <= 0) {
                bad_right[m] = start + len - 1;
                bad_left[m] = start;
                order[m] = m;
                m++;
            }
        }
    }
    qsort(order, (size_t)m, sizeof(long long),
          cmp_interval);
    long long ops = 0;
    long long last = -1;
    for (long long k = 0; k < m; k++) {
        long long i = order[k];
        if (last < bad_left[i]) {
            ops++;
            last = bad_right[i];
        }
    }
    return ops;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long next_big(long long *seed) {
    long long hi = next_random(seed);
    long long lo = next_random(seed);
    return (hi * 32768 + lo) % 2000000001 - 1000000000;
}

int main(void) {
    long long seed = 3511;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = next_big(&seed);
        check = (check * 131 + make_positive())
            % 1000000007;
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
