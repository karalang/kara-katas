#!/usr/bin/env python3
# LeetCode #2330: Valid Palindrome IV -- Python mirror of the star
# arm: two pointers counting mismatched mirror pairs, stopping at
# the third; at most two mismatches means at most two character
# changes make a palindrome.


def make_palindrome(s):
    bad = 0
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            bad += 1
            if bad > 2:
                return False
        i += 1
        j -= 1
    return True


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    letters = "abcd"
    seed, r = next_random(seed)
    n = 1 + r % 16
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(letters[r % 4])
    return seed, "".join(chars)


def main():
    shown = ["abcdeca", "abbab", "abca", "a", "aa", "ab", "abc",
             "abcd", "abcde", "abcdef", "racecar", "xyzabc"]
    print(" ".join(str(int(make_palindrome(s))) for s in shown))
    # every string over `abc` of length 1..7, by base-3 code,
    # least significant digit first
    check = found = combos = 0
    for n in range(1, 8):
        for code in range(3 ** n):
            s = "".join("abc"[(code // 3 ** i) % 3] for i in range(n))
            got = int(make_palindrome(s))
            combos += 1
            found += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: {combos} combos, {found} palindromable, checksum {check}")
    seed = 2330
    check = found = 0
    for _ in range(2000):
        seed, s = random_case(seed)
        got = int(make_palindrome(s))
        found += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {found} palindromable, checksum {check}")


if __name__ == "__main__":
    main()
