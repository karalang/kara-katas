# LeetCode #3363 -- the ★ arm in Python: the child from the top left
# corner can only walk the diagonal, n - 1 steps for n - 1 rows and
# columns; the child from the top right moves down a row each step and
# can only stand where it can still reach the corner, on or above the
# diagonal, so its best is a walk down the rows keeping the best for
# each column; the child from the bottom left is the same walk over the
# grid transposed. The diagonal's rooms are the first child's.


def max_collected_fruits(fruits):
    n = len(fruits)
    diagonal = sum(fruits[i][i] for i in range(n))
    transposed = [[fruits[i][j] for i in range(n)] for j in range(n)]
    return diagonal + from_top_right(fruits) + from_top_right(transposed)


def from_top_right(fruits):
    n = len(fruits)
    best = [-1] * n
    best[n - 1] = fruits[0][n - 1]
    for i in range(1, n):
        nxt = [-1] * n
        for j in range(max(i, n - 1 - i), n):
            came = -1
            for k in range(max(j - 1, 0), min(j + 2, n)):
                came = max(came, best[k])
            if came >= 0:
                nxt[j] = came + (0 if j == i else fruits[i][j])
        best = nxt
    return best[n - 1]


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_grid(seed, n, top):
    return [[next_random(seed) % (top + 1) for _ in range(n)] for _ in range(n)]


def main():
    # LeetCode's two examples and three more: all 0s, the smallest grid,
    # and 1 to 9, where only the rooms holding 2 and 4 are missed
    examples = [
        [[1, 2, 3, 4], [5, 6, 8, 7], [9, 10, 11, 12], [13, 14, 15, 16]],
        [[1, 1], [1, 1]],
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]],
        [[0, 5], [7, 0]],
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    ]
    print(f"[{', '.join(str(max_collected_fruits(e)) for e in examples)}]")
    # 1000 by 1000, the constraints' most: every room 1000; random to
    # 1000; and random to 1000 with the diagonal empty
    seed = [3363]
    n = 1000
    full = [[1000] * n for _ in range(n)]
    rand = random_grid(seed, n, 1000)
    hollow = [row[:] for row in rand]
    for i in range(n):
        hollow[i][i] = 0
    big = [max_collected_fruits(full), max_collected_fruits(rand), max_collected_fruits(hollow)]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random grids of 2 to 12 rooms a side, values from 0 to a top
    # of 0 to 9
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 11
        top = next_random(seed) % 10
        got = max_collected_fruits(random_grid(seed, n, top))
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random grids: sum {total}, checksum {check}")


main()
