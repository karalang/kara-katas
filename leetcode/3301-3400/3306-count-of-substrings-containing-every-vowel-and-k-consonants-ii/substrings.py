# LeetCode #3306 -- Python mirror of substrings.kara: exactly k
# consonants as at least k minus at least k + 1, each a sliding window
# whose left edge moves on while it holds every vowel and enough
# consonants, the edge then being the count for that right end.

VOWELS = "aeiou"


def at_least(word, bound):
    seen = [0, 0, 0, 0, 0]
    kinds = 0
    consonants = 0
    left = 0
    count = 0
    for c in word:
        v = VOWELS.find(c)
        if v < 0:
            consonants += 1
        else:
            if seen[v] == 0:
                kinds += 1
            seen[v] += 1
        while kinds == 5 and consonants >= bound:
            w = VOWELS.find(word[left])
            if w < 0:
                consonants -= 1
            else:
                seen[w] -= 1
                if seen[w] == 0:
                    kinds -= 1
            left += 1
        count += left
    return count


def count_of_substrings(word, k):
    return at_least(word, k) - at_least(word, k + 1)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def word_of(length, consonants):
    letters = "aeioubcdfghjklmnpqrstvwxyz"[: 5 + consonants]
    return "".join(letters[next_random() % (5 + consonants)] for _ in range(length))


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [("aeioqq", 1), ("aeiou", 0), ("ieaouqqieaouqq", 1), ("abeciodu", 3), ("aeiobcdaeio", 0)]
    print(show([count_of_substrings(word, k) for word, k in examples]))
    seed = 3306
    mixed = word_of(200000, 2)
    vowels = word_of(200000, 0)
    print(show([count_of_substrings(mixed, 0), count_of_substrings(mixed, 5), count_of_substrings(mixed, 1000), count_of_substrings(vowels, 0)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 5 + next_random() % 26
        word = word_of(n, 3)
        k = next_random() % (n - 4)
        count = count_of_substrings(word, k)
        total += count
        check = (check * 31 + count + 1) % 1000000007
    print(f"2000 random words: count sum {total}, checksum {check}")


main()
