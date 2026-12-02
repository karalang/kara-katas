# LeetCode #2947: Count Beautiful Substrings I -- mirror of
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


def random_text(n, kinds):
    return "".join("abecidofug"[next_random() % kinds] for _ in range(n))


def main():
    print(f"{beautiful_substrings('baeyh', 2)} {beautiful_substrings('abba', 1)} {beautiful_substrings('bcdf', 1)}")
    long = random_text(1000, 10)
    print(f"{beautiful_substrings(long, 1)} {beautiful_substrings(long, 1000)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 200
        kinds = 2 + next_random() % 9
        text = random_text(n, kinds)
        k = 1 + next_random() % [1, 10, 1000][next_random() % 3]
        found = beautiful_substrings(text, k)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"2000 random cases: {total} beautiful, checksum {check}")


main()
