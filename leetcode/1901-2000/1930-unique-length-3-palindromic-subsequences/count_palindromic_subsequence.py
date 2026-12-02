# LeetCode #1930: Unique Length-3 Palindromic Subsequences --
# the ★ arm in Python


def count_palindromic_subsequence(s):
    first = [-1] * 26
    last = [-1] * 26
    for i, ch in enumerate(s):
        c = ord(ch) - 97
        if first[c] == -1:
            first[c] = i
        last[c] = i
    count = 0
    for c in range(26):
        if first[c] != -1 and last[c] - first[c] >= 2:
            middle = [False] * 26
            for i in range(first[c] + 1, last[c]):
                middle[ord(s[i]) - 97] = True
            count += sum(middle)
    return count


seed = [1930]


def next_random():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def letters(n, k):
    return "".join(chr(97 + next_random() % k) for _ in range(n))


def main():
    f = count_palindromic_subsequence
    print(f"{f('aabca')} {f('adc')} {f('bbcbaba')}")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    edges = ["aaa", "aba", "abc", "abcba", alphabet + alphabet[::-1]]
    print(" ".join(str(f(e)) for e in edges))
    same = "a" * 100000
    wild = letters(100000, 26)
    pairs = "ab" * 50000
    print(f"the most: {f(same)} {f(wild)} {f(pairs)}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random() % 10
        k = 1 + next_random() % 5
        s = letters(n, k)
        got = f(s)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"3000 random cases: {total} palindromes in all, checksum {check}")


main()
