# LeetCode #3274 -- the bench, in Python, the same as color.kara: a square's colour is
# the parity of its file plus its rank, and two squares match when the
# parities do.


def parity(square):
    data = square.encode()
    return ((data[0] - ord("a")) + (data[1] - ord("1"))) % 2


def check_two_chessboards(coordinate1, coordinate2):
    return parity(coordinate1) == parity(coordinate2)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def square(index):
    return chr(ord("a") + index // 8) + chr(ord("1") + index % 8)


def main():
    # 4000000 random pairs of the 64 squares, all drawn before any is
    # answered
    seed = [3274]
    squares = [square(i) for i in range(64)]
    pairs = []
    for _ in range(4000000):
        a = next_random(seed) % 64
        b = next_random(seed) % 64
        pairs.append((a, b))
    same = 0
    check = 0
    for a, b in pairs:
        bit = 1 if check_two_chessboards(squares[a], squares[b]) else 0
        same += bit
        check = (check * 2 + bit) % 1000000007
    print(f"4000000 random pairs: {same} the same colour, checksum {check}")


main()
