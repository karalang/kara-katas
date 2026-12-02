# LeetCode #2942: Find Words Containing Character -- mirror of
# words.kara (★): each word asked whether it contains the letter.


def find_words_containing(words, x):
    return [i for i, word in enumerate(words) if x in word]


seed = 2942


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def letter(i):
    return "abcdefghijklmnopqrstuvwxyz"[i]


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    a = find_words_containing(["leet", "code"], "e")
    words = ["abc", "bcd", "aaaa", "cbc"]
    print(f"{fmt(a)} {fmt(find_words_containing(words, 'a'))} {fmt(find_words_containing(words, 'z'))}")
    full = ["".join(letter((j + 1) % 26 if j % 26 == i % 26 else j % 26) for j in range(50)) for i in range(50)]
    print(f"{len(find_words_containing(full, 'q'))} {fmt(find_words_containing(full, 'a'))}")
    found = 0
    check = 0
    for _ in range(5000):
        n = 1 + next_random() % 50
        kinds = 1 + next_random() % 26
        words = []
        for _ in range(n):
            length = 1 + next_random() % 50
            words.append("".join(letter(next_random() % kinds) for _ in range(length)))
        first = next_random()
        x = letter(first % (1 + next_random() % 26))
        hits = find_words_containing(words, x)
        found += len(hits)
        check = (check * 31 + len(hits)) % 1000000007
        for i in hits:
            check = (check * 31 + i) % 1000000007
    print(f"5000 random cases: {found} words found, checksum {check}")


main()
