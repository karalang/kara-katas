# LeetCode #3381 -- the Python mirror of the ★ arm: a subarray is the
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def value(seed, top):
    # a value from -top to top, three draws since a draw is less than 32768
    a = next_random(seed)
    b = next_random(seed)
    c = next_random(seed)
    return ((a * 32768 + b) * 32768 + c) % (2 * top + 1) - top


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [([1, 2], 1), ([-1, -2, -3, -4, -5], 4), ([-5, 1, 2, -3, 4], 2), ([3, -1, 4], 1), ([-7, -3, -9], 1), ([5, -2, 8, -1], 4)]
    print(show([max_subarray_sum(nums, k) for nums, k in examples]))
    seed = [3381]
    nums = [value(seed, 1000000000) for _ in range(200000)]
    print(show([max_subarray_sum(nums, 1), max_subarray_sum(nums, 7), max_subarray_sum(nums, 100000)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = 1 + next_random(seed) % 50
        nums = [value(seed, top) for _ in range(n)]
        k = 1 + next_random(seed) % n
        got = max_subarray_sum(nums, k)
        total += got
        check = (check * 31 + got % 1000000007 + 1000000007) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
