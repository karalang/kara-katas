# Bench for LeetCode #3729: the star arm on
# 20000 cases generated in the loop, each a
# non-descending array of length 64 (first
# value 1..5, each later value up by 0..2,
# so equal-value runs are common) with k in
# 1..16 drawn after the array, from the LCG
# seeded 3729 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state /
# 65536), continuing across cases. Each case
# runs prefix-remainder frequencies plus the
# run correction; generation is inside the
# timed region for every implementation. The
# sink folds each answer with fold(check,
# ans) = ((check * 131 + ans) % 1000000007 +
# 1000000007) % 1000000007 and prints "20000
# cases: checksum N".
#


def num_good_subarrays(nums, k):
    counts = {0: 1}
    rem = 0
    ans = 0
    for x in nums:
        rem = (rem + x % k) % k
        ans += counts.get(rem, 0)
        counts[rem] = counts.get(rem, 0) + 1
    i = 0
    while i < len(nums):
        j = i + 1
        while j < len(nums) and nums[j] == nums[i]:
            j += 1
        m = j - i
        for h in range(1, m + 1):
            if (h % k) * (nums[i] % k) % k == 0:
                ans -= m - h
        i = j
    return ans


def main():
    seed = 3729
    check = 0
    for _case in range(20000):
        seed = (seed * 1103515245
                + 12345) % 2147483648
        v = 1 + seed // 65536 % 5
        nums = [v]
        for _t in range(1, 64):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            v += seed // 65536 % 3
            nums.append(v)
        seed = (seed * 1103515245
                + 12345) % 2147483648
        k = 1 + seed // 65536 % 16
        check = ((check * 131
                  + num_good_subarrays(nums, k))
                 % 1000000007 + 1000000007) \
            % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
