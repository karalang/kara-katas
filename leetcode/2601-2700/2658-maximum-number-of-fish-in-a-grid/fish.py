# LeetCode #2658: Maximum Number of Fish in a Grid -- Python mirror of the
# ★ arm. Each water cell not yet reached starts a depth-first search with
# an explicit stack over the water cells joined to it by sides, summing
# their fish; the largest sum is the answer, or 0 with no water.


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
            best = max(best, total)
    return best


seed = 2658


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(grid):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in row) + "]" for row in grid) + "]"


def main():
    fixed = [
        [[0, 2, 1, 0], [4, 0, 0, 3], [1, 0, 0, 4], [0, 3, 2, 0]],
        [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]],
        [[0]],
        [[5]],
        [[3, 0], [0, 4]],
        [[1, 2, 3], [0, 0, 4], [7, 6, 5], [8, 0, 0]],
        [[10, 10, 10], [10, 10, 10], [10, 10, 10]],
    ]
    for grid in fixed:
        print(f"{show(grid)} -> {find_max_fish(grid)}")
    for count, most in [(2000, 6), (3, 10)]:
        total = 0
        check = 0
        for _ in range(count):
            m = most if count == 3 else next_random() % most + 1
            n = most if count == 3 else next_random() % most + 1
            share = 6 if count == 3 else next_random() % 11
            grid = []
            for _ in range(m):
                row = []
                for _ in range(n):
                    row.append(next_random() % 10 + 1 if next_random() % 10 < share else 0)
                grid.append(row)
            answer = find_max_fish(grid)
            total += answer
            check = (check * 1009 + answer) % 1000000007
        print(f"{count} grids of up to {most} by {most}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
