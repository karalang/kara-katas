# LeetCode #3121 -- the ★ arm's mirror: for each letter the last place it
# is seen in lower case and the first in upper case; special when both
# are seen and the last lower-case place comes first.


def number_of_special_chars(word):
    none = -1
    last_lower = [none] * 26
    first_upper = [none] * 26
    for i, c in enumerate(word):
        if c.islower():
            last_lower[ord(c) - ord('a')] = i
        elif first_upper[ord(c) - ord('A')] == none:
            first_upper[ord(c) - ord('A')] = i
    return sum(1 for i in range(26) if last_lower[i] != none and first_upper[i] != none and last_lower[i] < first_upper[i])


seed = 3121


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
    print(f"{number_of_special_chars('aaAbcBC')} {number_of_special_chars('abc')} {number_of_special_chars('AbBCab')}")
    wide = word(50000, 26, 0) + word(50000, 13, 10)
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
