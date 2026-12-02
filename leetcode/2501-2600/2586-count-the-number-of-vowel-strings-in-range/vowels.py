# LeetCode #2586: Count the Number of Vowel Strings in Range -- Python
# mirror of the ★ arm (vowels.kara): each word in the range read at its
# first and last character, and counted when both are vowels.


def is_vowel(c):
    return c in "aeiou"


def vowel_strings(words, left, right):
    count = 0
    for i in range(left, right + 1):
        word = words[i]
        if is_vowel(word[0]) and is_vowel(word[-1]):
            count += 1
    return count


# ---- test harness ---------------------------------------------------------

seed = 2586


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(length):
    vowels = "aeiou"
    letters = "abcdefghijklmnopqrstuvwxyz"
    word = ""
    for _ in range(length):
        if next_random() % 2 == 0:
            word += vowels[next_random() % 5]
        else:
            word += letters[next_random() % 26]
    return word


def show(words):
    return "[" + ", ".join(words) + "]"


def main():
    fixed = [
        (["are", "amy", "u"], 0, 2),
        (["hey", "aeo", "mu", "ooo", "artro"], 1, 4),
        (["a"], 0, 0),
        (["b", "ab", "ba", "aba"], 0, 3),
        (["e", "x", "o"], 1, 1),
        (["ie", "ou", "ae", "zz"], 2, 3),
    ]
    for words, left, right in fixed:
        print(f"{show(words)}, left = {left}, right = {right} -> {vowel_strings(words, left, right)}")
    for count, most, longest in [(2000, 12, 6), (20, 1000, 10)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            words = [random_word(next_random() % longest + 1) for _ in range(n)]
            a = next_random() % n
            b = next_random() % n
            found = vowel_strings(words, min(a, b), max(a, b))
            total += found
            check = (check * 31 + found) % 1000000007
        print(f"{count} lists of up to {most} words: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
