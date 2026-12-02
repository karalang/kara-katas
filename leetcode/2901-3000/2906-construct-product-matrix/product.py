# LeetCode #2906: Construct Product Matrix -- the Python mirror of the
# ★ arm (product.kara): the products after each cell written walking from
# the end, then a running product from the start multiplied in.

MOD = 12345


def construct_product_matrix(grid):
    n, m = len(grid), len(grid[0])
    answer = [[0] * m for _ in range(n)]
    after = 1
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            answer[i][j] = after
            after = after * (grid[i][j] % MOD) % MOD
    before = 1
    for i in range(n):
        for j in range(m):
            answer[i][j] = answer[i][j] * before % MOD
            before = before * (grid[i][j] % MOD) % MOD
    return answer


seed = 2906


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(grid):
    return "[" + ",".join("[" + ",".join(str(x) for x in row) + "]" for row in grid) + "]"


def main():
    print(show(construct_product_matrix([[1, 2], [3, 4]])))
    print(show(construct_product_matrix([[12345], [2], [1]])))
    check = zeros = 0
    for c in range(2005):
        cells = 2 + next_random() % 299 if c < 2000 else 100000
        shapes = [1, 2, 5, 400, cells]
        n = 1 + next_random() % cells if c < 2000 else shapes[c - 2000]
        n = n if cells % n == 0 else 1
        m = cells // n
        top = 30 if next_random() % 2 == 0 else 1000000000
        grid = []
        for _ in range(n):
            grid.append([1 + (next_random() * 32768 + next_random()) % top for _ in range(m)])
        for row in construct_product_matrix(grid):
            for x in row:
                if x == 0:
                    zeros += 1
                check = (check * 31 + x) % 1000000007
    print(f"2005 random grids: {zeros} cells zero, checksum {check}")


main()
