# LeetCode #3676: Count Bowl Subarrays -- the
# star arm mirrored in Python. A decreasing
# stack counts each element that has a greater
# element on both sides: when x arrives, every
# smaller stack top it pops has met its nearest
# greater element on the right, and counts
# exactly when the stack is still non-empty
# after the pop. The output is byte-identical
# to the Kara arms.
#


MOD = 1000000007


def bowl_subarrays(nums):
    stack = []
    ans = 0
    for x in nums:
        while stack and stack[-1] < x:
            stack.pop()
            if stack:
                ans += 1
        stack.append(x)
    return ans


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 3 + t % 10
    return [1 + (37 * i + 11 * t) % 97
            for i in range(n)]


def random_case(rng):
    n = 3 + rng.next() % 10
    nums = list(range(1, n + 1))
    for i in range(n - 1, 0, -1):
        j = rng.next() % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
    return nums


def main():
    cases = [
        [2, 5, 3, 1, 4],
        [5, 1, 2, 3, 4],
        [1000000000, 999999999, 999999998],
        [],
        [7],
        [7, 1],
        [3, 1, 2],
        [1, 3, 2],
        [2, 3, 1],
        [1, 2, 3],
        [3, 2, 1],
        [9, 2, 5, 1, 7],
        [4, 1, 3, 2, 5],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        [3, 1, 4, 2, 5],
        [10, 1, 9, 2, 8, 3, 7],
        [1000000000, 1, 999999999],
    ]
    print(" ".join(str(bowl_subarrays(nums))
                   for nums in cases))
    big = 0
    for t in range(200):
        big = fold(big, bowl_subarrays(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3676)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     bowl_subarrays(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
