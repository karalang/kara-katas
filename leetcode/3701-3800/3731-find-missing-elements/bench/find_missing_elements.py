# Bench for LeetCode #3731: the star
# arm on 5000 cases generated in the
# loop, each 128 unique values (first
# value 1..5, each later value up by
# 1..3, so 0..2 integers are missing
# between neighbours) shuffled by
# Fisher-Yates, from the LCG seeded
# 3731 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state /
# 65536), continuing across cases.
# Each case sorts a copy and
# enumerates the gaps between
# adjacent values; generation is
# inside the timed region for every
# implementation. The sink folds each
# answer's length and then its values
# with fold(check, v) = ((check * 131
# + v) % 1000000007 + 1000000007) %
# 1000000007 and prints "5000 cases:
# checksum N".



def find_missing_elements(nums):
    a = sorted(nums)
    ans = []
    for i in range(len(a) - 1):
        for x in range(a[i] + 1, a[i + 1]):
            ans.append(x)
    return ans


def main():
    seed = 3731
    check = 0
    for _case in range(5000):
        nums = []
        seed = (seed * 1103515245
                + 12345) % 2147483648
        v = 1 + seed // 65536 % 5
        for i in range(128):
            if i > 0:
                seed = (seed * 1103515245
                        + 12345) % 2147483648
                v += 1 + seed // 65536 % 3
            nums.append(v)
        for i in range(127, 0, -1):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            j = seed // 65536 % (i + 1)
            nums[i], nums[j] = nums[j], nums[i]
        ans = find_missing_elements(nums)
        check = ((check * 131 + len(ans))
                 % 1000000007
                 + 1000000007) % 1000000007
        for x in ans:
            check = ((check * 131 + x)
                     % 1000000007
                     + 1000000007) % 1000000007
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
