#!/usr/bin/env python3
# LeetCode #3417: Zigzag Grid Traversal With Skip --
# Python mirror of the star arm: index arithmetic. The
# kept cells are exactly the even positions
# p = 0, 2, 4, ... of the zigzag order, and position p
# sits in row p // n at offset p % n along that row's
# direction of travel: column p % n on an even row
# (left to right), column n - 1 - (p % n) on an odd
# row (right to left). No intermediate traversal list
# is built.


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


def show(values):
    return "[" + ",".join(str(x) for x in values) + "]"


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def fold_list(check, values):
    check = fold_check(check, len(values))
    for v in values:
        check = fold_check(check, v)
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        show(zigzag_traversal([[1, 2], [3, 4]])),
        show(zigzag_traversal([[2, 1], [2, 1], [2, 1]])),
        show(zigzag_traversal([[1, 2, 3], [4, 5, 6], [7, 8, 9]])),
        show(zigzag_traversal([])),
        show(zigzag_traversal([[]])),
        show(zigzag_traversal([[], []])),
        show(zigzag_traversal([[7]])),
        show(zigzag_traversal([[1, 2]])),
        show(zigzag_traversal([[1], [2]])),
        show(zigzag_traversal([[1, 2, 3, 4]])),
        show(zigzag_traversal([[1], [2], [3], [4]])),
        show(zigzag_traversal([[1, 2, 3], [4, 5, 6]])),
        show(zigzag_traversal([[1, 2], [3, 4], [5, 6], [7, 8]])),
        show(zigzag_traversal([[5, 4, 3, 2, 1]])),
        show(zigzag_traversal([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])),
        show(zigzag_traversal([[10, 20], [30, 40], [50, 60]])),
        show(zigzag_traversal([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])),
        show(zigzag_traversal([[2, 2], [2, 2]])),
        show(zigzag_traversal([[9, 8, 7], [6, 5, 4]])),
        show(zigzag_traversal([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])),
    ]
    print(" ".join(shown))
    # the big case: the constraint-maximum 50x50 grid
    # holding 1..2500 in row-major order, folded into a
    # checksum (length first, then each value).
    big = [[i * 50 + j + 1 for j in range(50)] for i in range(50)]
    big_ans = zigzag_traversal(big)
    print(f"big case: len {len(big_ans)} checksum {fold_list(0, big_ans)}")
    # 2000 random cases: 1..7 rows of 1..7 columns,
    # values 1..99, each answer folded in length-first.
    seed = 3417
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = 1 + r % 7
        seed, r = next_random(seed)
        n = 1 + r % 7
        grid = []
        for _i in range(m):
            row = []
            for _j in range(n):
                seed, r = next_random(seed)
                row.append(1 + r % 99)
            grid.append(row)
        check = fold_list(check, zigzag_traversal(grid))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
