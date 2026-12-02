# LeetCode #1958 bench: 100 random boards built once, each cell free one
# time in 3, then 3 * 10^6 calls of the ★ arm, each on the board, the cell
# and the color the checksum so far picks.


def check_move(board, r_move, c_move, color):
    # from the move, each of the eight directions walked over the other
    # color's pieces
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


seed = 1958


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


boards = []
for _ in range(100):
    board = []
    for _ in range(8):
        row = []
        for _ in range(8):
            x = next_random() % 3
            row.append("." if x == 0 else "B" if x == 1 else "W")
        board.append(row)
    boards.append(board)
check = 0
for _ in range(3000000):
    cell = check % 64
    color = "B" if check % 2 == 0 else "W"
    ok = check_move(boards[check % 100], cell // 8, cell % 8, color)
    check = (check * 31 + (7 if ok else 3)) % 1000000007
print(f"3000000 calls: checksum {check}")
