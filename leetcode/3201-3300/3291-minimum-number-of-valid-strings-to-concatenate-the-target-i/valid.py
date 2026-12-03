# LeetCode #3291 -- Python mirror of valid.kara: the words in a trie,
# walked along the target from every position the fewest pieces reach;
# every node the walk passes ends a piece.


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


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [
        (["abc", "aaaaa", "bcdef"], "aabcdabc"),
        (["abababab", "ab"], "ababaababa"),
        (["abcdef"], "xyz"),
        (["xyz", "pq"], "xyz"),
        (["ab", "ba"], "aaaa"),
    ]
    print(show([min_valid_strings(words, target) for words, target in examples]))
    seed = 3291
    big = []
    for letters in [2, 3]:
        words = [text_of(1000, letters) for _ in range(20)]
        target = text_of(5000, letters)
        big.append(min_valid_strings(words, target))
    big.append(min_valid_strings(["a" * 1000], "a" * 5000))
    print(show(big))
    total = 0
    check = 0
    for _ in range(2000):
        letters = 2 + next_random() % 2
        count = 1 + next_random() % 4
        words = []
        for _ in range(count):
            length = 1 + next_random() % 6
            words.append(text_of(length, letters))
        length = 1 + next_random() % 12
        target = text_of(length, letters)
        pieces = min_valid_strings(words, target)
        total += pieces
        check = (check * 31 + pieces + 1) % 1000000007
    print(f"2000 random cases: piece sum {total}, checksum {check}")


main()
