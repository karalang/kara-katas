#!/usr/bin/env python3
# LeetCode #2510 bench -- Python: the star arm (two-word
# bitset DP over ones counts) on 200 random 100x99 binary
# grids from the LCG -- the constraint extreme, path length
# 198 and target 99, so the hi word carries the answer bit.


def equal_path(grid):
    m = len(grid)
    if m == 0:
        return False
    n = len(grid[0])
    cells = m + n - 1
    if cells % 2 != 0:
        return False
    target = cells // 2
    keep_lo = (1 << 64) - 1 if target >= 63 else (1 << (target + 1)) - 1
    keep_hi = (1 << (target - 63)) - 1 if target >= 64 else 0
    dp_lo = [0] * n
    dp_hi = [0] * n
    for r in range(m):
        left_lo = 0
        left_hi = 0
        for c in range(n):
            src_lo = dp_lo[c] | left_lo
            src_hi = dp_hi[c] | left_hi
            if r == 0 and c == 0:
                src_lo, src_hi = 1, 0
            if grid[r][c] == 1:
                mask_lo = (src_lo << 1) & ((1 << 64) - 1)
                mask_hi = (src_hi << 1) | (src_lo >> 63)
            else:
                mask_lo, mask_hi = src_lo, src_hi
            mask_lo &= keep_lo
            mask_hi &= keep_hi
            dp_lo[c] = mask_lo
            dp_hi[c] = mask_hi
            left_lo, left_hi = mask_lo, mask_hi
    if target < 64:
        return (dp_lo[n - 1] >> target) & 1 == 1
    return (dp_hi[n - 1] >> (target - 64)) & 1 == 1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2510
    check = 0
    for _ in range(200):
        grid = []
        for _ in range(100):
            row = []
            for _ in range(99):
                seed, r = next_random(seed)
                row.append(r % 2)
            grid.append(row)
        got = equal_path(grid)
        check = (check * 131 + int(got)) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
