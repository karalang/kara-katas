#!/usr/bin/env python3
# LeetCode #3546 bench -- Python: the
# star arm (total plus running row/column
# prefixes) on 160 grids of 200x500
# generated in the loop from the LCG
# (seed 3546), entries 1..=9. Every
# fourth grid is planted: only its top
# 100 rows are drawn and the bottom 100
# are those rows mirrored back, so the
# horizontal cut after row 100 partitions
# it. The other grids are drawn whole
# and, if their total is odd, the corner
# entry is bumped by 1 -- without that,
# half of them would answer False on
# parity alone after a single pass; with
# it, every grid runs the full row and
# column prefix walks unless a cut hits
# half. Generation is inside the timed
# region; the LCG is inlined in the
# generation loop and row/column sums
# use the built-in sum, since a
# per-cell Python function call would
# measure the interpreter's call overhead
# rather than the algorithm. The checksum
# folds each answer as a bit:
# check = (check * 131 + bit) % 1000000007.


def can_partition(grid):
    total = sum(map(sum, grid))
    if total % 2 == 1:
        return False
    half = total // 2
    prefix = 0
    for row in grid[:-1]:
        prefix += sum(row)
        if prefix == half:
            return True
        if prefix > half:
            break
    prefix = 0
    for col in list(zip(*grid))[:-1]:
        prefix += sum(col)
        if prefix == half:
            return True
        if prefix > half:
            break
    return False


def main():
    seed = 3546
    check = 0
    for idx in range(160):
        planted = idx % 4 == 3
        drawn = 100 if planted else 200
        grid = []
        total = 0
        for _i in range(drawn):
            row = []
            append = row.append
            for _j in range(500):
                seed = (seed * 1103515245 + 12345) \
                    % 2147483648
                append(1 + (seed // 65536) % 9)
            total += sum(row)
            grid.append(row)
        if planted:
            for i in range(100):
                grid.append(list(grid[99 - i]))
        elif total % 2 == 1:
            grid[0][0] += 1
        bit = 1 if can_partition(grid) else 0
        check = (check * 131 + bit) % 1000000007
    print(f"160 cases: checksum {check}")


if __name__ == "__main__":
    main()
