# LeetCode #3016 -- the ★ arm's mirror: each letter's count, sorted
# largest first, the i-th costing i // 8 + 1 pushes a time.


def minimum_pushes(word):
    counts = [0] * 26
    for b in word.encode():
        counts[b - ord("a")] += 1
    counts.sort(reverse=True)
    return sum((i // 8 + 1) * c for i, c in enumerate(counts))


def main():
    first = minimum_pushes("abcde")
    second = minimum_pushes("xyzxyzxyzxyz")
    third = minimum_pushes("aabbccddeeffgghhiiiiii")
    print(f"{first} {second} {third}")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    same = "a" * 100000
    cycle = "".join(alphabet[i % 26] for i in range(100000))
    print(f"{minimum_pushes(same)} {minimum_pushes(cycle)}")
    seed = 3016

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + nr() % 200
        span = [2, 5, 26][nr() % 3]
        letters = []
        for _ in range(n):
            a = nr() % span
            b = nr() % span
            letters.append(alphabet[min(a, b)])
        pushes = minimum_pushes("".join(letters))
        total += pushes
        check = (check * 31 + pushes) % 1000000007
    print(f"20000 random words: {total} pushes, checksum {check}")


main()
