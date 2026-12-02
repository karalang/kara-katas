# LeetCode #2658: Maximum Number of Fish in a Grid -- the ★ arm in
# Python, benched: each lake swept by a depth-first search with an
# explicit stack, the largest catch kept, and the same workload as
# fish.kara.

seed = 2658


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def cell():
    return next_random() % 10 + 1 if next_random() % 10 < 6 else 0


def find_max_fish(grid):
    m, n = len(grid), len(grid[0])
    seen = [[False] * n for _ in range(m)]
    best = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 0 or seen[r][c]:
                continue
            seen[r][c] = True
            stack = [(r, c)]
            total = 0
            while stack:
                i, j = stack.pop()
                total += grid[i][j]
                for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n and grid[a][b] > 0 and not seen[a][b]:
                        seen[a][b] = True
                        stack.append((a, b))
            if total > best:
                best = total
    return best


def main():
    size = 1000
    grid = [[cell() for _ in range(size)] for _ in range(size)]
    check = 0
    for p in range(20):
        for _ in range(1000):
            i = next_random() % size
            j = next_random() % size
            grid[i][j] = cell()
        answer = find_max_fish(grid)
        check = (check * 1009 + answer + p) % 1000000007
    print(f"20 passes over a 1000 by 1000 grid: checksum {check}")


main()
