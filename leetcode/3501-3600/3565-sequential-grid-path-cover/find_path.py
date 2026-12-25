#!/usr/bin/env python3
# LeetCode #3565: Sequential Grid
# Path Cover -- Python mirror of the
# star arm: backtracking with the
# value gate (only a 0 cell or the
# next numbered cell may be entered),
# starts in row-major order over
# cells valued 0 or 1, directions up,
# right, down, left, and the same
# connectivity and dead-end prunes
# after each placement, in the same
# order. The search order is identical
# to the Kara star arm, so the path
# returned is the same path, and the
# output -- canonical path lengths,
# since any valid path is accepted --
# is byte-identical to the Kara arms.

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def pruned(m, n, head, visited, remaining):
    seen = [False] * (m * n)
    stack = [head]
    seen[head] = True
    reached = 0
    while stack:
        u = stack.pop()
        r, c = divmod(u, n)
        for dr, dc in DIRS:
            x, y = r + dr, c + dc
            if 0 <= x < m and 0 <= y < n:
                v = x * n + y
                if not visited[v] and not seen[v]:
                    seen[v] = True
                    reached += 1
                    stack.append(v)
    if reached != remaining:
        return True
    ends = 0
    for u in range(m * n):
        if visited[u]:
            continue
        r, c = divmod(u, n)
        degree = 0
        sole = -1
        for dr, dc in DIRS:
            x, y = r + dr, c + dc
            if 0 <= x < m and 0 <= y < n:
                v = x * n + y
                if not visited[v] or v == head:
                    degree += 1
                    sole = v
        if degree == 0:
            return True
        if degree == 1:
            ends += 1
            if ends > 1:
                return True
            if sole == head and remaining > 1:
                return True
    return False


def find_path(grid, k):
    if not grid or not grid[0]:
        return []
    m = len(grid)
    n = len(grid[0])
    flat = [grid[i][j] for i in range(m)
            for j in range(n)]
    visited = [False] * (m * n)
    path = []

    def dfs(u, nxt):
        visited[u] = True
        path.append([u // n, u % n])
        after = nxt + 1 if flat[u] == nxt else nxt
        if len(path) == m * n:
            if after > k:
                return True
            path.pop()
            visited[u] = False
            return False
        if not pruned(m, n, u, visited,
                      m * n - len(path)):
            r, c = divmod(u, n)
            for dr, dc in DIRS:
                x, y = r + dr, c + dc
                if 0 <= x < m and 0 <= y < n:
                    v = x * n + y
                    if not visited[v] and \
                            flat[v] in (0, after):
                        if dfs(v, after):
                            return True
        path.pop()
        visited[u] = False
        return False

    for s in range(m * n):
        if flat[s] in (0, 1):
            if dfs(s, 1):
                return path
    return []


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def placed_grid(m, n, cells, k):
    grid = [[0] * n for _ in range(m)]
    for v in range(1, k + 1):
        cell = cells[v - 1]
        grid[cell // n][cell % n] = v
    return grid


def random_case(seed):
    shapes = [(1, 4), (2, 3), (3, 3), (3, 4),
              (4, 3), (2, 4), (4, 2), (3, 2)]
    seed, draw = next_random(seed)
    m, n = shapes[draw % 8]
    total = m * n
    cap = total if total < 5 else 5
    seed, draw = next_random(seed)
    k = 1 + draw % cap
    cells = list(range(total))
    i = total - 1
    while i > 0:
        seed, draw = next_random(seed)
        j = draw % (i + 1)
        cells[i], cells[j] = cells[j], cells[i]
        i -= 1
    return seed, (placed_grid(m, n, cells, k), k)


def fold_check(check, got):
    return (check * 131 + got % 1000000007 + 1) % 1000000007


def main():
    cases = [
        ([[1, 0, 0], [0, 0, 2], [0, 0, 0]], 2),
        ([[1, 3, 2], [4, 0, 0], [0, 0, 0]], 4),
        ([[1, 0, 0], [0, 2, 0], [0, 0, 3]], 3),
        ([[1]], 1),
        ([[0]], 0),
        ([[2, 1]], 2),
        ([[1, 2, 3, 4]], 4),
        ([[1, 3, 2, 0]], 3),
        ([[0, 0], [0, 0]], 0),
        ([[2, 0], [0, 1]], 2),
        ([[1, 0, 0, 0], [0, 0, 0, 2]], 2),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 2]], 2),
        ([[3, 0, 1], [0, 0, 0], [0, 2, 0]], 3),
        ([[1, 2], [3, 4]], 4),
        ([[4, 3], [2, 1]], 4),
        ([[1, 2, 3, 4], [0, 0, 0, 0],
          [0, 0, 0, 0], [0, 0, 0, 0]], 4),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 1),
    ]
    shown = [len(find_path(grid, k))
             for (grid, k) in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for a in range(9):
        for b in range(9):
            for c in range(9):
                for d in range(9):
                    if len({a, b, c, d}) < 4:
                        continue
                    grid = placed_grid(
                        3, 3, [a, b, c, d], 4)
                    big = fold_check(
                        big, len(find_path(grid, 4)))
    for a in range(12):
        for b in range(12):
            for c in range(12):
                if len({a, b, c}) < 3:
                    continue
                grid = placed_grid(3, 4, [a, b, c], 3)
                big = fold_check(
                    big, len(find_path(grid, 3)))
    print(f"big case: checksum {big}")
    seed = 3565
    check = 0
    for _case in range(1000):
        seed, (grid, k) = random_case(seed)
        check = fold_check(
            check, len(find_path(grid, k)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
