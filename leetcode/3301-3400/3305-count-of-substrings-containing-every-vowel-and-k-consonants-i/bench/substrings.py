# LeetCode #3305 -- the bench, in Python, the same as substrings.kara: every start,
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


def main():
    # 4000 words of 250 letters, the constraints' most, over the
    # vowels and two consonants, each with k from 0 to 19, all drawn
    # before any is answered
    global seed
    seed = 3305
    letters = "aeioubc"
    cases = []
    for _ in range(4000):
        word = "".join(letters[next_random() % 7] for _ in range(250))
        cases.append((word, next_random() % 20))
    total = 0
    check = 0
    for word, k in cases:
        count = count_of_substrings(word, k)
        total += count
        check = (check * 31 + count + 1) % 1000000007
    print(f"4000 words of 250 letters: count sum {total}, checksum {check}")


main()
