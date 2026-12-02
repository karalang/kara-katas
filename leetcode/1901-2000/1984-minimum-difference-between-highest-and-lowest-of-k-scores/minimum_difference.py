# LeetCode #1984: Minimum Difference Between Highest and Lowest of K Scores -- the ★ arm in Python


def minimum_difference(nums, k):
    # the scores sorted; the k closest scores are then some run of k in a
    # row, and the run's spread is its last less its first, so the least
    # over every start
    s = sorted(nums)
    best = 1 << 63
    for i in range(len(s) - k + 1):
        best = min(best, s[i + k - 1] - s[i])
    return best


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_scores(n, top):
    out = []
    for _ in range(n):
        a = next_random()
        b = next_random()
        out.append((a * 32768 + b) % (top + 1))
    return out


def main():
    global seed
    print(f"{minimum_difference([90], 1)} {minimum_difference([9, 4, 1, 7], 2)}")
    edges = [
        minimum_difference([5, 1, 9, 3], 4),
        minimum_difference([5, 1, 9, 3], 1),
        minimum_difference([7, 7, 7, 7, 7], 3),
        minimum_difference([0, 100000], 2),
        minimum_difference([1, 10, 20, 99, 100], 2),
    ]
    print(" ".join(str(e) for e in edges))
    seed = 1984
    big = random_scores(1000, 100000)
    even = [i * 100 for i in range(1000)]
    most = [minimum_difference(big, 2), minimum_difference(big, 500), minimum_difference(big, 1000), minimum_difference(even, 1000)]
    print(f"the most: {' '.join(str(e) for e in most)}")
    zero = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        nums = random_scores(n, 20)
        k = 1 + next_random() % n
        got = minimum_difference(nums, k)
        if got == 0:
            zero += 1
        check = (check * 31 + got + 1) % 1000000007
    print(f"3000 random cases: {zero} with no spread, checksum {check}")


main()
