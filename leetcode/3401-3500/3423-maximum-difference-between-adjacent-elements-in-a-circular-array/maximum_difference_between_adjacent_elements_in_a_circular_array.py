#!/usr/bin/env python3
# LeetCode #3423: Maximum Difference Between
# Adjacent Elements in a Circular Array -- Python
# mirror of the star arm: adjacent pairs from zip over
# the array and its own tail (the windows pairs), the
# largest absolute difference among them, and the
# last-first wrap pair folded in with a final max.
# Empty and single-element arrays answer 0.


def max_adjacent_distance(nums):
    if len(nums) < 2:
        return 0
    inner = max(abs(b - a) for a, b in zip(nums, nums[1:]))
    return max(inner, abs(nums[0] - nums[-1]))


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        max_adjacent_distance([1, 2, 4]),
        max_adjacent_distance([-5, -10, -5]),
        max_adjacent_distance([]),
        max_adjacent_distance([7]),
        max_adjacent_distance([5, 5]),
        max_adjacent_distance([1, 10]),
        max_adjacent_distance([1, 2, 3, 4]),
        max_adjacent_distance([4, 3, 2, 1]),
        max_adjacent_distance([100, -100]),
        max_adjacent_distance([-100, 100, 0]),
        max_adjacent_distance([3, 1, 4, 1, 5]),
        max_adjacent_distance([2, 9, 4, 7]),
        max_adjacent_distance([-100, -99, 100]),
        max_adjacent_distance([0, 0, 0, 0]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case, beyond both constraints: 10000
    # values ((i * i) % 2001) - 1000.
    big = [(i * i) % 2001 - 1000 for i in range(10000)]
    print(f"big case: {max_adjacent_distance(big)}")
    # 2000 random cases: n in 2..100, values in
    # -100..100, the constraint box exactly.
    seed = 3423
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 99
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r % 201 - 100)
        check = fold_check(check, max_adjacent_distance(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
