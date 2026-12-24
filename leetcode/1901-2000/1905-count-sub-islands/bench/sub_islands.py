#!/usr/bin/env python3
# LeetCode #1905 bench -- Python: the star arm (depth-first flood of
# each island of grid2 with an explicit stack) on 100 rounds of
# 200x200 grid pairs, each cell land with probability 1/2 from the LCG.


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


def main():
    seed = 1905
    check = 0
    for _ in range(100):
        grids = []
        for _ in range(2):
            grid = []
            for _ in range(200):
                row = []
                for _ in range(200):
                    seed = (seed * 1103515245 + 12345) % 2147483648
                    row.append((seed // 65536) % 2)
                grid.append(row)
            grids.append(grid)
        got = sub_islands(grids[0], grids[1])
        check = (check * 131 + got) % 1000000007
    print(f"100 rounds of 200x200 grids: checksum {check}")


if __name__ == "__main__":
    main()
