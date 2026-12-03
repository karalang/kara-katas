# LeetCode #3225 -- each column ends up black down to some height, and a
# white cell scores when a neighbouring column is black at its row, so
# column j scores its cells from its own height down to the taller of
# its neighbours. Read that as the larger of two runs, one paid by the
# left neighbour and one by the right, and keep one of them: a column
# at height h is open while it has not been paid from the left, and
# paid once it has, and only an open column takes the run its right
# neighbour pays. One step per pair of neighbouring heights. O(n^3)


def maximum_score(grid):
    n = len(grid)
    above = [[0] * (n + 1) for _ in range(n)]
    for j in range(n):
        for i in range(n):
            above[j][i + 1] = above[j][i] + grid[i][j]
    open_ = [0] * (n + 1)
    paid = [0] * (n + 1)
    for j in range(n - 1):
        next_open = [0] * (n + 1)
        next_paid = [0] * (n + 1)
        for nxt in range(n + 1):
            for h in range(n + 1):
                if nxt > h:
                    right = above[j][nxt] - above[j][h]
                    next_open[nxt] = max(next_open[nxt], open_[h] + right, paid[h])
                else:
                    left = above[j + 1][h] - above[j + 1][nxt]
                    before = max(open_[h], paid[h])
                    next_paid[nxt] = max(next_paid[nxt], before + left)
                    next_open[nxt] = max(next_open[nxt], before)
        open_ = next_open
        paid = next_paid
    return max(open_ + paid)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    a = next_random(seed)
    return (a * 32768 + next_random(seed)) % (top + 1)


def random_grid(n, top, seed):
    return [[draw(top, seed) for _ in range(n)] for _ in range(n)]


def main():
    cases = [
        [[0, 0, 0, 0, 0], [0, 0, 3, 0, 0], [0, 1, 0, 0, 0], [5, 0, 0, 3, 0], [0, 0, 0, 0, 2]],
        [[10, 9, 0, 0, 15], [7, 1, 0, 8, 0], [5, 20, 0, 11, 0], [0, 0, 0, 1, 2], [8, 12, 1, 10, 3]],
        [[5]],
        [[1, 2], [3, 4]],
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]],
        [[9, 1, 9], [9, 1, 9], [9, 1, 9]],
    ]
    answers = [maximum_score(grid) for grid in cases]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3225]
    random = random_grid(100, 1000000000, seed)
    full = [[1000000000] * 100 for _ in range(100)]
    print(f"[{maximum_score(random)}, {maximum_score(full)}]")
    total = 0
    check = 0
    for _ in range(1000):
        n = 1 + next_random(seed) % 8
        grid = random_grid(n, 20, seed)
        score = maximum_score(grid)
        total += score
        check = (check * 31 + score * n + 1) % 1000000007
    print(f"1000 random grids: score sum {total}, checksum {check}")


main()
