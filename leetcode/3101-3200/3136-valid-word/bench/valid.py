# LeetCode #3136 -- the ★ arm's mirror: one pass with two flags; any
# character that is neither a letter nor a digit ends it at once.


def is_valid(word):
    if len(word) < 3:
        return False
    vowel = False
    consonant = False
    for c in word:
        if c.isascii() and c.isalpha():
            if c in "aeiouAEIOU":
                vowel = True
            else:
                consonant = True
        elif not (c.isascii() and c.isdigit()):
            return False
    return vowel and consonant


seed = 3136


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    pools = ["aeiouAEIOUbcdxyzBCDXYZ", "aEbC0123456789", "aeIOUbcdXYZ0189@#$"]
    words = []
    for _ in range(100000):
        pool = pools[next_random() % 3]
        n = 1 + next_random() % 20
        words.append("".join(pool[next_random() % len(pool)] for _ in range(n)))
    check = 0
    for _ in range(50):
        for place, word in enumerate(words):
            if is_valid(word):
                check = (check * 31 + place) % 1000000007
    print(f"100000 words, 50 rounds: checksum {check}")


main()
