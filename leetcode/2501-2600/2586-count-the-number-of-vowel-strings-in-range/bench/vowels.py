# LeetCode #2586: Count the Number of Vowel Strings in Range -- the ★ arm
# in Python, benched: the same end test and the same workload as
# vowels.kara.


def is_vowel(c):
    return c in "aeiou"


def vowel_strings(words, left, right):
    count = 0
    for i in range(left, right + 1):
        word = words[i]
        if is_vowel(word[0]) and is_vowel(word[-1]):
            count += 1
    return count


seed = 2586


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def random_word(length):
    word = []
    for _ in range(length):
        if next_random() % 2 == 0:
            word.append("aeiou"[next_random() % 5])
        else:
            word.append("abcdefghijklmnopqrstuvwxyz"[next_random() % 26])
    return "".join(word)


def main():
    lists = [[random_word(next_random() % 10 + 1) for _ in range(100000)] for _ in range(4)]
    count = len(lists)
    check = 0
    for p in range(50):
        for l in range(count):
            at = wide() % 100000
            lists[l][at] = random_word(next_random() % 10 + 1)
        start = check % count
        for i in range(count):
            a = wide() % 100000
            b = wide() % 100000
            check = (check * 31 + vowel_strings(lists[(start + i) % count], min(a, b), max(a, b)) + p) % 1000000007
    print(f"50 passes over 4 lists of 100000 words: checksum {check}")


main()
