# LeetCode #3286 -- the bench, in Python, the same as walk.kara: 0-1
# breadth-first search for the least health lost reaching each cell,
# safe cells pushed to the front of the deque and unsafe ones to the
# back.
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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 600 grids of 50 by 50, the constraints' most, with 30 to 59 in 100
    # cells unsafe, all drawn before any is answered; each asked with
    # health 10, 15, 20 and 25
    seed = [3286]
    grids = []
    for g in range(600):
        percent = 30 + g % 30
        grids.append([[1 if next_random(seed) % 100 < percent else 0 for _ in range(50)] for _ in range(50)])
    safe = 0
    check = 0
    for grid in grids:
        for health in (10, 15, 20, 25):
            ok = find_safe_walk(grid, health)
            if ok:
                safe += 1
            check = (check * 3 + (2 if ok else 1)) % 1000000007
    print(f"600 grids of 50 by 50, 4 healths: {safe} safe, checksum {check}")


main()
