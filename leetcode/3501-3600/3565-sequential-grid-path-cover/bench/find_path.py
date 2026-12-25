#!/usr/bin/env python3
# LeetCode #3565 bench -- Python: the
# star arm (gated backtracking with
# connectivity and dead-end pruning,
# starts row-major over cells valued 0
# or 1, directions up, right, down,
# left) on 4000 grids of 4x5 generated
# in the loop from the LCG (seed
# 3565): k uniform in 1..4, the twenty
# cells shuffled by Fisher-Yates draws
# and 1..k placed on the first k
# shuffled cells. Generation is inside
# the timed region for every
# implementation. The sink folds each
# result as got = 0 for no path, else
# path length * 1000 + first cell id *
# 40 + last cell id (cell id = row * 5
# + col), which is deterministic
# because every mirror runs the
# identical search order; the checksum
# folds as check = (check * 131 + got
# % 1000000007 + 1) % 1000000007.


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


def main():
    seed = 3565
    check = 0
    for _case in range(4000):
        seed, draw = next_random(seed)
        k = 1 + draw % 4
        cells = list(range(20))
        i = 19
        while i > 0:
            seed, draw = next_random(seed)
            j = draw % (i + 1)
            cells[i], cells[j] = cells[j], cells[i]
            i -= 1
        grid = [[0] * 5 for _ in range(4)]
        for v in range(1, k + 1):
            cell = cells[v - 1]
            grid[cell // 5][cell % 5] = v
        path = find_path(grid, k)
        got = 0
        if path:
            first = path[0][0] * 5 + path[0][1]
            last = path[-1][0] * 5 + path[-1][1]
            got = len(path) * 1000 + first * 40 + last
        check = (check * 131
                 + got % 1000000007 + 1) % 1000000007
    print(f"4000 cases: checksum {check}")


if __name__ == "__main__":
    main()
