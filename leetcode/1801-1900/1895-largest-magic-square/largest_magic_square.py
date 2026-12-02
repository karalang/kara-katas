# LeetCode #1895: Largest Magic Square --
# the ★ arm in Python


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_grid(m, n, top):
    return [[1 + next_random() % top for _ in range(n)] for _ in range(m)]


def main():
    global seed
    e1 = largest_magic_square([[7, 1, 4, 5, 6], [2, 5, 1, 6, 4], [1, 5, 4, 3, 2], [1, 2, 7, 3, 4]])
    e2 = largest_magic_square([[5, 1, 3, 1], [9, 3, 3, 1], [1, 3, 3, 8]])
    print(f"{e1} {e2}")
    lo_shu = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    edges = [
        largest_magic_square([[9]]),
        largest_magic_square([[3, 3], [3, 3]]),
        largest_magic_square([[1, 2], [3, 4]]),
        largest_magic_square(lo_shu),
        largest_magic_square([[1, 1, 1, 1], [1, 2, 7, 6], [1, 9, 5, 1], [1, 4, 3, 8]]),
        largest_magic_square([[1, 2, 3, 4, 5]]),
        largest_magic_square([[1, 2], [2, 1]]),
    ]
    print(" ".join(str(k) for k in edges))
    seed = 1895
    a = largest_magic_square([[1000000] * 50 for _ in range(50)])
    b = largest_magic_square(random_grid(50, 50, 1000000))
    c = largest_magic_square(random_grid(50, 50, 2))
    print(f"the most: {a} {b} {c}")
    ones = 0
    check = 0
    for _ in range(3000):
        m = 1 + next_random() % 5
        n = 1 + next_random() % 5
        k = largest_magic_square(random_grid(m, n, 3))
        if k == 1:
            ones += 1
        check = (check * 31 + k) % 1000000007
    print(f"3000 random cases: {ones} with none larger than 1, checksum {check}")


if __name__ == "__main__":
    main()
