# LeetCode #3110 bench -- the ★ arm's mirror: the bytes beside their own
# tail, each pair's absolute difference summed.


def score_of_string(s):
    b = s.encode()
    return sum(abs(x - y) for x, y in zip(b, b[1:]))


seed = 3110


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n = 12, 1000000
    cases = ["".join(chr(ord("a") + next_random() % 26) for _ in range(n)) for _ in range(count)]
    check = 0
    for s in cases:
        check = (check * 31 + score_of_string(s)) % 1000000007
    print(f"{count} strings of {n} letters: checksum {check}")


main()
