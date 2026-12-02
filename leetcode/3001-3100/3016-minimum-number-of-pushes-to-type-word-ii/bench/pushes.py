# LeetCode #3016: Minimum Number of Pushes to Type Word II -- the bench
# twin of pushes.kara: each letter's count, sorted largest first, the
# i-th costing i // 8 + 1 pushes a time.


def minimum_pushes(word):
    counts = [0] * 26
    for b in word.encode():
        counts[b - 97] += 1
    counts.sort(reverse=True)
    return sum((i // 8 + 1) * c for i, c in enumerate(counts))


def main():
    count, n, rounds = 100, 100000, 3
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    seed = 3016
    words = []
    for _ in range(count):
        letters = []
        for _ in range(n):
            seed = (seed * 1103515245 + 12345) % 2147483648
            a = (seed // 65536) % 26
            seed = (seed * 1103515245 + 12345) % 2147483648
            b = (seed // 65536) % 26
            letters.append(alphabet[min(a, b)])
        words.append("".join(letters))
    check = 0
    for rnd in range(rounds):
        for word in words:
            check = (check * 31 + minimum_pushes(word) + rnd) % 1000000007
    print(f"{count} words of {n} letters, {rounds} rounds: checksum {check}")


main()
