#!/usr/bin/env python3
# LeetCode #2510: Check if There is a Path With Equal Number
# of 0's And 1's -- Python mirror of the star arm: a bitset
# DP over balances. Bit k of a cell's mask is set exactly
# when some path to that cell has collected k ones; the mask
# is the union of the masks above and to the left, shifted
# when the cell holds a 1 and masked to k <= target. The
# target reaches 99, so each mask is two 64-bit words.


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


def random_case(seed):
    seed, r = next_random(seed)
    m = 2 + r % 5
    seed, r = next_random(seed)
    n = 2 + r % 5
    grid = []
    for _ in range(m):
        row = []
        for _ in range(n):
            seed, r = next_random(seed)
            row.append(r % 2)
        grid.append(row)
    return seed, grid


def patterned(m, n, kind):
    return [[(r + c) % 2 if kind == 0 else 0 for c in range(n)]
            for r in range(m)]


def main():
    shown = [
        equal_path([[0,1,0,0],[0,1,0,0],[1,0,1,0]]),
        equal_path([[1,1,0],[0,0,1],[1,0,0]]),
        equal_path([[0,1],[1,0]]),
        equal_path([[0,0],[0,0]]),
        equal_path([[1,1],[1,1]]),
        equal_path([[0,1],[0,1]]),
        equal_path([[0,0,1],[1,1,0]]),
        equal_path([[0,1,0],[1,0,1],[0,1,0]]),
        equal_path([[0,1,1],[0,0,1]]),
        equal_path([[1,0,0],[0,1,1],[1,1,0]]),
        equal_path([[0,1]]),
        equal_path([[1,0]]),
        equal_path([[0,0]]),
        equal_path([[0],[1]]),
        equal_path([[0]]),
        equal_path([[1]]),
        equal_path([[0,1,0,1],[1,0,1,0],[0,1,0,1]]),
        equal_path([[0,0,0,1],[1,1,0,0],[0,1,1,1]]),
    ]
    shown += [
        equal_path(patterned(1, 128, 0)),
        equal_path(patterned(1, 198, 0)),
        equal_path(patterned(198, 1, 0)),
        equal_path(patterned(1, 198, 1)),
    ]
    print(" ".join("1" if v else "0" for v in shown))
    # the big line: every binary grid of shapes 2x2, 2x3, 3x2,
    # 3x3, 2x5, 5x2 and 3x4 (base-2 codes, row-major) -- 6800
    # grids covering odd and even path lengths alike
    check = 0
    total = 0
    for m, n in [(2, 2), (2, 3), (3, 2), (3, 3), (2, 5), (5, 2), (3, 4)]:
        for code in range(2 ** (m * n)):
            grid = []
            rest = code
            for _ in range(m):
                row = []
                for _ in range(n):
                    row.append(rest % 2)
                    rest //= 2
                grid.append(row)
            got = equal_path(grid)
            total += int(got)
            check = (check * 131 + int(got)) % 1000000007
    print(f"big sweep: 6800 combos, {total} true in all, checksum {check}")
    seed = 2510
    check = 0
    total = 0
    for _ in range(2000):
        seed, grid = random_case(seed)
        got = equal_path(grid)
        total += int(got)
        check = (check * 131 + int(got)) % 1000000007
    print(f"2000 random cases: {total} true in all, checksum {check}")


if __name__ == "__main__":
    main()
