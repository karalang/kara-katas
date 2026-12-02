# LeetCode #2947: Count Beautiful Substrings I -- bench mirror of
# beautiful.kara (★): every start, the substring grown one letter at a
# time with its vowels and consonants counted as it goes.


def beautiful_substrings(s, k):
    n = len(s)
    count = 0
    for start in range(n):
        vowels = 0
        consonants = 0
        for end in range(start, n):
            if s[end] in "aeiou":
                vowels += 1
            else:
                consonants += 1
            if vowels == consonants and vowels * consonants % k == 0:
                count += 1
    return count


seed = 2947


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 120
    rounds = 3
    cases = []
    for _ in range(count):
        text = "".join("abecidofug"[next_random() % 10] for _ in range(1000))
        k = 1 + next_random() % 100
        cases.append((text, k))
    check = 0
    for rnd in range(rounds):
        for text, k in cases:
            check = (check * 31 + beautiful_substrings(text, k) + rnd) % 1000000007
    print(f"{count} strings of 1000 letters, {rounds} rounds: checksum {check}")


main()
