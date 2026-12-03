# LeetCode #3256 -- Python mirror of the starred arm: each row keeps its
# top three cells, and every triple of rows tries its 27 combinations.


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
    examples = [
        [[-3, 1, 1, 1], [-3, 1, -3, 1], [-3, 2, 1, 1]],
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        [[100, 9, 9], [99, 1, 1], [99, 1, 1]],
    ]
    for board in examples:
        print(maximum_value_sum(board))
    wide = random_board(100, 100, -1000000000, 1000000000)
    low = [[-1000000000] * 100 for _ in range(100)]
    small = random_board(100, 100, -50, 50)
    flat = random_board(3, 100, -1000000000, 1000000000)
    tall = random_board(100, 3, -1000000000, 1000000000)
    print(f"{maximum_value_sum(wide)} {maximum_value_sum(low)} {maximum_value_sum(small)} {maximum_value_sum(flat)} {maximum_value_sum(tall)}")
    total = 0
    check = 0
    for _ in range(3000):
        m = 3 + next_random() % 6
        n = 3 + next_random() % 6
        best = maximum_value_sum(random_board(m, n, -20, 20))
        total += best
        check = (check * 31 + best + 1000) % 1000000007
    print(f"3000 random boards: best sum {total}, checksum {check}")


main()
