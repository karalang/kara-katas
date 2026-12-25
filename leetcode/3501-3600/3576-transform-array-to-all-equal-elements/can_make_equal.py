#!/usr/bin/env python3
# LeetCode #3576: Transform Array to All
# Equal Elements -- Python mirror of the
# star arm: for each target, 1 then -1, scan
# left to right carrying whether the forced
# flip at the previous position also flipped
# the current element; a position whose
# current value is not the target forces a
# flip of its pair, and the target succeeds
# when the last element ends equal to it
# within the budget k. The output is byte-
# identical to the Kara arms.


def can_make_equal(nums, k):
    n = len(nums)
    if n <= 1:
        return True
    for target in (1, -1):
        carry = False
        ops = 0
        for i in range(n - 1):
            eff = -nums[i] if carry else nums[i]
            if eff != target:
                ops += 1
                carry = True
            else:
                carry = False
        last = -nums[n - 1] if carry else nums[n - 1]
        if last == target and ops <= k:
            return True
    return False


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 8
    k = 1 + rng.next() % n
    nums = [1 - 2 * (rng.next() % 2) for _ in range(n)]
    return nums, k


def main():
    cases = [
        ([1, -1, 1, -1, 1], 3),
        ([-1, -1, -1, 1, 1, 1], 5),
        ([1], 1),
        ([-1], 1),
        ([1, 1], 1),
        ([1, -1], 1),
        ([-1, 1], 2),
        ([1, -1, 1], 1),
        ([1, -1, 1], 2),
        ([1, 1, -1], 1),
        ([-1, -1, 1], 1),
        ([1, -1, -1, 1], 1),
        ([-1, 1, 1, 1], 4),
        ([1, -1, 1, -1, 1, -1], 6),
    ]
    shown = [can_make_equal(nums, k) for nums, k in cases]
    print(" ".join("true" if x else "false" for x in shown))
    big = 0
    for mask in range(128):
        nums = [1 if (mask >> i) & 1 == 1 else -1
               for i in range(7)]
        k = 1 + mask % 7
        big = fold_check(big, 1 if can_make_equal(nums, k) else 0)
    print(f"big case: checksum {big}")
    rng = Lcg(3576)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold_check(check,
                           1 if can_make_equal(nums, k) else 0)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
