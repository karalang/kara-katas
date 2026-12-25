// LeetCode #3548 bench -- C: the star
// arm (prefix sums swept in both cut
// directions, a value-frequency table
// for each side of the cut, and the
// rectangle characterization of
// removable cells) on 200 grids of
// 60x60 cells, values 1..100000 drawn
// row by row from the LCG (seed 3548).
// Generation is inside the timed
// region. The checksum folds in every
// answer bit (1 for true, 0 for
// false) as check = (check * 131 +
// bit + 1) % 1000000007. C has no hash
// table in the standard library, so
// each frequency map is the small
// open-addressing table below (linear
// probing, key 0 marks an empty slot --
// cell values are positive); a grid
// holds at most 3600 distinct values,
// far under the table size, so no
// growth is needed.

#include <stdio.h>
#include <string.h>

#define SIDE 60
#define TABLE_SIZE 16384

static long long grid[SIDE][SIDE];

typedef struct {
    long long key;
    long long value;
} Entry;

static Entry freq_a[TABLE_SIZE];
static Entry freq_b[TABLE_SIZE];

static Entry *slot_for(Entry *table,
                       long long key) {
    unsigned long long i =
        (unsigned long long)key
            * 11400714819323198485ULL
        >> 50;
    while (table[i].key != 0
           && table[i].key != key)
        i = (i + 1) % TABLE_SIZE;
    return &table[i];
}

static void bump_freq(Entry *table,
                      long long value,
                      long long delta) {
    Entry *slot = slot_for(table, value);
    slot->key = value;
    slot->value += delta;
}

static long long freq_get(Entry *table,
                          long long key) {
    return slot_for(table, key)->value;
}

// Can a cell of value `diff` be removed
// from the rectangle rows r0..r1,
// columns c0..c1 (whose cell values are
// counted in `freq`) leaving a non-empty
// connected remainder?
static int removable(long long r0,
                     long long r1,
                     long long c0,
                     long long c1,
                     Entry *freq,
                     long long diff) {
    long long rows = r1 - r0;
    long long cols = c1 - c0;
    if (rows >= 2 && cols >= 2)
        return freq_get(freq, diff) > 0;
    if (rows == 1 && cols >= 2)
        return grid[r0][c0] == diff
            || grid[r0][c1 - 1] == diff;
    if (cols == 1 && rows >= 2)
        return grid[r0][c0] == diff
            || grid[r1 - 1][c0] == diff;
    return 0;
}

static int can_partition_grid(void) {
    long long m = SIDE;
    long long n = SIDE;
    long long total = 0;
    for (long long i = 0; i < m; i++)
        for (long long j = 0; j < n; j++)
            total += grid[i][j];
    // Horizontal cuts: the top section
    // grows one row at a time.
    memset(freq_a, 0, sizeof freq_a);
    memset(freq_b, 0, sizeof freq_b);
    for (long long i = 0; i < m; i++)
        for (long long j = 0; j < n; j++)
            bump_freq(freq_b, grid[i][j], 1);
    long long top_sum = 0;
    for (long long k = 1; k < m; k++) {
        for (long long j = 0; j < n; j++) {
            long long v = grid[k - 1][j];
            bump_freq(freq_a, v, 1);
            bump_freq(freq_b, v, -1);
            top_sum += v;
        }
        long long bottom_sum = total - top_sum;
        if (top_sum == bottom_sum)
            return 1;
        if (top_sum > bottom_sum
                && removable(0, k, 0, n, freq_a,
                             top_sum
                                 - bottom_sum))
            return 1;
        if (bottom_sum > top_sum
                && removable(k, m, 0, n, freq_b,
                             bottom_sum
                                 - top_sum))
            return 1;
    }
    // Vertical cuts: the left section
    // grows one column at a time.
    memset(freq_a, 0, sizeof freq_a);
    memset(freq_b, 0, sizeof freq_b);
    for (long long i = 0; i < m; i++)
        for (long long j = 0; j < n; j++)
            bump_freq(freq_b, grid[i][j], 1);
    long long left_sum = 0;
    for (long long k = 1; k < n; k++) {
        for (long long i = 0; i < m; i++) {
            long long v = grid[i][k - 1];
            bump_freq(freq_a, v, 1);
            bump_freq(freq_b, v, -1);
            left_sum += v;
        }
        long long right_sum = total - left_sum;
        if (left_sum == right_sum)
            return 1;
        if (left_sum > right_sum
                && removable(0, m, 0, k, freq_a,
                             left_sum
                                 - right_sum))
            return 1;
        if (right_sum > left_sum
                && removable(0, m, k, n, freq_b,
                             right_sum
                                 - left_sum))
            return 1;
    }
    return 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3548;
    long long check = 0;
    for (long long c = 0; c < 200; c++) {
        for (long long i = 0; i < SIDE; i++)
            for (long long j = 0; j < SIDE;
                 j++)
                grid[i][j] = 1
                    + next_random(&seed)
                        % 100000;
        long long bit =
            can_partition_grid() ? 1 : 0;
        check = (check * 131 + bit + 1)
            % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n",
           check);
    return 0;
}
