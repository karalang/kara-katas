# LeetCode #2000: Reverse Prefix of Word -- the ★ arm in Python

def reverse_prefix(word, ch):
    letters = list(word)
    if ch in letters:
        i, j = 0, letters.index(ch)
        while i < j:
            letters[i], letters[j] = letters[j], letters[i]
            i += 1
            j -= 1
    return "".join(letters)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(n, letters):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    return "".join(alphabet[next_random() % letters] for _ in range(n))


def fold(word):
    h = 0
    for c in word:
        h = (h * 31 + ord(c)) % 1000000007
    return h


def main():
    global seed
    a = reverse_prefix("abcdefd", "d")
    b = reverse_prefix("xyxzxe", "z")
    c = reverse_prefix("abcd", "z")
    print(f"{a} {b} {c}")
    edges = [
        reverse_prefix("abc", "a"),
        reverse_prefix("abc", "c"),
        reverse_prefix("abab", "b"),
        reverse_prefix("q", "q"),
        reverse_prefix("aaaa", "a"),
    ]
    print(" ".join(edges))
    seed = 2000
    nowhere = random_word(250, 25)
    last = random_word(249, 25) + "z"
    rnd = random_word(250, 26)
    print(f"the most: {fold(reverse_prefix(nowhere, 'z'))} {fold(reverse_prefix(last, 'z'))} {fold(reverse_prefix(rnd, 'm'))}")
    alphabet = "abcdef"
    changed = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        word = random_word(n, 5)
        ch = alphabet[next_random() % 6]
        got = reverse_prefix(word, ch)
        if got != word:
            changed += 1
        check = (check * 7 + fold(got)) % 1000000007
    print(f"3000 random cases: {changed} changed, checksum {check}")


if __name__ == "__main__":
    main()
