# LeetCode #3274 -- Python mirror of color.kara: a square's colour is
# the parity of its file plus its rank, and two squares match when the
# parities do.


def parity(square):
    data = square.encode()
    return ((data[0] - ord("a")) + (data[1] - ord("1"))) % 2


def check_two_chessboards(coordinate1, coordinate2):
    return parity(coordinate1) == parity(coordinate2)


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def square(index):
    return chr(ord("a") + index // 8) + chr(ord("1") + index % 8)


def show(b):
    return "true" if b else "false"


def main():
    answers = [
        check_two_chessboards("a1", "c3"),
        check_two_chessboards("a1", "h3"),
        check_two_chessboards("e4", "e4"),
        check_two_chessboards("a1", "h8"),
        check_two_chessboards("d5", "e5"),
    ]
    print("[" + ", ".join(show(a) for a in answers) + "]")
    squares = [square(i) for i in range(64)]
    same = 0
    check = 0
    for a in squares:
        for b in squares:
            bit = 1 if check_two_chessboards(a, b) else 0
            same += bit
            check = (check * 2 + bit) % 1000000007
    print(f"4096 pairs: {same} the same colour, checksum {check}")
    seed = [3274]
    same = 0
    check = 0
    for _ in range(100000):
        a = next_random(seed) % 64
        b = next_random(seed) % 64
        bit = 1 if check_two_chessboards(squares[a], squares[b]) else 0
        same += bit
        check = (check * 2 + bit) % 1000000007
    print(f"100000 random pairs: {same} the same colour, checksum {check}")


main()
