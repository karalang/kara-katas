#!/usr/bin/env python3
# LeetCode #3563: Lexicographically
# Smallest String After Adjacent
# Removals -- Python mirror of the
# star arm (deletable-interval table
# plus suffix DP; see the Kara file
# for the argument) and its harness.
# Output is byte-identical to the
# Kara arms.


def consecutive(x, y):
    d = abs(x - y)
    return d == 1 or d == 25


def lexicographically_smallest_string(s):
    b = s.encode()
    n = len(b)
    vals = [c - 97 for c in b]
    w = n + 1
    dele = [False] * (w * w)
    for i in range(w):
        dele[i * w + i] = True
    length = 2
    while length <= n:
        for i in range(n - length + 1):
            j = i + length
            k = i + 1
            while k < j:
                if (dele[(i + 1) * w + k]
                        and dele[(k + 1) * w + j]
                        and consecutive(
                            vals[i], vals[k])):
                    dele[i * w + j] = True
                    break
                k += 2
        length += 2
    best = [""] * w
    for i in range(n - 1, -1, -1):
        cur = s[i] + best[i + 1]
        j = i + 2
        while j <= n:
            if dele[i * w + j] and best[j] < cur:
                cur = best[j]
            j += 2
        best[i] = cur
    return best[0]


def fold_check(check, got):
    check = (check * 131 + len(got)) % 1000000007
    for c in got:
        check = (check * 131
                 + (ord(c) - 97 + 1)) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    alpha = "abcdez"
    seed, draw = next_random(seed)
    length = 1 + draw % 10
    out = []
    for _i in range(length):
        seed, draw = next_random(seed)
        out.append(alpha[draw % 6])
    return seed, "".join(out)


def main():
    cases = [
        "abc", "bcda", "zdce", "a",
        "ab", "az", "za", "aa",
        "ac", "abcd", "dcba", "abca",
        "ccba", "zabc", "azby", "zyxwv",
        "aceg",
    ]
    shown = [lexicographically_smallest_string(s)
             for s in cases]
    print(" ".join(f'"{x}"' for x in shown))
    big_cases = [
        "abcdezabcdez", "abcdabcdabcd",
        "ccbaabccbaab", "zdcezdcezdce",
        "zyxwvutsrqpo", "acegikmoqsuw",
        "aabbaabbaabb", "azbyazbyazby",
    ]
    big = 0
    for s in big_cases:
        big = fold_check(
            big, lexicographically_smallest_string(s))
    print(f"big case: checksum {big}")
    seed = 3563
    check = 0
    for _case in range(1000):
        seed, s = random_case(seed)
        check = fold_check(
            check, lexicographically_smallest_string(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
