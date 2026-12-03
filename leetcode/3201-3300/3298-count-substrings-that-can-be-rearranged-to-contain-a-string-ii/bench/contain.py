# LeetCode #3298 -- the bench, in Python, the same as contain.kara:
# counted by the end of the window; `short` counts the letters whose
# copies the window still lacks, and once none is short the start is
# pushed right until one is.


def valid_substring_count(word1, word2):
    lack = [0] * 26
    for c in word2.encode():
        lack[c - 97] += 1
    short = sum(1 for l in lack if l > 0)
    text = word1.encode()
    start = 0
    count = 0
    for c in text:
        c -= 97
        lack[c] -= 1
        if lack[c] == 0:
            short -= 1
        while short == 0:
            first = text[start] - 97
            lack[first] += 1
            if lack[first] > 0:
                short += 1
            start += 1
        count += start
    return count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def text_of(length):
    return "".join(chr(97 + next_random() % 5) for _ in range(length))


def main():
    # 10 cases of a word of 1000000 letters, the constraints' most,
    # and a word2 of 1 to 20, both over five letters, all drawn before
    # any is answered
    global seed
    seed = 3298
    cases = []
    for _ in range(10):
        word1 = text_of(1000000)
        length = 1 + next_random() % 20
        word2 = text_of(length)
        cases.append((word1, word2))
    total = 0
    check = 0
    for word1, word2 in cases:
        count = valid_substring_count(word1, word2)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"10 cases of 1000000 letters: substring sum {total}, checksum {check}")


main()
