# LeetCode #3083 bench -- the ★ arm: the two-letter pieces in a set,
# and true when any piece's mirror is there too.


def is_substring_present(s):
    pieces = set()
    for i in range(1, len(s)):
        pieces.add((s[i - 1], s[i]))
    return any((b, a) in pieces for a, b in pieces)


def main():
    count, size, rounds = 100, 100000, 2
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3083

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for c in range(count):
        if c % 2 == 0:
            cases.append("".join(letters[i % 26] for i in range(size)))
        else:
            cases.append("".join(letters[nr() % 26] for _ in range(size)))
    check = 0
    for rnd in range(rounds):
        for s in cases:
            check = (check * 31 + int(is_substring_present(s)) + 1 + rnd) % 1000000007
    print(f"{count} strings of {size} letters, {rounds} rounds: checksum {check}")


main()
