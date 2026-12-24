#!/usr/bin/env python3
# LeetCode #3471: Find the Largest Almost Missing
# Integer -- Python mirror of the star arm: k = 1 is
# the largest value occurring once, k = n is the
# maximum, and for 1 < k < n only a unique endpoint
# can appear in exactly one size-k subarray.


def largest_integer(nums, k):
    n = len(nums)
    if k == 1:
        counts = {}
        for x in nums:
            counts[x] = counts.get(x, 0) + 1
        ans = -1
        for x, c in counts.items():
            if c == 1:
                ans = max(ans, x)
        return ans
    if k == n:
        return max(nums) if nums else -1
    def endpoint(i):
        return nums[i] if nums.count(nums[i]) == 1 else -1
    return max(endpoint(0), endpoint(n - 1))


def fold_check(check, got):
    # got + 1 folds -1 (none) and 0 (a real answer) apart.
    return (check * 131 + got + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        largest_integer([3, 9, 2, 1, 7], 3),
        largest_integer([3, 9, 7, 2, 1, 7], 4),
        largest_integer([0, 0], 1),
        largest_integer([0], 1),
        largest_integer([50], 1),
        largest_integer([0, 0], 2),
        largest_integer([9, 9, 3], 3),
        largest_integer([7, 7, 7, 7], 2),
        largest_integer([1, 2, 3, 4], 2),
        largest_integer([4, 3, 2, 1], 2),
        largest_integer([6, 1, 6, 2], 2),
        largest_integer([2, 1, 6, 6], 2),
        largest_integer([5, 1, 5], 2),
        largest_integer([5, 1, 4], 1),
        largest_integer([5, 5, 4, 4, 3], 1),
        largest_integer([0, 1, 0], 1),
        largest_integer([50, 0, 50], 1),
        largest_integer([50, 0, 49], 3),
        largest_integer([3, 3, 3], 1),
        largest_integer([3, 3, 3], 3),
        largest_integer([10, 20, 30, 40, 50], 4),
        largest_integer([50, 20, 30, 40, 10], 4),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 50 (the constraint maximum),
    # nums[i] = (i * 2654435761) % 51, k = 25.
    nums = [(i * 2654435761) % 51 for i in range(50)]
    print(f"big case: {largest_integer(nums, 25)}")
    # 2000 random cases from the LCG, within the
    # constraints: n in 1..50, k in 1..n, values in
    # 0..50, drawn in that order.
    seed = 3471
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 50
        seed, r = next_random(seed)
        k = 1 + r % n
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 51)
        check = fold_check(check, largest_integer(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
