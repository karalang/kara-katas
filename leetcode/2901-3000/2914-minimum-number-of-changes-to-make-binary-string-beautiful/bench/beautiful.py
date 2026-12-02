# LeetCode #2914: Minimum Number of Changes to Make Binary String
# Beautiful -- the bench's Python mirror (see beautiful.kara).


def min_changes(s):
    b = s.encode()
    changes = 0
    for i in range(0, len(b), 2):
        if b[i] != b[i + 1]:
            changes += 1
    return changes


def main():
    seed = 2914

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 400, 10, 100000
    cases = []
    for _ in range(count):
        mean = 1 + next_random() % 20
        bit = next_random() % 2
        chars = []
        for _ in range(n):
            if next_random() % mean == 0:
                bit = 1 - bit
            chars.append("0" if bit == 0 else "1")
        cases.append("".join(chars))
    total = 0
    check = 0
    for rnd in range(rounds):
        for s in cases:
            changes = min_changes(s)
            total += changes
            check = (check * 31 + changes + rnd) % 1000000007
    print(f"{count} strings of {n}, {rounds} rounds: changes total {total}, checksum {check}")


main()
