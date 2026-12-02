# LeetCode #1878: Get Biggest Three Rhombus Sums in a Grid -- the bench in
# Python: the same ★ algorithm and workload as get_biggest_three.kara.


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


seed = 1878


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    grids = [[[1 + next_random() % 100000 for _ in range(50)] for _ in range(50)] for _ in range(100)]
    check = 0
    for call in range(500):
        for x in get_biggest_three(grids[(check * 7 + call) % 100]):
            check = (check * 31 + x) % 1000000007
    print(f"500 calls: checksum {check}")


main()
