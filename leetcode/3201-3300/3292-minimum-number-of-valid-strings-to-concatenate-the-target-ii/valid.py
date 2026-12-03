# LeetCode #3292 -- Python mirror of valid.kara: an Aho-Corasick
# automaton over the words gives the longest valid string ending at each
# position of the target, and from the end the longest last piece is
# taken each time.
from collections import deque


def min_valid_strings(words, target):
    nxt = [-1] * 26
    depth = [0]
    for word in words:
        node = 0
        for c in word.encode():
            letter = c - 97
            if nxt[node * 26 + letter] < 0:
                nxt[node * 26 + letter] = len(depth)
                depth.append(depth[node] + 1)
                nxt.extend([-1] * 26)
            node = nxt[node * 26 + letter]
    link = [0] * len(depth)
    queue = deque()
    for letter in range(26):
        if nxt[letter] < 0:
            nxt[letter] = 0
        else:
            queue.append(nxt[letter])
    while queue:
        node = queue.popleft()
        for letter in range(26):
            child = nxt[node * 26 + letter]
            if child < 0:
                nxt[node * 26 + letter] = nxt[link[node] * 26 + letter]
            else:
                link[child] = nxt[link[node] * 26 + letter]
                queue.append(child)
    text = target.encode()
    n = len(text)
    ending = [0] * n
    state = 0
    for j in range(n):
        state = nxt[state * 26 + text[j] - 97]
        ending[j] = depth[state]
    pieces = 0
    at = n
    while at > 0:
        if ending[at - 1] == 0:
            return -1
        at -= ending[at - 1]
        pieces += 1
    return pieces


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
    seed = 3292
    big = []
    for letters in [2, 3]:
        words = [text_of(5000, letters) for _ in range(20)]
        target = text_of(50000, letters)
        big.append(min_valid_strings(words, target))
    big.append(min_valid_strings(["a" * 5000], "a" * 50000))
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
