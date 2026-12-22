#!/usr/bin/env python3
# LeetCode #1778: Shortest Path in a Hidden Grid -- Python mirror
# of the star arm: a GridMaster over the harness grid (-1 start,
# 0 blocked, 1 empty, 2 target), iterative DFS exploration through
# can_move/move/is_target alone in relative coordinates with
# backtrack moves, then BFS over the discovered map.


class GridMaster:
    def __init__(self, grid):
        self.grid = grid
        self.r = 0
        self.c = 0
        for r, row in enumerate(grid):
            for c, cell in enumerate(row):
                if cell == -1:
                    self.r, self.c = r, c

    def can_move(self, direction):
        nr, nc = self.r, self.c
        if direction == "U":
            nr -= 1
        elif direction == "D":
            nr += 1
        elif direction == "L":
            nc -= 1
        elif direction == "R":
            nc += 1
        return (0 <= nr < len(self.grid) and 0 <= nc < len(self.grid[nr])
                and self.grid[nr][nc] != 0)

    def move(self, direction):
        if not self.can_move(direction):
            return False
        if direction == "U":
            self.r -= 1
        elif direction == "D":
            self.r += 1
        elif direction == "L":
            self.c -= 1
        elif direction == "R":
            self.c += 1
        return True

    def is_target(self):
        return self.grid[self.r][self.c] == 2


DIRS = ["U", "D", "L", "R"]
DR = [-1, 1, 0, 0]
DC = [0, 0, -1, 1]


def find_shortest_path(grid):
    master = GridMaster(grid)
    discovered = {(0, 0): 1}
    target = None
    stack = [(0, 0, 0)]
    cr = cc = 0
    while stack:
        r, c, k = stack[-1]
        if k < 4:
            stack[-1] = (r, c, k + 1)
            nr, nc = r + DR[k], c + DC[k]
            if (nr, nc) not in discovered and master.can_move(DIRS[k]):
                master.move(DIRS[k])
                cr, cc = nr, nc
                cell = 2 if master.is_target() else 1
                discovered[(nr, nc)] = cell
                if cell == 2:
                    target = (nr, nc)
                stack.append((nr, nc, 0))
        else:
            stack.pop()
            if stack:
                pr, pc = stack[-1][0], stack[-1][1]
                for k in range(4):
                    if cr + DR[k] == pr and cc + DC[k] == pc:
                        master.move(DIRS[k])
                cr, cc = pr, pc
    if target is None:
        return -1
    dist = {(0, 0): 0}
    queue = [(0, 0)]
    head = 0
    while head < len(queue):
        r, c = queue[head]
        head += 1
        for k in range(4):
            nxt = (r + DR[k], c + DC[k])
            if nxt in discovered and nxt not in dist:
                if nxt == target:
                    return dist[(r, c)] + 1
                dist[nxt] = dist[(r, c)] + 1
                queue.append(nxt)
    return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def snake_grid():
    grid = []
    for r in range(200):
        row = []
        for c in range(200):
            cell = 0
            if r % 2 == 0:
                cell = 1
            elif (r // 2) % 2 == 0 and c == 199:
                cell = 1
            elif (r // 2) % 2 == 1 and c == 0:
                cell = 1
            row.append(cell)
        grid.append(row)
    grid[0][0] = -1
    grid[199][0] = 2
    return grid


def random_grid(seed):
    seed, r = next_random(seed)
    rows = 2 + r % 6
    seed, r = next_random(seed)
    cols = 2 + r % 6
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            seed, r = next_random(seed)
            row.append(0 if r % 100 < 30 else 1)
        grid.append(row)
    n = rows * cols
    seed, r = next_random(seed)
    s = r % n
    seed, r = next_random(seed)
    t = (s + 1 + r % (n - 1)) % n
    grid[s // cols][s % cols] = -1
    grid[t // cols][t % cols] = 2
    return seed, grid


def main():
    shown = [
        find_shortest_path([[1, 2], [-1, 0]]),
        find_shortest_path([[0, 0, -1], [1, 1, 1], [2, 0, 0]]),
        find_shortest_path([[-1, 0], [0, 2]]),
        find_shortest_path([[-1, 2]]),
        find_shortest_path([[1, -1, 1], [1, 0, 1], [2, 1, 1]]),
    ]
    print(" | ".join(str(x) for x in shown))
    print(f"200x200 snake: {find_shortest_path(snake_grid())}")
    seed = 1778
    check = 0
    for _ in range(2000):
        seed, grid = random_grid(seed)
        ans = find_shortest_path(grid)
        check = (check * 131 + ans + 2) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
