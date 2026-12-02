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


def main():
    count, n = 20, 200000
    words = []
    for w in range(count):
        span = 26 - w % 26
        upper = w % 11
        out = []
        for _ in range(n):
            letter = next_random() % span
            base = 65 if next_random() % 10 < upper else 97
            out.append(chr(base + letter))
        words.append("".join(out))
    check = 0
    for _ in range(5):
        for word in words:
            check = (check * 31 + number_of_special_chars(word)) % 1000000007
    print(f"{count} words of {n} letters, 5 rounds: checksum {check}")


main()
