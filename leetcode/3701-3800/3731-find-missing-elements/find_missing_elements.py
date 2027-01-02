# LeetCode #3731: Find Missing
# Elements -- the star arm mirrored in
# Python. Sort a copy and enumerate
# each gap between adjacent values.
# The output is byte-identical to the
# Kara arms.


def find_missing_elements(nums):
    a = sorted(nums)
    ans = []
    for i in range(len(a) - 1):
        for x in range(a[i] + 1, a[i + 1]):
            ans.append(x)
    return ans


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


def fold_answer(check, ans):
    check = fold(check, len(ans))
    for x in ans:
        check = fold(check, x)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_nums(n, rng):
    nums = []
    v = 1 + rng.next() % 5
    for i in range(n):
        if i > 0:
            v += 1 + rng.next() % 3
        nums.append(v)
    for i in range(n - 1, 0, -1):
        j = rng.next() % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
    return nums


def show(ans):
    return "[" + ", ".join(
        str(x) for x in ans) + "]"


def main():
    cases = [[1, 4, 2, 5], [7, 8, 6, 9], [5, 1], [1, 2], [2, 1], [1, 3], [10, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [2, 4, 6, 8], [8, 6, 4, 2], [1, 2, 4, 7, 11], [3, 1, 10, 9], [50], [], [1, 1, 4], [-3, 2, -1], [0, 5], [6, 10, 7], [1, 6, 2, 3]]
    print(" ".join(
        show(find_missing_elements(nums))
        for nums in cases))
    rng = Lcg(3731)
    big = 0
    for _ in range(200):
        big = fold_answer(big,
            find_missing_elements(
                gen_nums(60, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3731)
    check = 0
    for _ in range(1000):
        n = 2 + rng.next() % 11
        check = fold_answer(check,
            find_missing_elements(
                gen_nums(n, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
