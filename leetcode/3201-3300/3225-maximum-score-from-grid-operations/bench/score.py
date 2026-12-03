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


def main():
    seed = [3225]
    grids = []
    for _ in range(8):
        grids.append([[draw(1000000000, seed) for _ in range(100)] for _ in range(100)])
    total = 0
    check = 0
    for _ in range(3):
        for grid in grids:
            score = maximum_score(grid)
            total += score
            check = (check * 31 + score) % 1000000007
    print(f"8 grids of 100 x 100, 3 rounds: score sum {total}, checksum {check}")


main()
