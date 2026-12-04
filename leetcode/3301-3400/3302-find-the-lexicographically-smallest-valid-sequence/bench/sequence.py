# LeetCode #3302 -- the bench, in Python, the same as sequence.kara:
# reach[i] is the first index of word2 whose tail word1[i:] holds as a
# subsequence; walking word1, a matching letter is taken, and a
# different one is taken as the one change while the change is unused
# and the rest of word2 fits in what follows.


def valid_sequence(word1, word2):
    a = word1.encode()
    b = word2.encode()
    n = len(a)
    m = len(b)
    reach = [m] * (n + 1)
    j = m
    for i in range(n - 1, -1, -1):
        if j > 0 and a[i] == b[j - 1]:
            j -= 1
        reach[i] = j
    picked = []
    changed = False
    j = 0
    for i in range(n):
        if j == m:
            break
        if a[i] == b[j]:
            picked.append(i)
            j += 1
        elif not changed and reach[i + 1] <= j + 1:
            picked.append(i)
            changed = True
            j += 1
    return picked if j == m else []



seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def text_of(length, letters):
    return "".join(chr(97 + next_random() % letters) for _ in range(length))


def main():
    # 30 cases of a word1 of 300000 letters, the constraints' most,
    # over three letters, and a word2 of 100000 drawn the same way, all
    # drawn before any is answered
    global seed
    seed = 3302
    cases = []
    for _ in range(30):
        word1 = text_of(300000, 3)
        word2 = text_of(100000, 3)
        cases.append((word1, word2))
    total = 0
    check = 0
    for word1, word2 in cases:
        picked = valid_sequence(word1, word2)
        total += len(picked)
        for i in picked:
            check = (check * 31 + i + 1) % 1000000007
    print(f"30 cases of 300000 and 100000 letters: length sum {total}, checksum {check}")


main()
