# LeetCode #2577: Minimum Time to Visit a Cell In a Grid -- the ★ arm's
# Dijkstra, benched; mirrors visit.kara. heapq of (time, row, column).

import heapq

INF = 2**63 - 1


def minimum_time(grid):
    if grid[0][1] > 1 and grid[1][0] > 1:
        return -1
    m, n = len(grid), len(grid[0])
    best = [[INF] * n for _ in range(m)]
    best[0][0] = 0
    heap = [(0, 0, 0)]
    while heap:
        t, r, c = heapq.heappop(heap)
        if r == m - 1 and c == n - 1:
            return t
        if t > best[r][c]:
            continue
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            arrive = t + 1
            if arrive < grid[nr][nc]:
                arrive = grid[nr][nc] + (grid[nr][nc] - arrive) % 2
            if arrive < best[nr][nc]:
                best[nr][nc] = arrive
                heapq.heappush(heap, (arrive, nr, nc))
    return -1


seed = 2577


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    grids = []
    for _ in range(10):
        grid = [[next_random() % 2001 for _ in range(200)] for _ in range(200)]
        grid[0][0] = 0
        grid[0][1] = 1
        grids.append(grid)
    count = len(grids)
    check = 0
    for p in range(10):
        for g in range(count):
            r = next_random() % 200
            c = next_random() % 200
            if r + c > 1:
                grids[g][r][c] = next_random() % 2001
        start = check % count
        for i in range(count):
            check = (check * 31 + minimum_time(grids[(start + i) % count]) + p) % 1000000007
    print(f"10 passes over 10 grids of 200 by 200: checksum {check}")


main()
