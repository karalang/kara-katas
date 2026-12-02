# LeetCode #2914: Minimum Number of Changes to Make Binary String
# Beautiful -- the Python mirror of the ★ arm (beautiful.kara): each
# unequal aligned pair costs one change.


def min_changes(s):
    return sum(s[i] != s[i + 1] for i in range(0, len(s), 2))


seed = 2914


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(min_changes("1001"), min_changes("10"), min_changes("0000"))
    print(min_changes("01" * 50000))
    total = check = 0
    for c in range(3005):
        n = 2 * (1 + next_random() % 500) if c < 3000 else 100000
        mean = 1 + next_random() % 20
        bit = next_random() % 2
        chars = []
        for _ in range(n):
            if next_random() % mean == 0:
                bit = 1 - bit
            chars.append(str(bit))
        changes = min_changes("".join(chars))
        total += changes
        check = (check * 31 + changes) % 1000000007
    print(f"3005 random strings: changes total {total}, checksum {check}")


main()
