# LeetCode #2596: Check Knight Tour Configuration -- the ★ arm in Python,
# benched: the same check and the same workload as knight.kara.

def check_valid_grid(grid):
    if grid[0][0] != 0:
        return False
    n = len(grid)
    places = [(0, 0)] * (n * n)
    for r in range(n):
        for c in range(n):
            places[grid[r][c]] = (r, c)
    for step in range(1, n * n):
        r0, c0 = places[step - 1]
        r1, c1 = places[step]
        if abs(r1 - r0) * abs(c1 - c0) != 2:
            return False
    return True


seed = 2596


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cells = [0, 3, 14, 31, 34, 5, 48, 13, 22, 1, 4, 47, 30, 33, 2, 15, 40, 35, 32, 45, 6, 21, 12, 23, 46, 27, 36, 29, 16, 41, 18, 39, 44, 7, 26, 11, 20, 43, 24, 9, 28, 37, 42, 17, 10, 19, 38, 25, 8]
    grid = [cells[r * 7:r * 7 + 7] for r in range(7)]
    check = 0
    for pass_ in range(2000000):
        a = next_random() % 49
        b = next_random() % 49
        held = grid[a // 7][a % 7]
        grid[a // 7][a % 7] = grid[b // 7][b % 7]
        grid[b // 7][b % 7] = held
        punched = check_valid_grid(grid)
        grid[b // 7][b % 7] = grid[a // 7][a % 7]
        grid[a // 7][a % 7] = held
        whole = check_valid_grid(grid)
        check = (check * 7 + (2 if punched else 0) + (1 if whole else 0) + pass_) % 1000000007
    print(f"2000000 passes over one 7 by 7 tour: checksum {check}")


main()
