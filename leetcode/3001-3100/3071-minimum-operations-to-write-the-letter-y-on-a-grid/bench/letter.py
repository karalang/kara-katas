# LeetCode #3071 -- the bench twin of letter.kara.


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
    count, size, rounds = 2000, 49, 10
    grids = [[[nr() % 3 for _ in range(size)] for _ in range(size)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for grid in grids:
            check = (check * 31 + minimum_operations_to_write_y(grid) + rnd) % 1000000007
    print(f"{count} grids of {size} x {size}, {rounds} rounds: checksum {check}")


main()
