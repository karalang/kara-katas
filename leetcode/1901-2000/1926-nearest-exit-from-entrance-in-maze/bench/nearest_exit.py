# LeetCode #1926: Nearest Exit from Entrance in Maze -- bench: the ★ arm
# over 20 mazes of 100 by 100 built once, 4000 calls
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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def maze_of(seed):
    maze = []
    for r in range(100):
        row = []
        for c in range(100):
            border = r == 0 or c == 0 or r == 99 or c == 99
            row.append('+' if border or next_random(seed) % 10 < 3 else '.')
        maze.append(row)
    gap = 1 + next_random(seed) % 98
    maze[99][gap] = '.'
    maze[98][gap] = '.'
    return maze


def main():
    seed = [1926]
    mazes = [maze_of(seed) for _ in range(20)]
    check = 0
    for i in range(4000):
        maze = mazes[(check + i) % 20]
        r = 1 + (check + 7 * i) % 98
        c = 1 + (check // 98 + 13 * i) % 98
        got = nearest_exit(maze, [r, c]) if maze[r][c] == '.' else 0
        check = (check * 31 + got + 1) % 1000000007
    print(f"4000 calls: checksum {check}")


main()
