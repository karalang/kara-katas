# Bench for LeetCode #3737: the star
# arm on 1000 cases generated in the
# loop, each nums of length 1000 (the
# constraint cap) with values drawn as
# 2, 2, 1, 3 uniformly, so target 2 is
# half the draws and the prefix sums
# wander around 0, from the LCG seeded
# 3737 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state /
# 65536), continuing across cases.
# Generation is inside the timed region
# for every implementation. The sink
# folds each answer with fold(check,
# ans), fold(c, v) = (c * 131 + v) %
# 1000000007, and prints "1000 cases:
# checksum N".



def count_subarrays_with_majority_element_i(nums, target):
    n = len(nums)
    bit = [0] * (2 * n + 4)
    offset = n + 1
    pref = 0
    ans = 0
    i = pref + offset
    while i < len(bit):
        bit[i] += 1
        i += i & -i
    for x in nums:
        pref += 1 if x == target else -1
        i = pref + offset - 1
        while i > 0:
            ans += bit[i]
            i -= i & -i
        i = pref + offset
        while i < len(bit):
            bit[i] += 1
            i += i & -i
    return ans


def main():
    seed = 3737
    check = 0
    for _ in range(1000):
        nums = []
        for _ in range(1000):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            k = seed // 65536 % 4
            if k < 2:
                nums.append(2)
            elif k == 2:
                nums.append(1)
            else:
                nums.append(3)
        ans = count_subarrays_with_majority_element_i(nums, 2)
        check = (check * 131
                 + ans) % 1000000007
    print(f"1000 cases: checksum {check}")


if __name__ == "__main__":
    main()
