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
    print(f"{str(is_valid('234Adas')).lower()} {str(is_valid('b3')).lower()} {str(is_valid('a3$e')).lower()}")
    pools = ["aeiouAEIOUbcdxyzBCDXYZ", "aEbC0123456789", "aeIOUbcdXYZ0189@#$"]
    valid = 0
    check = 0
    for place in range(5000):
        pool = pools[next_random() % 3]
        n = 1 + next_random() % 20
        word = "".join(pool[next_random() % len(pool)] for _ in range(n))
        if is_valid(word):
            valid += 1
            check = (check * 31 + place) % 1000000007
    print(f"5000 random words: {valid} valid, checksum {check}")


main()
