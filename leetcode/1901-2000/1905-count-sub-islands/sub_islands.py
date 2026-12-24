#!/usr/bin/env python3
# LeetCode #1905: Count Sub Islands --
# Python mirror of the star arm: a depth-first flood of each island
# of grid2 with an explicit stack, counting it when every cell
# flooded is land in grid1 as well.


def sub_islands(grid1, grid2):
    rows = len(grid2)
    cols = len(grid2[0])
    seen = [[False] * cols for _ in range(rows)]
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid2[r][c] == 0 or seen[r][c]:
                continue
            sub = True
            stack = [(r, c)]
            seen[r][c] = True
            while stack:
                x, y = stack.pop()
                if grid1[x][y] == 0:
                    sub = False
                for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                    nr, nc = x + dr, y + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if grid2[nr][nc] == 1 and not seen[nr][nc]:
                            seen[nr][nc] = True
                            stack.append((nr, nc))
            if sub:
                count += 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_grid(seed, rows, cols, land):
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            seed, r = next_random(seed)
            row.append(1 if r % 10 < land else 0)
        grid.append(row)
    return seed, grid


def main():
    shown = [
        sub_islands(
            [[1, 1, 1, 0, 0], [0, 1, 1, 1, 1], [0, 0, 0, 0, 0], [1, 0, 0, 0, 0], [1, 1, 0, 1, 1]],
            [[1, 1, 1, 0, 0], [0, 0, 1, 1, 1], [0, 1, 0, 0, 0], [1, 0, 1, 1, 0], [0, 1, 0, 1, 0]],
        ),
        sub_islands(
            [[1, 0, 1, 0, 1], [1, 1, 1, 1, 1], [0, 0, 0, 0, 0], [1, 1, 1, 1, 1], [1, 0, 1, 0, 1]],
            [[0, 0, 0, 0, 0], [1, 1, 1, 1, 1], [0, 1, 0, 1, 0], [0, 1, 0, 1, 0], [1, 0, 0, 0, 1]],
        ),
        sub_islands([[1]], [[1]]),
        sub_islands([[0]], [[1]]),
        sub_islands([[1]], [[0]]),
        sub_islands([[1, 1], [1, 1]], [[1, 0], [0, 1]]),
        sub_islands([[1, 0], [0, 1]], [[1, 1], [1, 1]]),
        sub_islands([[1, 1], [1, 1]], [[0, 0], [0, 0]]),
    ]
    print(" ".join(str(k) for k in shown))
    seed = 1905
    seed, big1 = random_grid(seed, 200, 200, 5)
    seed, big2 = random_grid(seed, 200, 200, 5)
    print(f"200x200 random grids: {sub_islands(big1, big2)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        rows = 1 + r % 8
        seed, r = next_random(seed)
        cols = 1 + r % 8
        seed, r = next_random(seed)
        land1 = r % 11
        seed, r = next_random(seed)
        land2 = r % 11
        seed, grid1 = random_grid(seed, rows, cols, land1)
        seed, grid2 = random_grid(seed, rows, cols, land2)
        got = sub_islands(grid1, grid2)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
