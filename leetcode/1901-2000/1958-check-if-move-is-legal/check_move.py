# LeetCode #1958: Check if Move is Legal -- the ★ arm in Python


def check_move(board, r_move, c_move, color):
    other = "W" if color == "B" else "B"
    for dr in range(-1, 2):
        for dc in range(-1, 2):
            if dr == 0 and dc == 0:
                continue
            r, c = r_move + dr, c_move + dc
            passed = 0
            while 0 <= r < 8 and 0 <= c < 8 and board[r][c] == other:
                r += dr
                c += dc
                passed += 1
            if passed > 0 and 0 <= r < 8 and 0 <= c < 8 and board[r][c] == color:
                return True
    return False


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def board_of(rows):
    return [list(r) for r in rows]


def random_board(free):
    board = []
    for _ in range(8):
        row = []
        for _ in range(8):
            if next_random() % 6 < free:
                row.append(".")
            elif next_random() % 2 == 0:
                row.append("B")
            else:
                row.append("W")
        board.append(row)
    return board


def b(x):
    return "true" if x else "false"


def main():
    global seed
    one = board_of(["...B....", "...W....", "...W....", "...W....", "WBB.WWWB", "...B....", "...B....", "...W...."])
    two = board_of(["........", ".B..W...", "..W.....", "...WB...", "........", "....BW..", "......W.", ".......B"])
    print(b(check_move(one, 4, 3, "B")), b(check_move(two, 4, 4, "W")))
    E = ["........"] * 7
    three = board_of([".WB....."] + E)
    gap = board_of([".W.B...."] + E)
    opn = board_of([".WWWWWWW"] + E)
    own = board_of([".BW....."] + E)
    diagonal = board_of(["........", ".W......", "..W.....", "...W....", "....W...", ".....W..", "......W.", ".......B"])
    ring = board_of(["........", "........", "..WWW...", "..W.W...", "..WWW...", "........", "........", "........"])
    print(b(check_move(three, 0, 0, "B")), b(check_move(gap, 0, 0, "B")), b(check_move(opn, 0, 0, "B")), b(check_move(own, 0, 0, "B")), b(check_move(diagonal, 0, 0, "B")), b(check_move(ring, 3, 3, "W")))
    seed = 1958
    legal = moves = check = 0
    for _ in range(200):
        board = random_board(2)
        for r in range(8):
            for c in range(8):
                if board[r][c] == ".":
                    for color in "BW":
                        moves += 1
                        ok = check_move(board, r, c, color)
                        if ok:
                            legal += 1
                        check = (check * 31 + (1 if ok else 2)) % 1000000007
    print(f"the most: {legal} legal of {moves} moves, checksum {check}")
    check = legal = 0
    for _ in range(3000):
        free = 1 + next_random() % 4
        board = random_board(free)
        r = next_random() % 8
        c = next_random() % 8
        board[r][c] = "."
        color = "B" if next_random() % 2 == 0 else "W"
        ok = check_move(board, r, c, color)
        if ok:
            legal += 1
        check = (check * 31 + (1 if ok else 2)) % 1000000007
    print(f"3000 random cases: {legal} legal, checksum {check}")


main()
