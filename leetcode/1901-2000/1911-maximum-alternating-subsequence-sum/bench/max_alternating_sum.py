# LeetCode #1911: Maximum Alternating Subsequence Sum --
# the bench in Python: the ★ arm over 1000 calls, as max_alternating_sum.kara.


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
    seed = [1911]
    lists = [[1 + next_random(seed) % 100000 for _ in range(100000)] for _ in range(20)]
    check = 0
    for i in range(1000):
        best = max_alternating_sum(lists[(check + i) % 20])
        check = (check * 31 + best) % 1000000007
    print(f"1000 calls: checksum {check}")


main()
