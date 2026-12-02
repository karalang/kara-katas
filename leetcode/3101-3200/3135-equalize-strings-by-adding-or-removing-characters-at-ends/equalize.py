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
    print(f"{min_operations('abcde', 'cdef')} {min_operations('axxy', 'yabx')}")
    a2 = word(1000, 2)
    b2 = word(1000, 2)
    a26 = word(1000, 26)
    b26 = word(1000, 26)
    print(f"{min_operations(a2, b2)} {min_operations(a26, b26)}")
    total = 0
    check = 0
    for _ in range(2000):
        letters = 1 + next_random() % 3
        initial = word(1 + next_random() % 20, letters)
        target = word(1 + next_random() % 20, letters)
        ops = min_operations(initial, target)
        total += ops
        check = (check * 31 + ops) % 1000000007
    print(f"2000 random pairs: operations sum {total}, checksum {check}")


main()
