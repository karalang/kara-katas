# LeetCode #3297 -- the bench, in Python, the same as rearranged.kara:
# for each start the window grows until it holds every letter of word2
# as often; every longer end works too, and the end never moves back.


def valid_substring_count(word1, word2):
    need = [0] * 26
    for c in word2.encode():
        need[c - 97] += 1
    missing = len(word2)
    text = word1.encode()
    n = len(text)
    count = 0
    end = 0
    for start in range(n):
        while end < n and missing > 0:
            c = text[end] - 97
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            end += 1
        if missing > 0:
            break
        count += n - end + 1
        c = text[start] - 97
        need[c] += 1
        if need[c] > 0:
            missing += 1
    return count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def text_of(length):
    return "".join(chr(97 + next_random() % 5) for _ in range(length))


def main():
    # 90 cases of a word of 100000 letters, the constraints' most,
    # and a word2 of 1 to 20, both over five letters, all drawn before
    # any is answered
    global seed
    seed = 3297
    cases = []
    for _ in range(90):
        word1 = text_of(100000)
        length = 1 + next_random() % 20
        word2 = text_of(length)
        cases.append((word1, word2))
    total = 0
    check = 0
    for word1, word2 in cases:
        count = valid_substring_count(word1, word2)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"90 cases of 100000 letters: substring sum {total}, checksum {check}")


main()
