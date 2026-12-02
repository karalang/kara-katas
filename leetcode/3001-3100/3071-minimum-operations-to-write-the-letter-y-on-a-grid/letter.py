# LeetCode #3071 -- the ★ arm's mirror: each value counted on the Y and
# off it, and the cheapest of the six ordered pairs.


def minimum_operations_to_write_y(grid):
    n = len(grid)
    half = n // 2
    on_y = [0, 0, 0]
    off_y = [0, 0, 0]
    for i in range(n):
        for j in range(n):
            in_y = (j == i or j == n - 1 - i) if i <= half else j == half
            if in_y:
                on_y[grid[i][j]] += 1
            else:
                off_y[grid[i][j]] += 1
    y_cells = sum(on_y)
    rest = n * n - y_cells
    best = 2 ** 63 - 1
    for a in range(3):
        for b in range(3):
            if a != b:
                best = min(best, y_cells - on_y[a] + rest - off_y[b])
    return best


seed = 3071


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    ex1 = minimum_operations_to_write_y([[1, 2, 2], [1, 1, 0], [0, 1, 0]])
    ex2 = minimum_operations_to_write_y([[0, 1, 0, 1, 0], [2, 1, 0, 1, 2], [2, 2, 2, 0, 1], [2, 2, 2, 2, 2], [2, 1, 2, 2, 2]])
    print(f"{ex1} {ex2}")
    zeros = [[0] * 49 for _ in range(49)]
    stripes = [[(i + 2 * j) % 3 for j in range(49)] for i in range(49)]
    print(f"{minimum_operations_to_write_y(zeros)} {minimum_operations_to_write_y(stripes)}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 3 + 2 * (nr() % 12)
        top = 2 + nr() % 2
        grid = [[nr() % top for _ in range(n)] for _ in range(n)]
        if nr() % 4 == 0:
            ink = nr() % 3
            half = n // 2
            for r in range(n):
                if r <= half:
                    grid[r][r] = ink
                    grid[r][n - 1 - r] = ink
                else:
                    grid[r][half] = ink
        ops = minimum_operations_to_write_y(grid)
        total += ops
        check = (check * 31 + ops) % 1000000007
    print(f"5000 random grids: {total} operations, checksum {check}")


main()
