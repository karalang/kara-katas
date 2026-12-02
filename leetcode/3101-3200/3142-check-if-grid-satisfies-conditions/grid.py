# LeetCode #3142 -- the ★ arm's mirror: every cell checked against the
# one below it, which must be equal, and the one to its right, which
# must differ.


def satisfies_conditions(grid):
    m = len(grid)
    n = len(grid[0])
    for i in range(m):
        for j in range(n):
            if i + 1 < m and grid[i][j] != grid[i + 1][j]:
                return False
            if j + 1 < n and grid[i][j] == grid[i][j + 1]:
                return False
    return True


seed = 3142


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw_grid():
    m = 1 + next_random() % 10
    n = 1 + next_random() % 10
    first = []
    for j in range(n):
        digit = next_random() % 10
        if j > 0 and digit == first[j - 1]:
            digit = (digit + 1) % 10
        first.append(digit)
    grid = [list(first) for _ in range(m)]
    if next_random() % 2 == 0:
        i = next_random() % m
        j = next_random() % n
        grid[i][j] = next_random() % 10
    return grid


def show(b):
    return "true" if b else "false"


def main():
    print(f"{show(satisfies_conditions([[1, 0, 2], [1, 0, 2]]))} {show(satisfies_conditions([[1, 1, 1], [0, 0, 0]]))} {show(satisfies_conditions([[1], [2], [3]]))}")
    held = 0
    check = 0
    for case in range(3000):
        grid = draw_grid()
        if satisfies_conditions(grid):
            held += 1
            check = (check * 31 + case) % 1000000007
    print(f"3000 random grids: {held} satisfy, checksum {check}")


main()
