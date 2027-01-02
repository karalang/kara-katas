# Bench for LeetCode #3738: the star arm on 3000
# cases generated in the loop, each 1024 values in
# 0..7 from the LCG seeded 3738 (state = (state *
# 1103515245 + 12345) % 2147483648, draw = state /
# 65536; one draw per value, value = draw % 8),
# continuing across cases. Each case builds prefix
# and suffix non-decreasing runs and tries every
# index as the replaced element; generation is
# inside the timed region for every
# implementation. The sink folds each answer with
# fold(check, ans) = ((check * 131 + ans) %
# 1000000007 + 1000000007) % 1000000007 and prints
# "3000 cases: checksum N".



def longest_non_decreasing_after_replacement(nums):
    n = len(nums)
    if n == 0:
        return 0
    left = []
    for i in range(n):
        if i > 0 and nums[i - 1] <= nums[i]:
            left.append(left[i - 1] + 1)
        else:
            left.append(1)
    right = [1] * n
    for i in range(n - 2, -1, -1):
        if nums[i] <= nums[i + 1]:
            right[i] = right[i + 1] + 1
    best = 1
    for i in range(n):
        l = left[i - 1] if i > 0 else 0
        r = right[i + 1] if i + 1 < n else 0
        if (i == 0 or i == n - 1
                or nums[i - 1] <= nums[i + 1]):
            cand = l + 1 + r
        else:
            cand = max(l, r) + 1
        if cand > best:
            best = cand
    return best


def main():
    seed = 3738
    check = 0
    for _ in range(3000):
        nums = []
        for _t in range(1024):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums.append((seed // 65536) % 8)
        check = ((check * 131
                  + longest_non_decreasing_after_replacement(nums))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"3000 cases: checksum {check}")


if __name__ == "__main__":
    main()
