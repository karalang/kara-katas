# LeetCode #3291 -- the bench, in Python, the same as valid.kara: the
# words in a trie, walked along the target from every position the
# fewest pieces reach; every node the walk passes ends a piece.


def min_valid_strings(words, target):
    children = [-1] * 26
    for word in words:
        node = 0
        for c in word.encode():
            letter = c - 97
            if children[node * 26 + letter] < 0:
                children[node * 26 + letter] = len(children) // 26
                children.extend([-1] * 26)
            node = children[node * 26 + letter]
    text = target.encode()
    n = len(text)
    none = n + 1
    fewest = [none] * (n + 1)
    fewest[0] = 0
    for i in range(n):
        if fewest[i] == none:
            continue
        node = 0
        j = i
        while j < n:
            node = children[node * 26 + text[j] - 97]
            if node < 0:
                break
            fewest[j + 1] = min(fewest[j + 1], fewest[i] + 1)
            j += 1
    return -1 if fewest[n] == none else fewest[n]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def text_of(length, letters):
    return "".join(chr(97 + next_random() % letters) for _ in range(length))


def main():
    global seed
    # 35 cases of 20 words of 1000 letters, 19 a run of 500 to 999 a's
    # and then a's and b's at random and one a b and then the same, and a
    # target of 5000, the constraints' most, of runs of up to 399 a's each
    # ended by a b, so that the walks run long, all drawn before any is
    # answered
    seed = 3291
    cases = []
    for _ in range(35):
        words = []
        for _ in range(19):
            run = 500 + next_random() % 500
            words.append("a" * run + text_of(1000 - run, 2))
        words.append("b" + text_of(999, 2))
        target = ""
        while len(target) < 5000:
            target += "a" * (next_random() % 400) + "b"
        cases.append((words, target[:5000]))
    total = 0
    check = 0
    for words, target in cases:
        pieces = min_valid_strings(words, target)
        total += pieces
        check = (check * 31 + pieces + 1) % 1000000007
    print(f"35 cases of 20 words and 5000 letters: piece sum {total}, checksum {check}")


main()
