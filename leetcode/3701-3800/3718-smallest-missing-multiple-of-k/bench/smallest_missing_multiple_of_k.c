/* Bench for LeetCode #3718: the star
 * arm on 6000 cases generated in the
 * loop, each 100 values in 1..100 and a
 * k in 1..20 from the LCG seeded 3718
 * (state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536),
 * continuing across cases; k is drawn
 * after the values. Each case builds a
 * hash set of the values (open
 * addressing, 256 slots, linear probing,
 * -1 for empty) and walks the multiples
 * of k to the first missing one;
 * generation is inside the timed region
 * for every implementation. The sink
 * folds each answer with fold(check,
 * ans) = (check * 131 + ans) % 1000000007
 * and prints "6000 cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define N 100
#define SLOTS 256

static unsigned slot_of(long long x) {
    return (unsigned)(x * 2654435761LL)
        & (SLOTS - 1);
}

static void set_insert(long long *set,
                       long long x) {
    unsigned i = slot_of(x);
    while (set[i] != -1 && set[i] != x)
        i = (i + 1) & (SLOTS - 1);
    set[i] = x;
}

static int set_contains(long long *set,
                        long long x) {
    unsigned i = slot_of(x);
    while (set[i] != -1) {
        if (set[i] == x) return 1;
        i = (i + 1) & (SLOTS - 1);
    }
    return 0;
}

static long long smallest_missing_multiple(
        long long *nums, long long k) {
    long long set[SLOTS];
    memset(set, -1, sizeof(set));
    for (int i = 0; i < N; i++)
        set_insert(set, nums[i]);
    long long m = k;
    while (set_contains(set, m)) m += k;
    return m;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3718;
    long long check = 0;
    long long nums[N];
    for (int c = 0; c < 6000; c++) {
        for (int t = 0; t < N; t++)
            nums[t] = 1 + next_random(&seed) % 100;
        long long k = 1 + next_random(&seed) % 20;
        check = (check * 131
            + smallest_missing_multiple(nums, k))
            % 1000000007LL;
    }
    printf("6000 cases: checksum %lld\n", check);
    return 0;
}
