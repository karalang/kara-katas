# LeetCode #1911: Maximum Alternating Subsequence Sum --
# the ★ arm in Python


def max_alternating_sum(nums):
    even = 0
    odd = 0
    for x in nums:
        even, odd = max(even, odd + x), max(odd, even - x)
    return even


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    print(f"{max_alternating_sum([4, 2, 5, 3])} {max_alternating_sum([5, 6, 7])} {max_alternating_sum([6, 2, 1, 2, 4, 5])}")
    edges = [[1], [5, 1], [1, 5], [3, 3, 3], [1, 2, 3, 4], [4, 3, 2, 1], [1, 100000, 1, 100000], [9, 1, 9, 1]]
    print(" ".join(str(max_alternating_sum(e)) for e in edges))
    seed = [1911]
    wild = [1 + next_random(seed) % 100000 for _ in range(100000)]
    saw = [1 if i % 2 == 0 else 100000 for i in range(100000)]
    rising = list(range(1, 100001))
    falling = list(range(100000, 0, -1))
    print(f"the most: {max_alternating_sum(wild)} {max_alternating_sum(saw)} {max_alternating_sum(rising)} {max_alternating_sum(falling)}")
    first = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 10
        nums = [1 + next_random(seed) % 8 for _ in range(n)]
        best = max_alternating_sum(nums)
        if best == max(nums):
            first += 1
        check = (check * 31 + best) % 1000000007
    print(f"3000 random cases: {first} whose best is their largest number, checksum {check}")


main()
