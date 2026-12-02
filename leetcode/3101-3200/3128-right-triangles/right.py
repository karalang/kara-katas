# LeetCode #3128 -- the ★ arm's mirror: every 1 is the right-angle corner
# of (ones in its row less itself) x (ones in its column less itself)
# triangles.


def number_of_right_triangles(grid):
    rows = len(grid)
    cols = len(grid[0])
    in_row = [0] * rows
    in_col = [0] * cols
    for i in range(rows):
        for j in range(cols):
            in_row[i] += grid[i][j]
            in_col[j] += grid[i][j]
    total = 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                total += (in_row[i] - 1) * (in_col[j] - 1)
    return total


seed = 3128


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def grid(rows, cols, ones):
    return [[1 if next_random() % 10 < ones else 0 for _ in range(cols)] for _ in range(rows)]


def main():
    print(f"{number_of_right_triangles([[0, 1, 0], [0, 1, 1], [0, 1, 0]])} {number_of_right_triangles([[1, 0, 0, 0], [0, 1, 0, 1], [1, 0, 0, 0]])} {number_of_right_triangles([[1, 0, 1], [1, 0, 0], [1, 0, 0]])}")
    wide = grid(200, 200, 5)
    print(f"{number_of_right_triangles(wide)}")
    total = 0
    check = 0
    for _ in range(3000):
        rows = 1 + next_random() % 8
        cols = 1 + next_random() % 8
        ones = next_random() % 11
        g = grid(rows, cols, ones)
        triangles = number_of_right_triangles(g)
        total += triangles
        check = (check * 31 + triangles) % 1000000007
    print(f"3000 random grids: triangle sum {total}, checksum {check}")


main()
