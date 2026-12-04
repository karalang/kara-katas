# LeetCode #3363 -- the bench in Python, the ★ arm: the diagonal for the
# child from the top left, a walk down the rows keeping the best for each
# column for the child from the top right, and the same walk over the
# grid transposed for the child from the bottom left.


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


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # a 1000 by 1000 grid, the constraints' most, values up to 1000 drawn
    # once; then 12 rounds, the r-th setting one room to (37 r) % 1001
    # and answering again
    seed = [3363]
    n = 1000
    grid = [[next_random(seed) % 1001 for _ in range(n)] for _ in range(n)]
    total = 0
    check = 0
    for r in range(12):
        grid[r * 7919 % n][r * 104729 % n] = r * 37 % 1001
        got = max_collected_fruits(grid)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"12 rounds over 1000 by 1000 rooms: sum {total}, checksum {check}")


main()
