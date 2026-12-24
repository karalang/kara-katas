// LeetCode #3487 bench -- C: the star arm (one pass
// with a set of the positive values already counted,
// tracking the largest element for the no-positive
// case) on 100 random instances of n = 20000 values in
// -5000..5000 from the LCG (seed 3487). The value range
// is widened past the constraints (-100..100) so the
// set holds thousands of distinct positives instead of
// saturating at 100. The set is a flat open-addressing
// hash table where the other mirrors use a set type.
// Generation is inside the timed region. The checksum
// folds in each answer (+ 100, as in the harness).
#include <stdio.h>
#include <string.h>

#define N 20000
#define TABLE 32768

static long long nums[N];
static long long table_key[TABLE];
static char table_used[TABLE];

// insert x; return 1 when it was not already present
static int insert_new(long long x) {
    unsigned long long slot =
        (unsigned long long)(x * 2654435761LL) & (TABLE - 1);
    while (table_used[slot] && table_key[slot] != x) {
        slot = (slot + 1) & (TABLE - 1);
    }
    if (table_used[slot]) {
        return 0;
    }
    table_used[slot] = 1;
    table_key[slot] = x;
    return 1;
}

static long long max_sum(void) {
    memset(table_used, 0, sizeof table_used);
    long long total = 0;
    long long best = nums[0];
    for (int i = 0; i < N; i++) {
        long long x = nums[i];
        if (x > best) {
            best = x;
        }
        if (x > 0 && insert_new(x)) {
            total += x;
        }
    }
    return best <= 0 ? best : total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3487;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < N; i++) {
            nums[i] = next_random(&seed) % 10001 - 5000;
        }
        check = (check * 131 + max_sum() + 100) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}
