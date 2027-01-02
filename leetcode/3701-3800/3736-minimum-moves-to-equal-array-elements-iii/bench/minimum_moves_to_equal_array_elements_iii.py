# Bench for LeetCode #3736: the star
# arm on 1000 cases generated in the
# loop, each an array of length 5000
# -- deliberately beyond the n <= 100
# constraint, for timing, since at
# constraint scale the closed form is
# too fast to measure -- with values
# uniform in 1..100 from the LCG
# seeded 3736 (state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536), continuing
# across cases. Each case runs the
# closed form max * n - sum;
# generation is inside the timed
# region for every implementation.
# The sink folds each answer with
# fold(check, ans) = ((check * 131 +
# ans) % 1000000007 + 1000000007) %
# 1000000007 and prints "1000 cases:
# checksum N".



def min_moves(nums):
    if not nums:
        return 0
    return max(nums) * len(nums) - sum(nums)


def main():
    seed = 3736
    check = 0
    for _case in range(1000):
        nums = []
        for _i in range(5000):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums.append(1 + seed // 65536 % 100)
        check = ((check * 131
                  + min_moves(nums))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"1000 cases: checksum {check}")


if __name__ == "__main__":
    main()
