# Bench for LeetCode #3727: the star
# arm on 1000 cases generated in the
# loop, each an array of length 1000
# with values (draw % 1601 - 800) * 50,
# so in -40000..40000 in steps of 50,
# from the LCG seeded 3727 (state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536),
# continuing across cases. Each case
# sorts its 1000 squares and splits
# them at the middle; generation is
# inside the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# ((check * 131 + ans) % 1000000007 +
# 1000000007) % 1000000007 and prints
# "1000 cases: checksum N".
#


def max_alternating_sum(nums):
    sq = sorted(x * x for x in nums)
    k = len(sq) // 2
    return sum(sq[k:]) - sum(sq[:k])


def main():
    seed = 3727
    check = 0
    for _ in range(1000):
        nums = []
        for _t in range(1000):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums.append(
                (seed // 65536 % 1601 - 800)
                * 50)
        check = ((check * 131
                  + max_alternating_sum(nums))
                 % 1000000007 + 1000000007) % 1000000007
    print(f"1000 cases: checksum {check}")


if __name__ == "__main__":
    main()
