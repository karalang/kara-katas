# LeetCode #3305 -- Python mirror of substrings.kara: every start,
# extended one letter at a time, with a count per vowel and of
# consonants; a substring counted when all five vowels are in and the
# consonants are exactly k, and the start given up once they pass k.

VOWELS = "aeiou"


def count_of_substrings(word, k):
    n = len(word)
    count = 0
    for start in range(n):
        seen = [0, 0, 0, 0, 0]
        kinds = 0
        consonants = 0
        for end in range(start, n):
            v = VOWELS.find(word[end])
            if v < 0:
                consonants += 1
                if consonants > k:
                    break
            else:
                if seen[v] == 0:
                    kinds += 1
                seen[v] += 1
            if kinds == 5 and consonants == k:
                count += 1
    return count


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
    seed = 3305
    mixed = word_of(250, 2)
    sparse = "".join("aeiou"[i // 62] if i % 62 == 0 else "b" for i in range(250))
    print(show([count_of_substrings(mixed, 0), count_of_substrings(mixed, 3), count_of_substrings(mixed, 40), count_of_substrings(sparse, 244), count_of_substrings(sparse, 245)]))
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
