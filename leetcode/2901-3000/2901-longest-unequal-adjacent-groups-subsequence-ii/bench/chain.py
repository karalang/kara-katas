# LeetCode #2901: Longest Unequal Adjacent Groups Subsequence II -- the
# bench's Python mirror (see chain.kara).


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


def main():
    seed = 2901

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 10, 10, 1000
    letters = "abcd"
    cases = []
    for _ in range(count):
        seen = [False] * 3125
        words = []
        while len(words) < n:
            size = 4 + next_random() % 2
            word = ""
            code = 0
            for _ in range(size):
                k = next_random() % 4
                word += letters[k]
                code = code * 5 + k + 1
            if not seen[code]:
                seen[code] = True
                words.append(word)
        groups = [next_random() % 4 + 1 for _ in range(n)]
        cases.append((words, groups))
    total = 0
    check = 0
    for r in range(rounds):
        for words, groups in cases:
            chosen = get_words_in_longest_subsequence(words, groups)
            total += len(chosen)
            check = (check * 31 + len(chosen) + r) % 1000000007
            for word in chosen:
                check = (check * 31 + ord(word[-1])) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: {total} words chosen, checksum {check}")


main()
