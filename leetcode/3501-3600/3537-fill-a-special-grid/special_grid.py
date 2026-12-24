#!/usr/bin/env python3
# LeetCode #3537: Fill a Special Grid --
# Python mirror of the star arm:
# recursive quadrant fill with a running
# value. The top-right quadrant holds
# the smallest quarter of the values,
# then the bottom-right, then the
# bottom-left, then the top-left, and
# each quadrant is itself special, so
# the fill recurses into the four
# quadrants in that order, handing each
# leaf cell the next running value.
# n = 0 is the 1x1 grid [[0]].


def special_grid(n):
    size = 1 << n
    grid = [[0] * size for _ in range(size)]
    value = [0]

    def fill_quadrant(row, col, block):
        if block == 1:
            grid[row][col] = value[0]
            value[0] += 1
            return
        half = block // 2
        # Top-right, bottom-right,
        # bottom-left, top-left.
        fill_quadrant(row, col + half, half)
        fill_quadrant(row + half,
                      col + half, half)
        fill_quadrant(row + half, col, half)
        fill_quadrant(row, col, half)

    fill_quadrant(0, 0, size)
    return grid


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_grid(check, grid):
    folded = check
    for row in grid:
        for value in row:
            folded = (folded * 131 + value) % 1000000007
    return (folded * 131 + len(grid)) % 1000000007


def show(grid):
    return "[" + ",".join(
        "[" + ",".join(str(v) for v in row) + "]"
        for row in grid) + "]"


def main():
    shown = [show(special_grid(n))
             for n in range(4)]
    print(" ".join(shown))
    print(f"big case: checksum "
          f"{fold_grid(0, special_grid(8))}")
    # 200 random cases from the LCG (seed
    # 3537), each n drawn modulo 7 so n
    # ranges over 0..=6, each grid folded
    # in by fold_grid.
    seed = 3537
    check = 0
    for _case in range(200):
        seed, r = next_random(seed)
        check = fold_grid(check,
                          special_grid(r % 7))
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
