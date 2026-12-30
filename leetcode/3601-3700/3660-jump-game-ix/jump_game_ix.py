#!/usr/bin/env python3
# LeetCode #3660: Jump Game IX --
# Python mirror of the star arm. With
# pre[i] the maximum of nums[0..=i] and
# suf the minimum strictly right of i,
# scanning right to left: if pre[i] >
# suf then ans[i] = ans[i + 1] (reach
# the prefix maximum, jump right down
# to the suffix minimum, and from there
# whatever i + 1 reaches), otherwise
# ans[i] = pre[i]. The last index
# answers the global maximum. An empty
# array answers an empty list. The
# output is byte-identical to the Kara
# arms.


def jump_game_ix(nums):
    n = len(nums)
    if n == 0:
        return []
    pre = []
    best = nums[0]
    for x in nums:
        if x > best:
            best = x
        pre.append(best)
    ans = [0] * n
    ans[n - 1] = pre[n - 1]
    suf = nums[n - 1]
    for i in range(n - 2, -1, -1):
        ans[i] = ans[i + 1] if pre[i] > suf \
            else pre[i]
        if nums[i] < suf:
            suf = nums[i]
    return ans


def fold_ans(check, ans):
    for v in ans:
        check = (check * 131 + v) % 1000000007
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    return [1 + (i * 5 + t * 3 + i * t) % 9
            for i in range(10)]


def random_case(rng):
    n = 1 + rng.next() % 11
    return [1 + rng.next() % 6
            for _ in range(n)]


def main():
    cases = [
        [2, 1, 3],
        [2, 3, 1],
        [1],
        [5, 5],
        [1, 2, 3],
        [3, 2, 1],
        [1, 3, 2],
        [3, 1, 2],
        [2, 2, 1],
        [1, 2, 2],
        [11, 18, 11],
        [30, 21, 5, 35, 24],
        [4, 1, 3, 2],
        [2, 1, 4, 3],
        [3, 4, 1, 2],
        [1, 4, 3, 2],
        [5, 4, 6, 1, 2],
        [2, 5, 1, 4, 3],
        [6, 1, 2, 3],
        [1, 2, 1, 2],
        [1000000000, 1, 999999999],
        [1, 1000000000],
        [7, 7, 7],
        [9, 8, 10, 7],
        [8, 9, 7, 10],
    ]
    print("; ".join(
        ",".join(str(v) for v in jump_game_ix(nums))
        for nums in cases))
    big = 0
    for t in range(200):
        big = fold_ans(big,
                       jump_game_ix(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3660)
    check = 0
    for _ in range(1000):
        check = fold_ans(
            check, jump_game_ix(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
