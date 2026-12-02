# LeetCode #3078 bench -- the ★ arm: every top-left corner in row-major
# order, each window checked cell by cell with two tables, letter to
# digit and digit to letter.


def find_pattern(board, pattern):
    h, w = len(pattern), len(pattern[0])
    for r in range(len(board) - h + 1):
        for c in range(len(board[0]) - w + 1):
            digit_of = [-1] * 26
            letter_of = [-1] * 10
            fits = True
            for i in range(h):
                for j in range(w):
                    d = board[r + i][c + j]
                    p = pattern[i][j]
                    if p.isdigit():
                        fits = fits and int(p) == d
                    else:
                        l = ord(p) - ord('a')
                        if digit_of[l] == -1 and letter_of[d] == -1:
                            digit_of[l] = d
                            letter_of[d] = l
                        fits = fits and digit_of[l] == d and letter_of[d] == l
            if fits:
                return [r, c]
    return [-1, -1]


def main():
    count, size, rounds = 100, 50, 10
    letters = "abcdefghij"
    seed = 3078

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        board = [[nr() % 10 for _ in range(size)] for _ in range(size)]
        pattern = ["".join(letters[board[size - 4 + i][size - 4 + j]] for j in range(4)) for i in range(4)]
        cases.append((board, pattern))
    check = 0
    for rnd in range(rounds):
        for board, pattern in cases:
            at = find_pattern(board, pattern)
            check = (check * 31 + at[0] * 64 + at[1] + rnd) % 1000000007
    print(f"{count} boards of {size} x {size}, {rounds} rounds: checksum {check}")


main()
