# LeetCode #3256 -- each row keeps its top three cells, and every triple
# of rows tries its 27 combinations. The bench, in Python.


def top_three(row):
    top = []
    for col, v in enumerate(row):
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
    tops = [top_three(row) for row in board]
    best = -(1 << 63)
    for r1 in range(m):
        for r2 in range(r1 + 1, m):
            for r3 in range(r2 + 1, m):
                for v1, c1 in tops[r1]:
                    for v2, c2 in tops[r2]:
                        if c2 == c1:
                            continue
                        for v3, c3 in tops[r3]:
                            if c3 != c1 and c3 != c2:
                                best = max(best, v1 + v2 + v3)
    return best


seed = 3256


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
    # 10 boards of 100 rows by 100 columns, the constraints' most, with
    # values from -10^9 to 10^9, all drawn before any is answered
    boards = [random_board(100, 100, -1000000000, 1000000000) for _ in range(10)]
    total = check = 0
    for board in boards:
        best = maximum_value_sum(board)
        total += best
        check = (check * 31 + best + 3000000000) % 1000000007
    print(f"10 boards of 100 by 100: best sum {total}, checksum {check}")


main()
