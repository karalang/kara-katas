# LeetCode #2982: Find Longest Special Substring That Occurs Thrice II --
# the bench mirror of special.kara: each letter's three longest runs a >= b >= c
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


SEED = [2982]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 20, 5
    cases = []
    for _ in range(count):
        out = []
        c = 0
        for i in range(500000):
            if i == 0 or next_random() % 10 >= 9:
                c = next_random() % 3
            out.append(chr(97 + c))
        cases.append("".join(out))
    check = 0
    for rnd in range(rounds):
        for s in cases:
            check = (check * 31 + maximum_length(s) + 1 + rnd) % 1000000007
    print(f"{count} strings of 500000 letters, {rounds} rounds: checksum {check}")


main()
