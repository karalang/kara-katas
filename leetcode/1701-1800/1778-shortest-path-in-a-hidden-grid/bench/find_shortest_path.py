#!/usr/bin/env python3
# LeetCode #1778 bench -- Python: the star arm (iterative DFS
# exploration through GridMaster, BFS over the discovered dict)
# on 20 rounds of a 200x200 random grid (25% blocked, LCG),
# start (0, 0), target (199, 199).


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



def main():
    seed = 1778
    check = 0
    for _ in range(20):
        grid = []
        for _r in range(200):
            row = []
            for _c in range(200):
                seed = (seed * 1103515245 + 12345) % 2147483648
                row.append(0 if (seed // 65536) % 100 < 25 else 1)
            grid.append(row)
        grid[0][0] = -1
        grid[199][199] = 2
        ans = find_shortest_path(grid)
        check = (check * 131 + ans + 2) % 1000000007
    print(f"20 rounds of 200x200 random grid: checksum {check}")


if __name__ == "__main__":
    main()
