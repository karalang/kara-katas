# LeetCode #3078 -- the ★ arm's mirror: every top-left corner in
# row-major order, each window checked cell by cell with two tables,
# letter to digit and digit to letter.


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
    seed = 3078

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    letters = "abcdefghijklmnopqrstuvwxyz"

    def pattern_from(board, r, c, h, w, shuffle):
        rows = []
        for i in range(h):
            row = ""
            for j in range(w):
                d = board[r + i][c + j]
                row += str(d) if nr() % 2 == 0 else shuffle[d]
            rows.append(row)
        return rows

    first = find_pattern([[1, 2, 2], [2, 2, 3], [2, 3, 3]], ["ab", "bb"])
    second = find_pattern([[1, 1, 2], [3, 3, 4], [6, 6, 6]], ["ab", "66"])
    third = find_pattern([[1, 2], [2, 1]], ["xx"])
    print(f"{first} {second} {third}")
    big = [[nr() % 10 for _ in range(50)] for _ in range(50)]
    shuffle = [letters[(7 * d + 3) % 26] for d in range(10)]
    cut = pattern_from(big, 45, 43, 4, 4, shuffle)
    striped = [[(i + j) % 2 for j in range(50)] for i in range(50)]
    print(f"{find_pattern(big, cut)} {find_pattern(striped, ['aa', 'aa'])}")
    found = 0
    total = 0
    check = 0
    for _ in range(3000):
        rows = 1 + nr() % 6
        cols = 1 + nr() % 6
        top = [2, 4, 10][nr() % 3]
        board = [[nr() % top for _ in range(cols)] for _ in range(rows)]
        h = 1 + nr() % rows
        w = 1 + nr() % cols
        shift = nr() % 26
        shuffle = [letters[(d + shift) % 26] for d in range(10)]
        if nr() % 2 == 0:
            r = nr() % (rows - h + 1)
            c = nr() % (cols - w + 1)
            pattern = pattern_from(board, r, c, h, w, shuffle)
        else:
            pattern = []
            for _ in range(h):
                row = ""
                for _ in range(w):
                    pick = nr() % 16
                    row += str(pick % top) if pick < 6 else letters[pick - 6]
                pattern.append(row)
        at = find_pattern(board, pattern)
        if at[0] >= 0:
            found += 1
            total += at[0] + at[1]
        check = (check * 31 + at[0] * 7 + at[1] + 8) % 1000000007
    print(f"3000 random boards: {found} found, place sum {total}, checksum {check}")


main()
