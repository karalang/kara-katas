# LeetCode #3019: Number of Changing Keys -- the bench twin of keys.kara:
# the string lowered once, and every pair of neighbours that differ
# counted.


def count_key_changes(s):
    b = s.lower().encode()
    return sum(1 for i in range(1, len(b)) if b[i] != b[i - 1])


def main():
    count, n, rounds = 100000, 100, 10
    letters = "abcABC"
    seed = 3019
    strings = []
    for _ in range(count):
        chars = []
        for _ in range(n):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(letters[(seed // 65536) % 6])
        strings.append("".join(chars))
    check = 0
    for rnd in range(rounds):
        for s in strings:
            check = (check * 31 + count_key_changes(s) + rnd) % 1000000007
    print(f"{count} strings of {n} letters, {rounds} rounds: checksum {check}")


main()
