# LeetCode #3302 -- Python mirror of sequence.kara: reach[i] is the first
# index of word2 whose tail word1[i:] holds as a subsequence; walking
# word1, a matching letter is taken, and a different one is taken as the
# one change while the change is unused and the rest of word2 fits in
# what follows.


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


def fold(indices):
    check = 0
    for i in indices:
        check = (check * 31 + i + 1) % 1000000007
    return len(indices), check


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [("vbcca", "abc"), ("bacdc", "abc"), ("aaaaaa", "aaabc"), ("abc", "ab"), ("ab", "c")]
    for w1, w2 in examples:
        print(show(valid_sequence(w1, w2)))
    seed = 3302
    text = text_of(300000, 3)
    short = text_of(100000, 3)
    near = list(text)
    del near[150000]
    near[200000] = "b" if near[200000] == "a" else "a"
    near = "".join(near)
    far = text_of(299999, 3)
    for word2 in [short, near, far]:
        length, check = fold(valid_sequence(text, word2))
        print(f"length {length}, checksum {check}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random() % 9
        word1 = text_of(n, 3)
        m = 1 + next_random() % (n - 1)
        word2 = text_of(m, 3)
        length, c = fold(valid_sequence(word1, word2))
        total += length
        check = (check * 31 + c) % 1000000007
    print(f"2000 random cases: length sum {total}, checksum {check}")


main()
