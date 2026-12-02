# LeetCode #1926: Nearest Exit from Entrance in Maze --
# the ★ arm in Python
from collections import deque


def nearest_exit(maze, entrance):
    rows, cols = len(maze), len(maze[0])
    seen = [[False] * cols for _ in range(rows)]
    q = deque()
    seen[entrance[0]][entrance[1]] = True
    q.append((entrance[0], entrance[1], 0))
    while q:
        r, c, d = q.popleft()
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nr, nc = r + dr, c + dc
            if nr < 0 or nc < 0 or nr >= rows or nc >= cols:
                continue
            if maze[nr][nc] == '+' or seen[nr][nc]:
                continue
            if nr == 0 or nc == 0 or nr == rows - 1 or nc == cols - 1:
                return d + 1
            seen[nr][nc] = True
            q.append((nr, nc, d + 1))
    return -1


def grid(rows):
    return [list(r) for r in rows]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_maze(seed, rows, cols, walls):
    return [['+' if next_random(seed) % 10 < walls else '.' for _ in range(cols)] for _ in range(rows)]


def main():
    one = nearest_exit(grid(["++.+", "...+", "+++."]), [1, 2])
    two = nearest_exit(grid(["+++", "...", "+++"]), [1, 0])
    three = nearest_exit(grid([".+"]), [0, 0])
    print(f"{one} {two} {three}")
    edges = [
        (grid(["."]), [0, 0]),
        (grid([".."]), [0, 0]),
        (grid(["+++", "..+", "+++"]), [1, 0]),
        (grid(["+++", "+.+", "+++"]), [1, 1]),
        (grid(["+++++", "+...+", "+.+.+", "+.+.+", "+.+.."]), [4, 1]),
    ]
    print(" ".join(str(nearest_exit(m, e)) for m, e in edges))
    open_ = [['.'] * 100 for _ in range(100)]
    snake = [['.'] * 100 for _ in range(100)]
    for i in range(100):
        snake[i][0] = '+'
        snake[i][99] = '+'
        snake[0][i] = '+'
        snake[99][i] = '+'
    snake[99][1] = '.'
    for r in range(2, 98, 2):
        for c in range(1, 99):
            snake[r][c] = '+'
        gap = 98 if r % 4 == 2 else 1
        snake[r][gap] = '.'
    seed = [1926]
    wild = random_maze(seed, 100, 100, 3)
    wild[50][50] = '.'
    print(f"the most: {nearest_exit(open_, [50, 50])} {nearest_exit(snake, [1, 1])} {nearest_exit(wild, [50, 50])}")
    none = 0
    check = 0
    for _ in range(3000):
        rows = 1 + next_random(seed) % 6
        cols = 1 + next_random(seed) % 6
        walls = next_random(seed) % 6
        maze = random_maze(seed, rows, cols, walls)
        r = next_random(seed) % rows
        c = next_random(seed) % cols
        maze[r][c] = '.'
        got = nearest_exit(maze, [r, c])
        if got == -1:
            none += 1
        check = (check * 31 + got + 1) % 1000000007
    print(f"3000 random cases: {none} with no exit, checksum {check}")


main()
