#!/usr/bin/env python3
# LeetCode #3537 bench -- Python: the
# star arm (recursive quadrant fill with
# a running value) on 8 grids of order
# n = 10, each 1024 by 1024. Every grid
# is built fresh inside the timed
# region -- there is no other input to
# generate, the order is the whole
# input -- and the checksum folds in
# every cell in row-major order, then
# the side length, per grid.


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


def fold_grid(check, grid):
    folded = check
    for row in grid:
        for value in row:
            folded = (folded * 131 + value) % 1000000007
    return (folded * 131 + len(grid)) % 1000000007


def main():
    check = 0
    for _grid in range(8):
        check = fold_grid(check,
                          special_grid(10))
    print(f"8 grids: checksum {check}")


if __name__ == "__main__":
    main()
