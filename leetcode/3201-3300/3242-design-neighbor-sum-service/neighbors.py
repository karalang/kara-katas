# LeetCode #3242 -- the values are 0 to n * n - 1, each once, so the
# constructor records each value's row and column; a sum reads the
# cell and adds its four side or four corner neighbours that lie in
# the grid. O(n^2) to build, O(1) a query


class NeighborSum:
    def __init__(self, grid):
        n = len(grid)
        self.grid = [row[:] for row in grid]
        self.at = [(0, 0)] * (n * n)
        for r in range(n):
            for c in range(n):
                self.at[grid[r][c]] = (r, c)

    def around(self, value, steps):
        n = len(self.grid)
        r, c = self.at[value]
        total = 0
        for dr, dc in steps:
            y, x = r + dr, c + dc
            if 0 <= y < n and 0 <= x < n:
                total += self.grid[y][x]
        return total

    def adjacent_sum(self, value):
        return self.around(value, [(-1, 0), (1, 0), (0, -1), (0, 1)])

    def diagonal_sum(self, value):
        return self.around(value, [(-1, -1), (-1, 1), (1, -1), (1, 1)])


def answers(grid, ops):
    service = NeighborSum(grid)
    return [service.adjacent_sum(value) if kind == 0 else service.diagonal_sum(value) for kind, value in ops]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def shuffled_grid(n, seed):
    values = list(range(n * n))
    for i in range(n * n - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        values[i], values[j] = values[j], values[i]
    return [[values[r * n + c] for c in range(n)] for r in range(n)]


def random_ops(n, count, seed):
    ops = []
    for _ in range(count):
        kind = next_random(seed) % 2
        ops.append((kind, next_random(seed) % (n * n)))
    return ops


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    first = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
    print(show(answers(first, [(0, 1), (0, 4), (1, 4), (1, 8)])))
    second = [[1, 2, 0, 3], [4, 7, 15, 6], [8, 9, 10, 11], [12, 13, 14, 5]]
    print(show(answers(second, [(0, 15), (1, 9)])))
    every = [(k % 2, k // 2) for k in range(18)]
    print(show(answers(first, every)))
    seed = [3242]
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random(seed) % 8
        grid = shuffled_grid(n, seed)
        ops = random_ops(n, 2 * n * n, seed)
        for s in answers(grid, ops):
            total += s
            check = (check * 31 + s) % 1000000007
    print(f"3000 random grids: sum {total}, checksum {check}")


main()
