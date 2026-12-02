# LeetCode #3083 -- the ★ arm's mirror: the two-letter pieces in a set,
# and true when any piece's mirror is there too.


def is_substring_present(s):
    pieces = {(s[i - 1], s[i]) for i in range(1, len(s))}
    return any((b, a) in pieces for a, b in pieces)


def main():
    print(f"{str(is_substring_present('leetcode')).lower()} {str(is_substring_present('abcba')).lower()} {str(is_substring_present('abcd')).lower()}")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    print(f"{str(is_substring_present(alphabet)).lower()} {str(is_substring_present(alphabet + alphabet[::-1])).lower()}")
    seed = 3083

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    found = 0
    check = 0
    for _ in range(20000):
        size = [2, 5, 26][nr() % 3]
        n = 1 + nr() % 20
        s = "".join(alphabet[nr() % size] for _ in range(n))
        present = is_substring_present(s)
        if present:
            found += 1
        check = (check * 31 + int(present) + 1) % 1000000007
    print(f"20000 random strings: {found} true, checksum {check}")


main()
