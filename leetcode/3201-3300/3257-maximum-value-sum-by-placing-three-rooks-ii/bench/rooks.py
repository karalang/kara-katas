# LeetCode #3257 -- for every row that could hold the middle rook, the
# top three column maxima above and below it, kept as running per-column
# maxima, against the row's top three. The bench, in Python.


def top_three(values):
    top = []
    for col, v in enumerate(values):
        top.append((v, col))
        i = len(top) - 1
        while i > 0 and top[i][0] > top[i - 1][0]:
            top[i], top[i - 1] = top[i - 1], top[i]
            i -= 1
        if len(top) > 3:
            top.pop()
    return top


def maximum_value_sum(board):
    m = len(board)
    n = len(board[0])
    below = [[] for _ in range(m)]
    column_best = [-(1 << 63)] * n
    for r in range(m - 1, 0, -1):
        for c in range(n):
            column_best[c] = max(column_best[c], board[r][c])
        below[r - 1] = top_three(column_best)
    best = -(1 << 63)
    column_above = list(board[0])
    for r in range(1, m - 1):
        above = top_three(column_above)
        middle = top_three(board[r])
        for v1, c1 in above:
            for v2, c2 in middle:
                if c2 == c1:
                    continue
                for v3, c3 in below[r]:
                    if c3 != c1 and c3 != c2:
                        best = max(best, v1 + v2 + v3)
        for c in range(n):
            column_above[c] = max(column_above[c], board[r][c])
    return best


seed = 3257


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_board(m, n, low, high):
    # an m by n board of values from low to high; a value is drawn from
    # two random numbers, since one reaches only 32767
    board = []
    for _ in range(m):
        row = []
        for _ in range(n):
            a = next_random()
            b = next_random()
            row.append(low + (a * 32768 + b) % (high - low + 1))
        board.append(row)
    return board


def main():
    # 16 boards of 500 rows by 500 columns, the constraints' most, with
    # values from -10^9 to 10^9, all drawn before any is answered
    boards = [random_board(500, 500, -1000000000, 1000000000) for _ in range(16)]
    total = check = 0
    for board in boards:
        best = maximum_value_sum(board)
        total += best
        check = (check * 31 + best + 3000000000) % 1000000007
    print(f"16 boards of 500 by 500: best sum {total}, checksum {check}")


main()
