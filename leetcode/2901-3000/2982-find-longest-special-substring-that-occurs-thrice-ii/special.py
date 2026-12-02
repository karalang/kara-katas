# LeetCode #2982: Find Longest Special Substring That Occurs Thrice II --
# the mirror of special.kara: each letter's three longest runs a >= b >= c
# give max(a - 2, min(a - 1, b), c).


def maximum_length(s):
    top = [[0, 0, 0] for _ in range(26)]
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        c = ord(s[i]) - 97
        run = j - i
        for k in range(3):
            if run > top[c][k]:
                top[c][k], run = run, top[c][k]
        i = j
    best = 0
    for a, b, c in top:
        best = max(best, a - 2, min(b, a - 1), c)
    return best if best > 0 else -1


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def word(n, alphabet, stay):
    out = []
    c = 0
    for i in range(n):
        if i == 0 or next_random() % 100 >= stay:
            c = next_random() % alphabet
        out.append(chr(97 + c))
    return "".join(out)


def main():
    print(f"{maximum_length('aaaa')} {maximum_length('abcdef')} {maximum_length('abcaba')}")
    same = "q" * 500000
    SEED[0] = 2982
    long_runs = word(500000, 2, 99)
    short_runs = word(500000, 26, 0)
    print(f"{maximum_length(same)} {maximum_length(long_runs)} {maximum_length(short_runs)}")
    total = 0
    none = 0
    check = 0
    for _ in range(20000):
        n = 3 + next_random() % 498
        alphabet = [1, 2, 3, 26][next_random() % 4]
        stay = next_random() % 100
        s = word(n, alphabet, stay)
        longest = maximum_length(s)
        if longest < 0:
            none += 1
        else:
            total += longest
        check = (check * 31 + longest + 1) % 1000000007
    print(f"20000 random strings: {none} with none, lengths {total}, checksum {check}")


main()
