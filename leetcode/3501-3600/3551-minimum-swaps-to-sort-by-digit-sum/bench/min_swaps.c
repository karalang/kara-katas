// LeetCode #3551 bench -- C: the
// star arm (sort (digit sum, value)
// pairs, map each value to its
// destination index, answer n minus
// the cycle count) on 200 arrays of
// n = 10000 distinct values generated
// in the loop from the LCG (seed
// 3551). Element i starts as
// (i + 1) * 90000 plus a jitter draw
// below 90000 -- disjoint ranges, so
// the values are distinct and below
// 10^9 -- and a Fisher-Yates shuffle
// driven by the same LCG permutes
// them. Generation is inside the
// timed region. The checksum folds
// in every answer as check = (check *
// 131 + got + 1) % 1000000007.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 10000
#define TABLE_SIZE 32768

typedef struct {
    long long digit_sum;
    long long value;
} Pair;

static long long digit_sum_of(long long x) {
    long long total = 0;
    while (x > 0) {
        total += x % 10;
        x /= 10;
    }
    return total;
}

static int pair_cmp(const void *a,
                    const void *b) {
    const Pair *pa = (const Pair *)a;
    const Pair *pb = (const Pair *)b;
    if (pa->digit_sum != pb->digit_sum)
        return pa->digit_sum < pb->digit_sum
            ? -1 : 1;
    if (pa->value != pb->value)
        return pa->value < pb->value
            ? -1 : 1;
    return 0;
}

/* Destination map: open addressing,
   key 0 is the empty sentinel (every
   generated value is at least 90000). */
static long long table_keys[TABLE_SIZE];
static long long table_vals[TABLE_SIZE];

static unsigned long long slot_of(
        long long key) {
    return (unsigned long long)key
        * 2654435761ULL
        & (TABLE_SIZE - 1);
}

static void table_insert(long long key,
                         long long val) {
    unsigned long long slot = slot_of(key);
    while (table_keys[slot] != 0
            && table_keys[slot] != key)
        slot = (slot + 1) & (TABLE_SIZE - 1);
    table_keys[slot] = key;
    table_vals[slot] = val;
}

static long long table_get(long long key) {
    unsigned long long slot = slot_of(key);
    while (table_keys[slot] != key)
        slot = (slot + 1) & (TABLE_SIZE - 1);
    return table_vals[slot];
}

static long long min_swaps(
        const long long *nums, long long n) {
    static Pair pairs[N];
    static unsigned char visited[N];
    for (long long i = 0; i < n; i++) {
        pairs[i].digit_sum =
            digit_sum_of(nums[i]);
        pairs[i].value = nums[i];
    }
    qsort(pairs, (size_t)n, sizeof(Pair),
          pair_cmp);
    memset(table_keys, 0, sizeof(table_keys));
    for (long long i = 0; i < n; i++)
        table_insert(pairs[i].value, i);
    memset(visited, 0, (size_t)n);
    long long cycles = 0;
    for (long long i = 0; i < n; i++) {
        if (!visited[i]) {
            cycles++;
            long long j = i;
            while (!visited[j]) {
                visited[j] = 1;
                j = table_get(nums[j]);
            }
        }
    }
    return n - cycles;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long n = N;
    long long seed = 3551;
    long long check = 0;
    static long long nums[N];
    for (long long c = 0; c < 200; c++) {
        for (long long i = 0; i < n; i++)
            nums[i] = (i + 1) * 90000
                + next_random(&seed) % 90000;
        for (long long i = n - 1; i >= 1;
             i--) {
            long long j =
                next_random(&seed) % (i + 1);
            long long tmp = nums[i];
            nums[i] = nums[j];
            nums[j] = tmp;
        }
        long long got = min_swaps(nums, n);
        check = (check * 131 + got + 1)
            % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n",
           check);
    return 0;
}
