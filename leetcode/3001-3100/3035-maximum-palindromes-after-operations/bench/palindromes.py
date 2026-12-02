# LeetCode #3035: Maximum Palindromes After Operations -- the bench twin
# of palindromes.kara: the pairs among all the letters counted once,
# then the words taken shortest first, each needing half its length in
# pairs, while the pairs last.

ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def max_palindromes_after_operations(words):
    counts = [0] * 26
    for w in words:
        for b in w.encode():
            counts[b - ord("a")] += 1
    pairs = 0
    for c in counts:
        pairs += c // 2
    lengths = sorted(len(w) for w in words)
    answer = 0
    for length in lengths:
        if pairs < length // 2:
            break
        pairs -= length // 2
        answer += 1
    return answer


def main():
    count, size, rounds = 1000, 100, 50
    seed = 3035

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        letters = [2, 26][nr() % 2]
        words = []
        for _ in range(size):
            length = 1 + nr() % 100
            words.append("".join(ALPHABET[nr() % letters] for _ in range(length)))
        cases.append(words)
    check = 0
    for rnd in range(rounds):
        for words in cases:
            check = (check * 31 + max_palindromes_after_operations(words) + rnd) % 1000000007
    print(f"{count} lists of {size} words, {rounds} rounds: checksum {check}")


main()
