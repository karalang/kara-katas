# LeetCode #3364 -- the ★ arm in Python: prefix sums, so every subarray's
# sum is one difference; each start tried with each length from l to r
# that fits, and the least sum above 0 kept.


def minimum_sum_subarray(nums, l, r):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    best = -1
    for i in range(n):
        for length in range(l, r + 1):
            if i + length > n:
                break
            s = prefix[i + length] - prefix[i]
            if s > 0 and (best == -1 or s < best):
                best = s
    return best


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_values(seed, n, top):
    return [next_random(seed) % (2 * top + 1) - top for _ in range(n)]


def main():
    # LeetCode's three examples and three more: one value, all below 0,
    # and a 1 found only as two values together
    examples = [
        ([3, -2, 1, 4], 2, 3),
        ([-2, 2, -3, 1], 2, 3),
        ([1, 2, 3, 4], 2, 4),
        ([5], 1, 1),
        ([-1, -2, -3], 1, 3),
        ([2, -1, 3, -2], 2, 2),
    ]
    print(f"[{', '.join(str(minimum_sum_subarray(*e)) for e in examples)}]")
    # 100 values, the constraints' most: every value 1000 with l = r =
    # 100; random values from -1000 to 1000 with l = 1, r = 100; and
    # random values with l = 40, r = 60
    seed = [3364]
    n = 100
    rand = random_values(seed, n, 1000)
    big = [
        minimum_sum_subarray([1000] * n, n, n),
        minimum_sum_subarray(rand, 1, n),
        minimum_sum_subarray(random_values(seed, n, 1000), 40, 60),
    ]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random arrays of 1 to 30 values from -top to top, a top of 0
    # to 20, with l and r drawn from 1 to the length
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = next_random(seed) % 21
        nums = random_values(seed, n, top)
        a = 1 + next_random(seed) % n
        b = 1 + next_random(seed) % n
        got = minimum_sum_subarray(nums, min(a, b), max(a, b))
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
