#!/usr/bin/env python3
# LeetCode #3417 bench -- Python: the star arm (index
# arithmetic over the even zigzag positions) on 60
# grids from the LCG, each 300x300 with values
# 1..2500. That is far beyond the constraint maximum
# of 50x50 -- bench only, so the traversal itself is
# measurable. The checksum folds in each answer's
# length, then each kept value. Generation is inside
# the timed region.


def zigzag_traversal(grid):
    if not grid or not grid[0]:
        return []
    n = len(grid[0])
    total = len(grid) * n
    ans = []
    for p in range(0, total, 2):
        r, off = divmod(p, n)
        ans.append(grid[r][off] if r % 2 == 0 else grid[r][n - 1 - off])
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3417
    check = 0
    for _ in range(60):
        grid = []
        for _i in range(300):
            row = []
            for _j in range(300):
                seed, r = next_random(seed)
                row.append(1 + r % 2500)
            grid.append(row)
        ans = zigzag_traversal(grid)
        check = (check * 131 + len(ans)) % 1000000007
        for v in ans:
            check = (check * 131 + v) % 1000000007
    print(f"60 grids: checksum {check}")


if __name__ == "__main__":
    main()
