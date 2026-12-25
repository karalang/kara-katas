// LeetCode #3546 bench -- C: the star arm
// (total plus running row/column
// prefixes) on 160 grids of 200x500
// generated in the loop from the LCG
// (seed 3546), entries 1..=9. Every
// fourth grid is planted: only its top
// 100 rows are drawn and the bottom 100
// are those rows mirrored back, so the
// horizontal cut after row 100 partitions
// it. The other grids are drawn whole
// and, if their total is odd, the corner
// entry is bumped by 1 -- without that,
// half of them would answer false on
// parity alone after a single pass; with
// it, every grid runs the full row and
// column prefix walks unless a cut hits
// half. Generation is inside the timed
// region. The checksum folds each answer
// as a bit: check = (check * 131 + bit)
// % 1000000007.
#include <stdio.h>

static long long grid[200][500];

static int can_partition(long long m,
                         long long n) {
    long long total = 0;
    for (long long i = 0; i < m; i++)
        for (long long j = 0; j < n; j++)
            total += grid[i][j];
    if (total % 2 == 1) return 0;
    long long half = total / 2;
    long long prefix = 0;
    for (long long i = 0; i < m - 1; i++) {
        for (long long j = 0; j < n; j++)
            prefix += grid[i][j];
        if (prefix == half) return 1;
        if (prefix > half) break;
    }
    prefix = 0;
    for (long long j = 0; j < n - 1; j++) {
        for (long long i = 0; i < m; i++)
            prefix += grid[i][j];
        if (prefix == half) return 1;
        if (prefix > half) break;
    }
    return 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3546;
    long long check = 0;
    for (long long idx = 0; idx < 160; idx++) {
        int planted = idx % 4 == 3;
        long long drawn = planted ? 100 : 200;
        long long total = 0;
        for (long long i = 0; i < drawn; i++)
            for (long long j = 0; j < 500; j++) {
                long long v =
                    1 + next_random(&seed) % 9;
                total += v;
                grid[i][j] = v;
            }
        if (planted) {
            for (long long i = 0; i < 100; i++)
                for (long long j = 0; j < 500; j++)
                    grid[100 + i][j] =
                        grid[99 - i][j];
        } else if (total % 2 == 1) {
            grid[0][0] += 1;
        }
        long long bit =
            can_partition(200, 500) ? 1 : 0;
        check = (check * 131 + bit) % 1000000007;
    }
    printf("160 cases: checksum %lld\n", check);
    return 0;
}
