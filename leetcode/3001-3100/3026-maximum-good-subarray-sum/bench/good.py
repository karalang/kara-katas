# LeetCode #3026: Maximum Good Subarray Sum -- the bench twin of
# good.kara: prefix sums, and a dict from each value to the least prefix
# sum met just before it.


def maximum_subarray_sum(nums, k):
    least = {}
    prefix = 0
    best = None
    for x in nums:
        before = prefix
        p = least.get(x)
        if p is None or p > before:
            least[x] = before
        prefix += x
        for start in (x - k, x + k):
            p = least.get(start)
            if p is not None:
                s = prefix - p
                best = s if best is None else max(best, s)
    return 0 if best is None else best


def main():
    count, n, rounds = 20, 100000, 5
    seed = 3026

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        nums = [(nr() % 20001 - 10000) * 50000 for _ in range(n)]
        a = nr() % n
        b = nr() % n
        gap = abs(nums[a] - nums[b])
        cases.append((nums, 1 if gap == 0 else gap))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = ((check * 31 + maximum_subarray_sum(nums, k) + rnd) % 1000000007 + 1000000007) % 1000000007
    print(f"{count} arrays of {n} values, {rounds} rounds: checksum {check}")


main()
