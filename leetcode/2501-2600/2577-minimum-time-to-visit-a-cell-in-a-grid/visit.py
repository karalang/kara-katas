# LeetCode #2577: Minimum Time to Visit a Cell In a Grid -- the ★ arm's
# Dijkstra with a heap of (time, row, column), mirrored; prints what
# visit.kara prints.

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


def show(grid):
    return "[" + ", ".join("[" + ", ".join(str(v) for v in row) + "]" for row in grid) + "]"


def main():
    fixed = [
        [[0, 1, 3, 2], [5, 1, 2, 5], [4, 3, 8, 6]],
        [[0, 2, 4], [3, 2, 1], [1, 0, 4]],
        [[0, 1], [1, 1]],
        [[0, 1], [2, 5]],
        [[0, 100000], [1, 100000]],
        [[0, 0, 0, 0], [9, 9, 9, 0], [0, 0, 0, 0], [0, 9, 9, 9], [0, 0, 0, 0]],
    ]
    for grid in fixed:
        print(f"{show(grid)} -> {minimum_time(grid)}")
    for count, most, top in [(1000, 6, 8), (10, 40, 1600)]:
        total = stuck = check = 0
        for _ in range(count):
            m = next_random() % (most - 1) + 2
            n = next_random() % (most - 1) + 2
            grid = [[next_random() % (top + 1) for _ in range(n)] for _ in range(m)]
            grid[0][0] = 0
            if next_random() % 4 != 0:
                grid[0][1] = next_random() % 2
            time = minimum_time(grid)
            if time < 0:
                stuck += 1
            else:
                total += time
            check = (check * 31 + time + 1) % 1000000007
        print(f"{count} grids of up to {most} by {most}, times to {top}: total {total}, {stuck} unreachable, checksum {check}")


if __name__ == "__main__":
    main()
