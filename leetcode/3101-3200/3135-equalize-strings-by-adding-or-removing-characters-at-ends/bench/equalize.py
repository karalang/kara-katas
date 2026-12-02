# LeetCode #3135 -- the ★ arm's mirror: the fewest operations keep the
# longest common substring L and remove or add the rest, n + m - 2 L; L
# from the run DP with one row walked right to left.


def min_operations(initial, target):
    a = initial.encode()
    b = target.encode()
    n, m = len(a), len(b)
    run = [0] * (m + 1)
    longest = 0
    for i in range(1, n + 1):
        for j in range(m, 0, -1):
            run[j] = run[j - 1] + 1 if a[i - 1] == b[j - 1] else 0
            longest = max(longest, run[j])
    return n + m - 2 * longest


seed = 3135


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def word(n, letters):
    return "".join(chr(97 + next_random() % letters) for _ in range(n))


def main():
    pairs = []
    for p in range(10):
        letters = 2 + 2 * p
        initial = word(1000, letters)
        target = word(1000, letters)
        pairs.append((initial, target))
    check = 0
    for _ in range(5):
        for initial, target in pairs:
            check = (check * 31 + min_operations(initial, target)) % 1000000007
    print(f"10 pairs of 1000 letters, 5 rounds: checksum {check}")


main()
