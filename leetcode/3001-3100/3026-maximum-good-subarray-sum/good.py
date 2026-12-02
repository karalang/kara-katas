# LeetCode #3026: Maximum Good Subarray Sum -- the Python mirror of
# good.kara: prefix sums, and a dict from each value to the least prefix
# sum met just before it.


def maximum_subarray_sum(nums, k):
    least = {}
    prefix = 0
    best = None
    for x in nums:
        before = prefix
        if x not in least or least[x] > before:
            least[x] = before
        prefix += x
        for start in (x - k, x + k):
            if start in least:
                s = prefix - least[start]
                best = s if best is None else max(best, s)
    return 0 if best is None else best


def main():
    first = maximum_subarray_sum([1, 2, 3, 4, 5, 6], 1)
    second = maximum_subarray_sum([-1, 3, 2, 4, 5], 3)
    third = maximum_subarray_sum([-1, -2, -3, -4], 2)
    print(f"{first} {second} {third}")
    wide = [((i * 7919) % 2001 - 1000) * 1000000 for i in range(100000)]
    seed = 3026

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    mixed = [(nr() % 2001 - 1000) * 999999 for _ in range(100000)]
    print(f"{maximum_subarray_sum(wide, 1000000000)} {maximum_subarray_sum(mixed, 999999)}")
    total = 0
    check = 0
    for _ in range(20000):
        reach = [3, 20, 500000000][nr() % 3]
        n = 1 + nr() % 30
        nums = []
        for _ in range(n):
            hi = nr()
            lo = nr()
            nums.append((hi << 15 | lo) % (2 * reach + 1) - reach)
        a = nr() % n
        b = nr() % n
        gap = abs(nums[a] - nums[b])
        k = 1 if gap == 0 else gap
        best = maximum_subarray_sum(nums, k)
        total += best
        check = ((check * 31 + best) % 1000000007 + 1000000007) % 1000000007
    print(f"20000 random arrays: sum of answers {total}, checksum {check}")


main()
