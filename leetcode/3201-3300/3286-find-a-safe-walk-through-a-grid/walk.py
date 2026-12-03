# LeetCode #3286 -- mirror of walk.kara: 0-1 breadth-first search for the
# least health lost reaching each cell, safe cells pushed to the front
# of the deque and unsafe ones to the back.
from collections import deque


def find_safe_walk(grid, health):
    rows, cols = len(grid), len(grid[0])
    big = 1 << 63
    cost = [[big] * cols for _ in range(rows)]
    cost[0][0] = grid[0][0]
    dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                continue
            through = cost[r][c] + grid[nr][nc]
            if through < cost[nr][nc]:
                cost[nr][nc] = through
                if grid[nr][nc] == 0:
                    dq.appendleft((nr, nc))
                else:
                    dq.append((nr, nc))
    return cost[rows - 1][cols - 1] < health


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def grid_of(rows, cols, percent):
    return [[1 if next_random() % 100 < percent else 0 for _ in range(cols)] for _ in range(rows)]


def main():
    global seed
    cases = [
        ([[0, 1, 0, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 1, 0]], 1),
        ([[0, 1, 1, 0, 0, 0], [1, 0, 1, 0, 0, 0], [0, 1, 1, 1, 0, 1], [0, 0, 1, 0, 1, 0]], 3),
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], 5),
        ([[1]], 1),
        ([[1]], 2),
    ]
    print("[" + ", ".join("true" if find_safe_walk(g, h) else "false" for g, h in cases) + "]")
    seed = 3286
    through = []
    for percent in (33, 50):
        grid = grid_of(50, 50, percent)
        through.append(sum(1 for h in range(1, 101) if find_safe_walk(grid, h)))
    print("[" + ", ".join(str(x) for x in through) + "]")
    safe = 0
    check = 0
    for _ in range(2000):
        rows = 1 + next_random() % 8
        cols = 1 + next_random() % 8
        grid = grid_of(rows, cols, 40)
        health = 1 + next_random() % 10
        ok = find_safe_walk(grid, health)
        if ok:
            safe += 1
        check = (check * 3 + (2 if ok else 1)) % 1000000007
    print(f"2000 random grids: {safe} safe, checksum {check}")


main()
