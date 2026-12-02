# LeetCode #1895: Largest Magic Square -- the bench in Python: the same ★
# algorithm and workload as largest_magic_square.kara.


def largest_magic_square(grid):
    m = len(grid)
    n = len(grid[0])
    row = [[0] * (n + 1) for _ in range(m + 1)]
    col = [[0] * (n + 1) for _ in range(m + 1)]
    down = [[0] * (n + 2) for _ in range(m + 1)]
    up = [[0] * (n + 2) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            v = grid[i][j]
            row[i + 1][j + 1] = row[i + 1][j] + v
            col[i + 1][j + 1] = col[i][j + 1] + v
            down[i + 1][j + 1] = down[i][j] + v
            up[i + 1][j + 1] = up[i][j + 2] + v
    k = min(m, n)
    while k > 1:
        for i in range(m - k + 1):
            for j in range(n - k + 1):
                target = down[i + k][j + k] - down[i][j]
                magic = up[i + k][j + 1] - up[i][j + k + 1] == target
                for d in range(k):
                    if not magic:
                        break
                    magic = row[i + d + 1][j + k] - row[i + d + 1][j] == target and col[i + k][j + d + 1] - col[i][j + d + 1] == target
                if magic:
                    return k
        k -= 1
    return 1


seed = 1895


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = [[[1 + next_random() % 2 for _ in range(50)] for _ in range(50)] for _ in range(20)]
    check = 0
    for call in range(2000):
        g = cases[(check * 7 + call) % 20]
        check = (check * 31 + largest_magic_square(g)) % 1000000007
    print(f"2000 calls: checksum {check}")


main()
