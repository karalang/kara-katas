# LeetCode #3306 -- the bench, in Python, the same as substrings.kara:
# exactly k consonants as at least k minus at least k + 1, each a
# sliding window whose left edge moves on while it holds every vowel and
# enough consonants, the edge then being the count for that right end.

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


def main():
    # 30 words of 200000 letters, the constraints' most, over the
    # vowels and two consonants, each with k from 0 to 99, all drawn
    # before any is answered
    global seed
    seed = 3306
    letters = "aeioubc"
    cases = []
    for _ in range(30):
        word = "".join(letters[next_random() % 7] for _ in range(200000))
        cases.append((word, next_random() % 100))
    total = 0
    check = 0
    for word, k in cases:
        count = count_of_substrings(word, k)
        total += count
        check = (check * 31 + count + 1) % 1000000007
    print(f"30 words of 200000 letters: count sum {total}, checksum {check}")


main()
