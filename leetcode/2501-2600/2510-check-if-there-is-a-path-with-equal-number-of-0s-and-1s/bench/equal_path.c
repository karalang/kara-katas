/* LeetCode #2510 bench -- C: the star arm (two-word bitset
   DP over ones counts) on 200 random 100x99 binary grids
   from the LCG -- the constraint extreme, path length 198
   and target 99, so the hi word carries the answer bit.
   The grid lives in a fixed buffer where the others
   allocate a vector of rows per case, and the masks are
   unsigned so the shifts are defined. */
#include <stdio.h>
#include <stdint.h>

static int equal_path(const long long *grid, long long m, long long n) {
    long long cells = m + n - 1;
    if (cells % 2 != 0) return 0;
    long long target = cells / 2;
    uint64_t keep_lo = target < 63 ? ((1ULL << (target + 1)) - 1) : ~0ULL;
    uint64_t keep_hi = target >= 64 ? ((1ULL << (target - 63)) - 1) : 0;
    static uint64_t dp_lo[99];
    static uint64_t dp_hi[99];
    for (long long c = 0; c < n; c++) { dp_lo[c] = 0; dp_hi[c] = 0; }
    for (long long r = 0; r < m; r++) {
        uint64_t left_lo = 0, left_hi = 0;
        for (long long c = 0; c < n; c++) {
            uint64_t src_lo = dp_lo[c] | left_lo;
            uint64_t src_hi = dp_hi[c] | left_hi;
            if (r == 0 && c == 0) { src_lo = 1; src_hi = 0; }
            uint64_t mask_lo = src_lo, mask_hi = src_hi;
            if (grid[r * n + c] == 1) {
                mask_lo = src_lo << 1;
                mask_hi = (src_hi << 1) | (src_lo >> 63);
            }
            mask_lo &= keep_lo;
            mask_hi &= keep_hi;
            dp_lo[c] = mask_lo;
            dp_hi[c] = mask_hi;
            left_lo = mask_lo;
            left_hi = mask_hi;
        }
    }
    if (target < 64) return (dp_lo[n - 1] >> target) & 1;
    return (dp_hi[n - 1] >> (target - 64)) & 1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2510;
    long long check = 0;
    static long long grid[100 * 99];
    for (int cs = 0; cs < 200; cs++) {
        for (long long i = 0; i < 100 * 99; i++) {
            grid[i] = next_random(&seed) % 2;
        }
        long long got = equal_path(grid, 100, 99);
        check = (check * 131 + got) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
