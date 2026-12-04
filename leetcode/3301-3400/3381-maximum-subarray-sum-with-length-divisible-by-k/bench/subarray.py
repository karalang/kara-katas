# LeetCode #3381 -- the bench in Python, the ★ arm: a subarray is the
# difference of two prefix sums, and its length divides by k exactly when
# the two prefixes leave the same remainder by k; walking the prefix sums,
# each takes away the least prefix sum seen before at its remainder.


def max_subarray_sum(nums, k):
    least = [None] * k
    least[0] = 0
    prefix = 0
    best = None
    for i, x in enumerate(nums):
        prefix += x
        r = (i + 1) % k
        if least[r] is not None:
            best = prefix - least[r] if best is None else max(best, prefix - least[r])
        least[r] = prefix if least[r] is None else min(least[r], prefix)
    return best


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def value(seed, top):
    # a value from -top to top, three draws since a draw is less than 32768
    a = next_random(seed)
    b = next_random(seed)
    c = next_random(seed)
    return ((a * 32768 + b) * 32768 + c) % (2 * top + 1) - top


def main():
    # 2 * 10^5 values from -10^9 to 10^9, the constraints' most, drawn
    # once; then 130 rounds, the r-th setting one value anew and answering
    # with k = 1 + 7919 r % 1000
    seed = [3381]
    n = 200000
    nums = [value(seed, 1000000000) for _ in range(n)]
    total = 0
    check = 0
    for r in range(130):
        nums[r * 104729 % n] = value(seed, 1000000000)
        got = max_subarray_sum(nums, 1 + 7919 * r % 1000)
        total += got
        check = (check * 31 + got % 1000000007 + 1000000007) % 1000000007
    print(f"130 rounds over 200000 values: sum {total}, checksum {check}")


main()
