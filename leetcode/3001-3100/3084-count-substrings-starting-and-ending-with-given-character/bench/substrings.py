# LeetCode #3084 bench -- the ★ arm: m places hold c, and a substring
# is fixed by its two ends among them: m (m + 1) / 2.


def count_substrings(s, c):
    m = sum(1 for x in s if x == c)
    return m * (m + 1) // 2


def main():
    count, size, rounds = 20, 1000000, 3
    letters = "abcde"
    seed = 3084

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = ["".join(letters[nr() % 5] for _ in range(size)) for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for i, s in enumerate(cases):
            check = (check * 31 + count_substrings(s, letters[(i + rnd) % 5]) % 1000000007) % 1000000007
    print(f"{count} strings of {size} letters, {rounds} rounds: checksum {check}")


main()
