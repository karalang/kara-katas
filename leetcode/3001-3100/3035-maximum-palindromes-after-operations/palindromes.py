# LeetCode #3035: Maximum Palindromes After Operations -- the Python
# mirror of palindromes.kara: the pairs among all the letters counted
# once, then the words taken shortest first, each needing half its
# length in pairs, while the pairs last.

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
    first = max_palindromes_after_operations(["abbb", "ba", "aa"])
    second = max_palindromes_after_operations(["abc", "ab"])
    third = max_palindromes_after_operations(["cd", "ef", "a"])
    print(f"{first} {second} {third}")
    same = ["a" * 100 for _ in range(1000)]
    mixed = []
    for i in range(1000):
        mixed.append("".join(ALPHABET[(i + j * j) % 26] for j in range(2 + 2 * (i % 50))))
    print(f"{max_palindromes_after_operations(same)} {max_palindromes_after_operations(mixed)}")
    seed = 3035

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = check = 0
    for _ in range(20000):
        letters = [2, 5, 26][nr() % 3]
        longest = [3, 10, 30][nr() % 3]
        n = 1 + nr() % 30
        words = []
        for _ in range(n):
            length = 1 + nr() % longest
            words.append("".join(ALPHABET[nr() % letters] for _ in range(length)))
        count = max_palindromes_after_operations(words)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random lists: {total} palindromes, checksum {check}")


main()
