# LeetCode #3084 -- the ★ arm's mirror: m places hold c, and a
# substring is fixed by its two ends among them: m (m + 1) / 2.


def count_substrings(s, c):
    m = sum(1 for x in s if x == c)
    return m * (m + 1) // 2


def main():
    print(f"{count_substrings('abada', 'a')} {count_substrings('zzz', 'z')}")
    long = "a" * 100000
    print(f"{count_substrings(long, 'a')} {count_substrings(long, 'b')}")
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3084

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        size = [2, 5, 26][nr() % 3]
        n = 1 + nr() % 40
        s = "".join(letters[nr() % size] for _ in range(n))
        c = letters[nr() % size]
        count = count_substrings(s, c)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random strings: count sum {total}, checksum {check}")


main()
