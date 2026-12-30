# Bench for LeetCode #3702: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3702 -- state = (state * 1103515245
# + 12345) % 2147483648, draw = state // 65536
# -- continues across cases, and each case
# builds an array of length 1000 with values
# draw * 30000 (below the 10^9 ceiling, since
# draw < 32768). Each case runs the star arm:
# fold the array to its total XOR, test for
# any non-zero element, answer 1000, 999 or
# 0; generation is inside the timed region
# for every implementation. The sink folds
# each answer with fold(check, ans), where
# fold(check, v) = (check * 131 + v) %
# 1000000007, and prints "20000 cases:
# checksum N".
#

def longest_subsequence(nums):
    total = 0
    any_nonzero = False
    for x in nums:
        total ^= x
        if x != 0:
            any_nonzero = True
    if total != 0:
        return len(nums)
    if any_nonzero:
        return len(nums) - 1
    return 0


def main():
    state = 3702
    check = 0
    for _case in range(20000):
        nums = []
        for _i in range(1000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append((state // 65536) * 30000)
        ans = longest_subsequence(nums)
        check = (check * 131 + ans) % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
