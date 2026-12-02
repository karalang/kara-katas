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
        base = 65 if next_random() % 1000 < upper else 97
        out.append(chr(base + letter))
    return "".join(out)


def main():
    count, n = 20, 200000
    words = []
    for w in range(count):
        span = 26 - w % 20
        stray = w % 4
        words.append(word(n // 2, span, stray) + word(n // 2, span, 1000 - stray))
    check = 0
    for _ in range(10):
        for wd in words:
            check = (check * 31 + number_of_special_chars(wd)) % 1000000007
    print(f"{count} words of {n} letters, 10 rounds: checksum {check}")


main()
