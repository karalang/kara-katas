# LeetCode #1878: Get Biggest Three Rhombus Sums in a Grid -- the ★ arm in
# Python


def keep(top, s):
    if s in top:
        return
    top.append(s)
    top.sort(reverse=True)
    if len(top) > 3:
        top.pop()


def get_biggest_three(grid):
    m, n = len(grid), len(grid[0])
    top = []
    for r in range(m):
        for c in range(n):
            keep(top, grid[r][c])
            k = 1
            while r + 2 * k < m and c >= k and c + k < n:
                s = 0
                for i in range(k):
                    s += grid[r + i][c + i]
                    s += grid[r + k + i][c + k - i]
                    s += grid[r + 2 * k - i][c - i]
                    s += grid[r + k - i][c - k + i]
                keep(top, s)
                k += 1
    return top


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(sums):
    return "[" + ",".join(str(x) for x in sums) + "]"


def main():
    global seed
    first = [[3, 4, 5, 1, 3], [3, 3, 4, 2, 3], [20, 30, 200, 40, 10], [1, 5, 5, 4, 1], [4, 3, 2, 2, 5]]
    second = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    third = [[7, 7, 7]]
    print(" ".join(show(get_biggest_three(g)) for g in [first, second, third]))
    one = [[5]]
    column = [[1], [9], [4], [9]]
    ones = [[1] * 3 for _ in range(3)]
    tie = [[1, 1, 1], [1, 4, 1], [1, 1, 1]]
    print(" ".join(show(get_biggest_three(g)) for g in [one, column, ones, tie]))
    tops = [[100000] * 50 for _ in range(50)]
    seed = 1878
    climbing = []
    random = []
    for r in range(50):
        row = []
        noise = []
        for c in range(50):
            row.append(50 * r + c + 1)
            noise.append(1 + next_random() % 100000)
        climbing.append(row)
        random.append(noise)
    print("the most: " + " ".join(show(get_biggest_three(g)) for g in [tops, climbing, random]))
    check = 0
    short = 0
    for _ in range(3000):
        m = 1 + next_random() % 6
        n = 1 + next_random() % 6
        grid = [[1 + next_random() % 20 for _ in range(n)] for _ in range(m)]
        sums = get_biggest_three(grid)
        if len(sums) < 3:
            short += 1
        for x in sums:
            check = (check * 31 + x) % 1000000007
        check = (check * 31 + 7) % 1000000007
    print(f"3000 random grids: {short} with fewer than three, checksum {check}")


if __name__ == "__main__":
    main()
