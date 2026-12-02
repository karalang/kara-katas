# LeetCode #3001: Minimum Moves to Capture The Queen -- the bench: every
# placement of the three pieces on distinct squares, 64 * 63 * 62 of
# them, answered in 400 rounds by ★.


def between(a, m, b):
    return min(a, b) < m < max(a, b)


def min_moves_to_capture_the_queen(a, b, c, d, e, f):
    rook = (a == e and not (c == a and between(b, d, f))) or (b == f and not (d == b and between(a, c, e)))
    bishop = abs(c - e) == abs(d - f) and not (abs(a - c) == abs(b - d) and abs(a - e) == abs(b - f) and between(c, a, e) and between(d, b, f))
    return 1 if rook or bishop else 2


def main():
    rounds = 400
    check = 0
    for rnd in range(rounds):
        for rook in range(64):
            for bishop in range(64):
                for queen in range(64):
                    if rook == bishop or rook == queen or bishop == queen:
                        continue
                    moves = min_moves_to_capture_the_queen(rook // 8 + 1, rook % 8 + 1, bishop // 8 + 1, bishop % 8 + 1, queen // 8 + 1, queen % 8 + 1)
                    check = (check * 31 + moves + rnd) % 1000000007
    print(f"249984 placements, {rounds} rounds: checksum {check}")


main()
