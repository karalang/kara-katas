# LeetCode #2901: Longest Unequal Adjacent Groups Subsequence II -- the
# Python mirror of the ★ arm (chain.kara): the longest chain starting at
# each word, from the last word back, then the earliest words that keep
# a longest chain going.


def one_apart(a, b):
    return len(a) == len(b) and sum(1 for k in range(len(a)) if a[k] != b[k]) == 1


def get_words_in_longest_subsequence(words, groups):
    n = len(words)
    data = [w.encode() for w in words]

    def follows(i, j):
        return groups[i] != groups[j] and one_apart(data[i], data[j])

    longest = [1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if longest[j] + 1 > longest[i] and follows(i, j):
                longest[i] = longest[j] + 1
    at = 0
    for i in range(1, n):
        if longest[i] > longest[at]:
            at = i
    chosen = [words[at]]
    while longest[at] > 1:
        nxt = at + 1
        while not (longest[nxt] == longest[at] - 1 and follows(at, nxt)):
            nxt += 1
        at = nxt
        chosen.append(words[at])
    return chosen


seed = 2901
total = 0
check = 0
ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw_words(n, letters, shortest, longest):
    seen = set()
    words = []
    while len(words) < n:
        size = shortest + next_random() % (longest - shortest + 1)
        word = "".join(ALPHABET[next_random() % letters] for _ in range(size))
        if word not in seen:
            seen.add(word)
            words.append(word)
    return words


def digest(chosen):
    global total, check
    total += len(chosen)
    check = (check * 31 + len(chosen)) % 1000000007
    for word in chosen:
        for b in word.encode():
            check = (check * 31 + b) % 1000000007
        check = (check * 31 + 1) % 1000000007


def main():
    global total, check
    one = get_words_in_longest_subsequence(["bab", "dab", "cab"], [1, 2, 2])
    two = get_words_in_longest_subsequence(["a", "b", "c", "d"], [1, 2, 3, 4])
    print(f"{' '.join(one)} | {' '.join(two)}")
    letters = "abcdefghij"
    every = [letters[i // 100] + letters[i // 10 % 10] + letters[i % 10] for i in range(1000)]
    turns = get_words_in_longest_subsequence(every, [i % 7 + 1 for i in range(1000)])
    print(f"{len(turns)}: {turns[0]} {turns[len(turns) // 2]} {turns[-1]}")
    for c in range(3020):
        small = c < 3000
        if small:
            words = draw_words(next_random() % 10 + 1, 3, 1, 3)
        else:
            words = draw_words(1000, 4, 4, 5)
        kinds = 3 if small else 4
        groups = [next_random() % kinds + 1 for _ in range(len(words))]
        digest(get_words_in_longest_subsequence(words, groups))
        if c == 2999:
            print(f"3000 small cases: {total} words chosen, checksum {check}")
            total = 0
            check = 0
    print(f"20 cases of 1000: {total} words chosen, checksum {check}")


main()
