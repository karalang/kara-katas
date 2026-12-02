# LeetCode #3001: Minimum Moves to Capture The Queen -- the mirror of
# capture.kara: 1 when the rook or the bishop reaches the queen now,
# unblocked by the other, else 2.


def between(a, m, b):
    return min(a, b) < m < max(a, b)


def min_moves_to_capture_the_queen(a, b, c, d, e, f):
    rook = (a == e and not (c == a and between(b, d, f))) or (b == f and not (d == b and between(a, c, e)))
    bishop = abs(c - e) == abs(d - f) and not (abs(a - c) == abs(b - d) and abs(a - e) == abs(b - f) and between(c, a, e) and between(d, b, f))
    return 1 if rook or bishop else 2


def main():
    print(f"{min_moves_to_capture_the_queen(1, 1, 8, 8, 2, 3)} {min_moves_to_capture_the_queen(5, 3, 3, 4, 5, 2)}")
    placements = 0
    ones = 0
    check = 0
    for rook in range(64):
        for bishop in range(64):
            for queen in range(64):
                if rook == bishop or rook == queen or bishop == queen:
                    continue
                moves = min_moves_to_capture_the_queen(rook // 8 + 1, rook % 8 + 1, bishop // 8 + 1, bishop % 8 + 1, queen // 8 + 1, queen % 8 + 1)
                placements += 1
                if moves == 1:
                    ones += 1
                check = (check * 31 + moves) % 1000000007
    print(f"{placements} placements: {ones} in one move")
    print(f"checksum {check}")


main()
