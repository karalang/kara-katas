# LeetCode #3120 -- the ★ arm's mirror: two tables of 26 flags, one for
# the lower-case letters seen and one for the upper-case; a letter is
# special when both of its flags are up.


def number_of_special_chars(word):
    lower = [False] * 26
    upper = [False] * 26
    for c in word:
        if c.islower():
            lower[ord(c) - ord('a')] = True
        else:
            upper[ord(c) - ord('A')] = True
    return sum(1 for i in range(26) if lower[i] and upper[i])


seed = 3120


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def word(n, span, upper):
    out = []
    for _ in range(n):
        letter = next_random() % span
        base = 65 if next_random() % 10 < upper else 97
        out.append(chr(base + letter))
    return "".join(out)


def main():
    print(f"{number_of_special_chars('aaAbcBC')} {number_of_special_chars('abc')} {number_of_special_chars('abBCab')}")
    wide = word(100000, 26, 2)
    print(f"{number_of_special_chars(wide)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 50
        span = 1 + next_random() % 26
        upper = next_random() % 11
        w = word(n, span, upper)
        special = number_of_special_chars(w)
        total += special
        check = (check * 31 + special) % 1000000007
    print(f"20000 random words: special sum {total}, checksum {check}")


main()
