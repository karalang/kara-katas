# LeetCode #2906: Construct Product Matrix -- the bench's Python mirror
# (see product.kara).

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


def main():
    seed = 2906

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, cells = 60, 5, 100000
    shapes = [1, 2, 10, 100, 1000, 100000]
    grids = []
    for c in range(count):
        n = shapes[c % 6]
        grid = []
        for _ in range(n):
            row = []
            for _ in range(cells // n):
                x = 1 + 15 * ((next_random() * 32768 + next_random()) % 66666666)
                row.append(x + 15 if x % 823 == 0 else x)
            grid.append(row)
        if c % 2 == 1:
            grid[0][0] *= 3
        grids.append(grid)
    zeros = 0
    check = 0
    for rnd in range(rounds):
        for grid in grids:
            for row in construct_product_matrix(grid):
                for x in row:
                    if x == 0:
                        zeros += 1
                    check = (check * 31 + x + rnd) % 1000000007
    print(f"{count} grids of {cells}, {rounds} rounds: {zeros} cells zero, checksum {check}")


main()
